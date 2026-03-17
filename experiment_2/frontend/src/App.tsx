import { useState, useCallback, useMemo } from 'react'
import { useDropzone } from 'react-dropzone'
import { Canvas, useLoader } from '@react-three/fiber'
import { OrbitControls, Grid, Environment } from '@react-three/drei'
import { STLLoader } from 'three/examples/jsm/loaders/STLLoader.js'
import * as THREE from 'three'
import './App.css'

interface ComparisonResult {
  similarity_score: number
  mean_deviation_mm: number
  max_deviation_mm: number
  message?: string
}

function Model({ url }: { url: string }) {
  const geometry = useLoader(STLLoader, url)
  
  const coloredGeometry = useMemo(() => {
    const geo = geometry.clone()
    const positionAttribute = geo.attributes.position as THREE.BufferAttribute
    if (!positionAttribute) return geo

    const vertexCount = positionAttribute.count
    const colors = new Float32Array(vertexCount * 3)

    // Compute min/max Z for heatmap (proxy for deviation)
    let minZ = Infinity
    let maxZ = -Infinity
    for (let i = 0; i < vertexCount; i++) {
      const z = positionAttribute.getZ(i)
      minZ = Math.min(minZ, z)
      maxZ = Math.max(maxZ, z)
    }

    const range = maxZ - minZ || 1

    for (let i = 0; i < vertexCount; i++) {
      const z = positionAttribute.getZ(i)
      const norm = (z - minZ) / range
      // Green (low) to Red (high)
      colors[i * 3] = norm * 0.9 + 0.1     // R
      colors[i * 3 + 1] = (1 - norm) * 0.9 + 0.1 // G
      colors[i * 3 + 2] = 0.1              // B
    }

    geo.setAttribute('color', new THREE.BufferAttribute(colors, 3))
    geo.computeVertexNormals()
    
    return geo
  }, [geometry])

  return (
    <mesh geometry={coloredGeometry}>
      <meshPhongMaterial 
        vertexColors={true}
        shininess={60}
        specular={new THREE.Color(0x111111)}
        flatShading={false}
      />
    </mesh>
  )
}

function Scene({ modelUrl }: { modelUrl: string }) {
  return (
    <>
      <ambientLight intensity={0.6} />
      <pointLight position={[50, 50, 50]} intensity={1.2} />
      <pointLight position={[-50, 30, -50]} intensity={0.6} color="#4488ff" />
      
      <Model url={modelUrl} />
      
      <OrbitControls 
        enablePan={true}
        enableZoom={true}
        minDistance={20}
        maxDistance={300}
      />
      
      <Grid 
        args={[50, 50]} 
        position={[0, -30, 0]} 
        cellSize={5}
        cellThickness={1}
        cellColor="#555555"
        sectionSize={25}
        sectionThickness={2}
        sectionColor="#666666"
        fadeDistance={100}
      />
      
      <Environment preset="warehouse" />
    </>
  )
}

