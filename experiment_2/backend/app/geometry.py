"""
Geometry module for 3D model comparison.
Handles ICP alignment and deviation calculations using trimesh and Open3D.
Minimal implementation following project style and simplicity principles.
"""

import trimesh
import numpy as np
import open3d as o3d
from typing import Tuple, Dict

def load_mesh(file_path: str) -> trimesh.Trimesh:
    """Load STL or mesh file."""
    return trimesh.load(file_path, force="mesh")

def align_icp(
    source: trimesh.Trimesh, target: trimesh.Trimesh
) -> Tuple[trimesh.Trimesh, np.ndarray]:
    """Align source mesh to target using Open3D ICP with point-to-plane metric.
    Samples points from meshes, estimates normals, registers, applies transform.
    """
    # Convert to Open3D meshes (manual for compatibility)
    source_o3d = o3d.geometry.TriangleMesh(
        vertices=o3d.utility.Vector3dVector(source.vertices.astype(np.float64)),
        triangles=o3d.utility.Vector3iVector(source.faces.astype(np.int32))
    )
    target_o3d = o3d.geometry.TriangleMesh(
        vertices=o3d.utility.Vector3dVector(target.vertices.astype(np.float64)),
        triangles=o3d.utility.Vector3iVector(target.faces.astype(np.int32))
    )

    # Sample point clouds for ICP (efficient registration)
    n_points = 5000
    source_pcd = source_o3d.sample_points_uniformly(number_of_points=n_points)
    target_pcd = target_o3d.sample_points_uniformly(number_of_points=n_points)

    # Compute normals (required for point-to-plane)
    radius = 5.0  # suitable for ~60mm models
    source_pcd.estimate_normals(
        search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=radius, max_nn=30)
    )
    target_pcd.estimate_normals(
        search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=radius, max_nn=30)
    )

    # Perform ICP registration (point-to-plane)
    threshold = 10.0
    reg_result = o3d.pipelines.registration.registration_icp(
        source_pcd,
        target_pcd,
        threshold,
        np.eye(4),
        o3d.pipelines.registration.TransformationEstimationPointToPlane(),
        o3d.pipelines.registration.ICPConvergenceCriteria(max_iteration=50)
    )

    transform = reg_result.transformation

    # Apply to copy of source mesh
    aligned_mesh = source.copy()
    aligned_mesh.apply_transform(transform)

    return aligned_mesh, transform

def compute_deviations(
    aligned: trimesh.Trimesh, reference: trimesh.Trimesh
) -> np.ndarray:
    """Compute absolute point-to-surface deviations.
    Samples points for performance on large meshes."""
    # Sample points to avoid excessive computation time (112k verts is heavy)
    n_samples = min(10000, len(aligned.vertices))
    if n_samples < len(aligned.vertices):
        rng = np.random.default_rng(42)
        sample_idx = rng.choice(len(aligned.vertices), n_samples, replace=False)
        sample_points = aligned.vertices[sample_idx]
    else:
        sample_points = aligned.vertices
    
    # Use trimesh proximity (requires rtree)
    distances = trimesh.proximity.signed_distance(reference, sample_points)
    return np.abs(distances)

def calculate_similarity_score(deviations: np.ndarray, max_dev: float = 5.0) -> float:
    """Compute similarity score from 0-100 based on mean deviation."""
    if len(deviations) == 0:
        return 100.0
    mean_dev = float(np.mean(deviations))
    score = 100.0 * (1.0 - min(mean_dev / max_dev, 1.0))
    return round(max(0.0, score), 2)


def generate_vertex_colors(deviations: np.ndarray, max_dev: float = 5.0) -> list:
    """Generate RGB colors from deviations (green low, red high)."""
    colors = []
    for dev in deviations:
        norm = min(float(dev) / max_dev, 1.0)
        r = int(255 * norm)
        g = int(255 * (1.0 - norm))
        b = 0
        colors.append([r, g, b])
    return colors


def compare_geometry(model1_path: str, model2_path: str) -> Dict:
    """Compare two models: align model2 to model1 and compute metrics."""
    mesh1 = load_mesh(model1_path)  # reference
    mesh2 = load_mesh(model2_path)  # to align
    
    aligned_mesh, transform = align_icp(mesh2, mesh1)
    deviations = compute_deviations(aligned_mesh, mesh1)
    score = calculate_similarity_score(deviations)
    colors = generate_vertex_colors(deviations[:100])
    
    return {
        "similarity_score": score,
        "mean_deviation": float(np.mean(deviations)),
        "max_deviation": float(np.max(deviations)),
        "deviations": deviations.tolist()[:100],  # sample to avoid huge response
        "transform": transform.tolist(),
        "vertices_count": len(deviations),
        "colors": colors,
    }
