"""
API router for protein-related endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import logging

from src.models.protein_model import ProteinModel
from src.utils.protein_utils import validate_protein_sequence

# Create router instance
protein_router = APIRouter()
logger = logging.getLogger(__name__)

# Request/Response models
class ProteinSequence(BaseModel):
    sequence: str
    model_name: Optional[str] = "facebook/esm2_t6_8M_UR50D"

class PredictionResponse(BaseModel):
    sequence: str
    length: int
    embedding_shape: list
    mean_embedding: float
    model_used: str
    device: str

# Initialize model instance - we'll handle this more carefully
_model_instance = None

def get_model():
    global _model_instance
    if _model_instance is None:
        try:
            _model_instance = ProteinModel()
            logger.info("Protein model initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize protein model: {e}")
            raise HTTPException(status_code=503, detail="Model service unavailable")
    return _model_instance

# Basic prediction endpoint
@protein_router.post("/predict", response_model=PredictionResponse)
def predict_structure(protein: ProteinSequence):
    """
    Predict protein structure from amino acid sequence
    """
    try:
        # Validate the protein sequence
        is_valid, message = validate_protein_sequence(protein.sequence)
        if not is_valid:
            raise HTTPException(status_code=400, detail=message)
        
        # Get model instance
        model = get_model()
        
        # Make prediction
        result = model.predict(protein.sequence)
        
        return PredictionResponse(
            sequence=result["sequence"],
            length=result["length"],
            embedding_shape=result["embedding_shape"],
            mean_embedding=result["mean_embedding"],
            model_used=result["model_used"],
            device=result["device"]
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail="Prediction failed")

@protein_router.get("/models")
def list_available_models():
    """
    List available prediction models
    """
    try:
        model = get_model()
        model_info = model.get_model_info()
        return {
            "models": [model_info["model_name"]],
            "active_model": model_info,
            "is_mock": model_info["is_mock"]
        }
    except Exception as e:
        logger.error(f"Model info error: {e}")
        raise HTTPException(status_code=503, detail="Model service unavailable")

@protein_router.get("/health/model")
def model_health():
    """
    Get detailed health status of the model
    """
    try:
        model = get_model()
        return model.get_model_info()
    except Exception as e:
        logger.error(f"Model health check failed: {e}")
        raise HTTPException(status_code=503, detail="Model health check failed")