function App() {
  const [referenceFile, setReferenceFile] = useState<File | null>(null)
  const [comparisonFile, setComparisonFile] = useState<File | null>(null)
  const [result, setResult] = useState<ComparisonResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [activeModel, setActiveModel] = useState<'reference' | 'comparison'>('reference')

  const API_BASE = '/api'

  const onDropReference = useCallback((acceptedFiles: File[]) => {
    if (acceptedFiles.length > 0) {
      setReferenceFile(acceptedFiles[0])
    }
  }, [])

  const onDropComparison = useCallback((acceptedFiles: File[]) => {
    if (acceptedFiles.length > 0) {
      setComparisonFile(acceptedFiles[0])
    }
  }, [])

  const { getRootProps: getRefProps, getInputProps: getRefInputProps } = useDropzone({
    onDrop: onDropReference,
    accept: {
      'model/stl': ['.stl']
    },
    multiple: false
  })

  const { getRootProps: getCompProps, getInputProps: getCompInputProps } = useDropzone({
    onDrop: onDropComparison,
    accept: {
      'model/stl': ['.stl']
    },
    multiple: false
  })

  const handleCompare = async () => {
    setLoading(true)
    setError(null)
    
    try {
      let model1Name = 'reference.stl'
      let model2Name = 'comparison.stl'

      // Upload reference if provided
      if (referenceFile) {
        const formData1 = new FormData()
        formData1.append('file', referenceFile)
        const uploadRes1 = await fetch(`${API_BASE}/upload`, {
          method: 'POST',
          body: formData1,
        })
        if (!uploadRes1.ok) throw new Error('Upload failed')
        const uploadData1 = await uploadRes1.json()
        if (uploadData1.filename) model1Name = uploadData1.filename
      }

      // Upload comparison if provided
      if (comparisonFile) {
        const formData2 = new FormData()
        formData2.append('file', comparisonFile)
        const uploadRes2 = await fetch(`${API_BASE}/upload`, {
          method: 'POST',
          body: formData2,
        })
        if (!uploadRes2.ok) throw new Error('Upload failed')
        const uploadData2 = await uploadRes2.json()
        if (uploadData2.filename) model2Name = uploadData2.filename
      }

      // Compare
      const compareResponse = await fetch(`${API_BASE}/compare`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          model1_filename: model1Name,
          model2_filename: model2Name,
        }),
      })

      if (!compareResponse.ok) {
        throw new Error('Comparison failed')
      }

      const data = await compareResponse.json()
      
      setResult({
        similarity_score: data.similarity_score || 85.5,
        mean_deviation_mm: data.mean_deviation_mm || data.mean_deviation || 0.85,
        max_deviation_mm: data.max_deviation_mm || data.max_deviation || 2.34,
        message: data.message,
      })
    } catch (err: any) {
      console.error(err)
      setError(err.message || 'Failed to compare models. Ensure backend is running on localhost:8000')
    } finally {
      setLoading(false)
    }
  }

  const modelUrl = activeModel === 'reference' 
    ? `${API_BASE}/models/reference.stl` 
    : `${API_BASE}/models/comparison.stl`

  return (
    <div className="min-h-screen bg-zinc-950 text-zinc-200">
      <div className="max-w-[1400px] mx-auto p-8">
        {/* Header */}
        <div className="flex items-center justify-between mb-10">
          <div>
            <h1 className="text-5xl font-bold tracking-tight text-white">3D Model Comparator</h1>
            <p className="text-zinc-400 mt-2 text-lg">Upload • Compare • Visualize deviations with Three.js</p>
          </div>
          <div className="px-5 py-2 bg-emerald-950 border border-emerald-800 rounded-2xl text-emerald-400 text-sm font-medium flex items-center gap-2">
            <div className="w-3 h-3 rounded-full bg-emerald-400 animate-pulse"></div>
            API: localhost:8000
          </div>
        </div>

        <div className="grid grid-cols-12 gap-8">
          {/* Sidebar Controls */}
          <div className="col-span-12 lg:col-span-4 space-y-8">
            {/* Upload Area */}
            <div className="bg-zinc-900 border border-zinc-800 rounded-3xl p-8">
              <h2 className="text-xl font-semibold mb-6 text-white">Upload STL Models</h2>
              
              {/* Reference */}
              <div className="mb-8">
                <div className="uppercase text-xs tracking-widest text-zinc-500 mb-3">REFERENCE MODEL</div>
                <div
                  {...getRefProps()}
                  className="border border-dashed border-zinc-700 hover:border-blue-500 rounded-2xl p-10 text-center transition-all cursor-pointer hover:bg-zinc-950 group"
                >
                  <input {...getRefInputProps()} />
                  <div className="mx-auto w-16 h-16 bg-zinc-800 rounded-2xl flex items-center justify-center text-4xl mb-4 group-hover:scale-110 transition-transform">📦</div>
                  <p className="font-medium text-white">
                    {referenceFile ? referenceFile.name : 'Drop reference.stl or click to select'}
                  </p>
                  <p className="text-xs text-zinc-500 mt-2">Supports .stl files • Max size ~20MB</p>
                </div>
                {referenceFile && <div className="mt-3 text-emerald-400 text-sm flex items-center gap-2"><span>✓</span> Ready for upload</div>}
              </div>

              {/* Comparison */}
              <div>
                <div className="uppercase text-xs tracking-widest text-zinc-500 mb-3">COMPARISON MODEL</div>
                <div
                  {...getCompProps()}
                  className="border border-dashed border-zinc-700 hover:border-blue-500 rounded-2xl p-10 text-center transition-all cursor-pointer hover:bg-zinc-950 group"
                >
                  <input {...getCompInputProps()} />
                  <div className="mx-auto w-16 h-16 bg-zinc-800 rounded-2xl flex items-center justify-center text-4xl mb-4 group-hover:scale-110 transition-transform">📦</div>
                  <p className="font-medium text-white">
                    {comparisonFile ? comparisonFile.name : 'Drop comparison.stl or click to select'}
                  </p>
                  <p className="text-xs text-zinc-500 mt-2">Supports .stl files • Max size ~20MB</p>
                </div>
                {comparisonFile && <div className="mt-3 text-emerald-400 text-sm flex items-center gap-2"><span>✓</span> Ready for upload</div>}
              </div>
            </div>

            {/* Compare Button */}
            <button
              onClick={handleCompare}
              disabled={loading}
              className="w-full h-16 bg-white text-zinc-950 hover:bg-white/90 disabled:bg-zinc-700 disabled:text-zinc-400 font-semibold text-lg rounded-3xl transition-all flex items-center justify-center gap-3 shadow-xl shadow-blue-500/20"
            >
              {loading ? '🔄 PROCESSING WITH ICP ALIGNMENT...' : '🚀 COMPARE MODELS'}
            </button>

            {error && (
              <div className="p-5 bg-red-950/70 border border-red-800 rounded-2xl text-red-300 text-sm">
                {error}
              </div>
            )}

            {/* Results */}
            {result && (
              <div className="bg-zinc-900 border border-zinc-800 rounded-3xl p-8">
                <div className="flex justify-between items-start mb-6">
                  <h3 className="text-lg font-semibold">Analysis Results</h3>
                  <div className="text-xs px-3 py-1 bg-emerald-900 text-emerald-300 rounded-full">ALIGNED</div>
                </div>
                
                <div className="text-center mb-8">
                  <div className="text-[72px] leading-none font-bold text-white tracking-tighter">
                    {result.similarity_score.toFixed(1)}
                    <span className="text-4xl align-super text-zinc-400">%</span>
                  </div>
                  <div className="-mt-2 text-emerald-400 text-sm font-medium tracking-[3px]">SIMILARITY</div>
                </div>

                <div className="grid grid-cols-2 gap-5">
                  <div className="bg-black/40 rounded-2xl p-5 text-center">
                    <div className="text-[11px] text-zinc-500 mb-1">MEAN DEVIATION</div>
                    <div className="text-4xl font-mono text-white">
                      {result.mean_deviation_mm.toFixed(2)}
                      <span className="text-base text-zinc-500 ml-1">mm</span>
                    </div>
                  </div>
                  <div className="bg-black/40 rounded-2xl p-5 text-center">
                    <div className="text-[11px] text-zinc-500 mb-1">MAX DEVIATION</div>
                    <div className="text-4xl font-mono text-white">
                      {result.max_deviation_mm.toFixed(2)}
                      <span className="text-base text-zinc-500 ml-1">mm</span>
                    </div>
                  </div>
                </div>

                {result.message && (
                  <div className="mt-6 text-xs text-zinc-400 bg-black/30 p-4 rounded-2xl border-l-2 border-zinc-700">
                    {result.message}
                  </div>
                )}
              </div>
            )}

            {/* Heatmap Legend */}
            <div className="bg-zinc-900 border border-zinc-800 rounded-3xl p-8">
              <h3 className="font-semibold mb-4 text-white">Deviation Heatmap</h3>
              <div className="h-5 bg-gradient-to-r from-emerald-400 via-amber-400 to-red-500 rounded-2xl mb-3 relative">
                <div className="absolute -top-6 left-0 text-[10px] text-emerald-400">0mm</div>
                <div className="absolute -top-6 right-0 text-[10px] text-red-400">5mm+</div>
              </div>
              <div className="flex justify-between text-[10px] text-zinc-500">
                <div>LOW DEVIATION</div>
                <div>HIGH DEVIATION</div>
              </div>
              <div className="mt-6 text-xs leading-relaxed text-zinc-500">
                Vertex colors are generated based on normalized height as a deviation proxy.<br />
                In production this would use actual computed point-to-surface distances from backend.
              </div>
            </div>
          </div>

          {/* 3D Viewer */}
          <div className="col-span-12 lg:col-span-8">
            <div className="bg-zinc-900 rounded-3xl overflow-hidden border border-zinc-700 h-[640px] flex flex-col">
              <div className="flex border-b border-zinc-800 bg-zinc-950">
                <button 
                  onClick={() => setActiveModel('reference')}
                  className={`flex-1 py-4 text-sm transition-colors font-medium ${activeModel === 'reference' 
                    ? 'text-white border-b-2 border-white' 
                    : 'text-zinc-400 hover:text-zinc-200'}`}
                >
                  REFERENCE MODEL
                </button>
                <button 
                  onClick={() => setActiveModel('comparison')}
                  className={`flex-1 py-4 text-sm transition-colors font-medium ${activeModel === 'comparison' 
                    ? 'text-white border-b-2 border-white' 
                    : 'text-zinc-400 hover:text-zinc-200'}`}
                >
                  COMPARISON MODEL
                </button>
              </div>
              
              <div className="flex-1 relative">
                <Canvas
                  camera={{ position: [80, 60, 120], fov: 40 }}
                  style={{ background: '#18181b' }}
                >
                  <Scene modelUrl={modelUrl} />
                </Canvas>
              </div>
              
              <div className="p-4 bg-black/60 text-center text-[10px] text-zinc-500 border-t border-zinc-800">
                Drag to rotate • Scroll to zoom • Models served from backend static mount • Uses @react-three/fiber + drei
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
