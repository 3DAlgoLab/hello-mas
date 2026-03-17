# Experiment 2: 3D Model Comparison Tool

**Complex Multi-Technology Project** to test the orchestrator agent.

## Project Requirements

### Core Features
- **WebGL-based 3D visualization** using React + Three.js
- **STL file support** (upload and display 3D models)
- **Model comparison tools**:
  - Visual overlay comparison
  - Geometric difference analysis
  - Side-by-side comparison
  - Measurement tools
- **FastAPI backend** for complex computations (if needed)
- **Modern React frontend** with good UX

### Technical Stack
- **Frontend**: React 18+, TypeScript, Three.js, React Three Fiber, TailwindCSS
- **3D**: Three.js for WebGL rendering, STL loader
- **Backend**: FastAPI + Python (for geometric computations, mesh analysis)
- **File Handling**: STL file parsing and processing

## Testing the Orchestrator

This project will test the orchestrator's ability to:
1. Break down a complex multi-stack application
2. Create appropriate agent workflows
3. Coordinate between frontend and backend development
4. Handle both web technologies and computational geometry
5. Produce production-ready code structure

---

## Quick Start

```bash
cd experiment_2
./run.sh
```

This launches:
- **Backend**: FastAPI on http://localhost:8000
- **Frontend**: React on http://localhost:5173

Both services open in separate terminals.

**Current Status**: Backend geometry module implemented with deviation calculation. Frontend and visual heatmap still pending. See `plan.md` for detailed progress.

**Next**: Continue implementation with orchestrator or manually work on alignment and visualization.
