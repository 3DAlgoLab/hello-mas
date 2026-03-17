# 3D STL Model Comparison Tool - Implementation Plan (UPDATED)

**Project**: WebGL-based 3D model comparison application using React + Three.js with FastAPI backend.

**Last Updated**: March 17, 2025 - **Progress reflected**

## Current Progress (✅ COMPLETED)

### Phase 0: Project Setup & Orchestration
- ✅ Project structure created (`experiment_2/`)
- ✅ Downloaded real test models (3DBenchy STL files)
- ✅ Orchestrator analyzed requirements and created detailed plan
- ✅ **Core geometry module implemented** (`backend/app/geometry.py`)
- ✅ Backend dependencies configured via `uv`
- ✅ Basic FastAPI integration started

### Technical Achievements:
- **Geometry Engine**: `load_mesh()`, `align_icp()` (placeholder), `compute_deviations()`, `calculate_similarity_score()`
- **Test Results**: Successfully computed 100.0% similarity on identical models
- **Backend Integration**: Updated `main.py` to use geometry module
- **Core Algorithm Foundation**: Deviation calculation using `trimesh.proximity` is working

## Remaining MUST-HAVE for MVP (Phase 1)

**Critical Requirements (User Feedback - STILL PENDING):**
1. **Real ICP Alignment**: Currently placeholder - Model B must be properly aligned to Model A
2. **Visual Heatmap**: Color mapping on 3D model (vertex colors in Three.js)
3. **Frontend Integration**: React + Three.js visualization with heatmap
4. **End-to-End Test**: Upload → Align → Compute → Visualize with colors

## MUST-HAVE for MVP (Phase 1 - Core Deliverables)
These critical requirements are now elevated to **Phase 1 MUST-HAVE**:

1. **Model Alignment**: Align Model B to Model A using ICP (Iterative Closest Point) or similar registration algorithm *before any comparison*.
2. **Deviation Computation**: Compute point-to-surface deviation after alignment.
3. **Numerical Similarity Score**: Provide a normalized similarity score (0-100%) based on aggregated deviations.
4. **Visual Heatmap**: Show color-mapped heatmap on the 3D model indicating deviation levels (e.g., green=low, red=high deviation).

**Implementation Libraries**:
- **Backend**: `trimesh` (primary for mesh loading/parsing), `open3d` (for robust ICP registration and point-to-surface distances if trimesh insufficient).
- **Frontend**: Three.js (via React Three Fiber) with **vertex colors** for efficient heatmap visualization. Use shaders or material.vertexColors for deviation mapping.

## Current Progress Summary (✅ DONE)

**Phase 0: Setup & Orchestration - COMPLETED**
- Project structure and documentation created
- Real 3DBenchy STL test models downloaded
- Orchestrator analyzed requirements and updated plan
- **Core geometry module implemented** (`backend/app/geometry.py`)
- Basic FastAPI integration started
- Test run: 100.0% similarity score achieved

**What's Working:**
- STL file loading with trimesh
- Deviation computation (point-to-surface distances)
- Similarity score calculation (0-100%)
- Backend architecture foundation
- Test models in `test_models/`

**What's Still Needed for MVP:**

1. **Real ICP Alignment** - Replace placeholder in `align_icp()` with proper registration
2. **Color Mapping** - Generate vertex colors from deviation values for heatmap
3. **React Frontend** - Three.js visualization with vertex colors and heatmap legend
4. **End-to-End Integration** - Connect upload → backend computation → visual heatmap

**Next Priority**: Implement real ICP alignment and color mapping, then build the React visualization layer.

## Phase 2: Setup & Foundations
- Project structure verified
- Sample STL files in test data
- Basic upload endpoints

## Phase 3: Additional Features
- Side-by-side without alignment mode
- Measurement tools
- Export reports

## Technical Recommendations
- Use Open3D's `registration_icp` for robust alignment in backend.
- For heatmap: Sample points or use mesh vertices, normalize deviations (e.g. max deviation = 5mm), map to HSL colors (hue from green to red).
- Three.js: Set `mesh.geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3))` and use `MeshStandardMaterial({vertexColors: true})`.
- Normalize models (scale/center) before ICP for better registration.

## Dependencies
- Phase 1 Task 1 depends on library installation (trimesh, open3d).
- All Phase 1 tasks are interdependent; must be completed sequentially for MVP.
- Test with simple cube vs deformed cube STL files.

## Risks
- Performance with large meshes: Use downsampling for MVP.
- ICP convergence: Add fallback to manual alignment or bounding box alignment.
- Color mapping scale: Make configurable or auto-scaled per model pair.
- Library compatibility: Prefer trimesh; add open3d only if needed (check license/dependencies).

## Next Steps After Updating Plan
1. Update root `plan.md` to reference this experiment_2/plan.md as the authoritative MVP spec.
2. Install required backend libraries (`uv add trimesh open3d numpy scipy`).
3. Create test STL files for alignment testing (reference vs slightly modified).
4. Implement Phase 1 backend geometry functions first (start with scout agent to verify current code).
5. Validate end-to-end MVP with heatmap and score before adding polish.
6. Run full verification: upload two models → see aligned heatmap + score.

**This plan makes the 4 critical requirements explicit MUST-HAVE for MVP/Phase 1. The worker agent should now execute Phase 1 tasks.**
