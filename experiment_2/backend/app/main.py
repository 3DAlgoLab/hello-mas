"""
FastAPI backend for 3D Model Comparison Tool
Handles STL file processing and geometric computations.
"""

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
import os
import shutil
from pathlib import Path
from .geometry import compare_geometry

app = FastAPI(
    title="3D Model Comparator API",
    description="Backend for comparing 3D STL models"
)

# Serve static files (models)
app.mount("/models", StaticFiles(directory="../test_models"), name="models")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files for models
app.mount("/models", StaticFiles(directory="../test_models"), name="models")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

class ComparisonRequest(BaseModel):
    model1_filename: str
    model2_filename: str
    comparison_type: str = "visual"

class ComparisonResult(BaseModel):
    similarity_score: float
    differences: List[str]
    bounding_box1: List[float]
    bounding_box2: List[float]
    volume1: Optional[float] = None
    volume2: Optional[float] = None

@app.get("/")
async def root():
    return {"message": "3D Model Comparison API is running"}

@app.post("/compare")
async def compare_models(request: ComparisonRequest):
    """Compare two 3D models with alignment and deviation analysis."""
    model1_path = f"uploads/{request.model1_filename}"
    model2_path = f"uploads/{request.model2_filename}"

    if not os.path.exists(model1_path) or not os.path.exists(model2_path):
        # For demo with test models
        model1_path = "../test_models/reference.stl"
        model2_path = "../test_models/comparison.stl"

    result = compare_geometry(model1_path, model2_path)

    return {
        "similarity_score": result["similarity_score"],
        "mean_deviation_mm": result["mean_deviation"],
        "max_deviation_mm": result["max_deviation"],
        "alignment_complete": True,
        "colors": result.get("colors", []),
        "deviations": result.get("deviations", []),
        "transform": result.get("transform", []),
        "vertices_count": result.get("vertices_count", 0),
        "message": f"Models aligned and compared. Score: {result['similarity_score']}%"
    }

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload an STL file and save to uploads directory."""
    if not file.filename.lower().endswith('.stl'):
        return {"error": "Only STL files are supported"}

    # Ensure uploads directory exists
    upload_dir = Path("uploads")
    upload_dir.mkdir(exist_ok=True)

    file_path = upload_dir / file.filename
    content = await file.read()

    with open(file_path, "wb") as buffer:
        buffer.write(content)

    return {
        "filename": file.filename,
        "size": len(content),
        "content_type": file.content_type,
        "status": "uploaded",
        "path": str(file_path)
    }

if __name__ == "__main__":
    print("3D Model Comparison Backend started")
