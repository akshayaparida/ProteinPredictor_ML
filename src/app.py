"""
Main FastAPI application for ProteinPredictor_ML
"""
from fastapi import FastAPI
from .api.routers import protein_router

app = FastAPI(
    title="ProteinPredictor_ML",
    description="An accessible protein structure prediction tool for CPU-only environments",
    version="0.1.0"
)

# Include API routes
app.include_router(protein_router, prefix="/api/v1", tags=["protein"])

@app.get("/")
def read_root():
    return {"message": "Welcome to ProteinPredictor_ML API"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": True}