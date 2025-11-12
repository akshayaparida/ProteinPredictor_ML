"""
API router for protein-related endpoints
"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

# Create router instance
protein_router = APIRouter()

# Request/Response models
class ProteinSequence(BaseModel):
    sequence: str
    model_name: Optional[str] = "facebook/esm2_t6_8M_UR50D"

class PredictionResponse(BaseModel):
    sequence: str
    predicted_structure: str  # This would be more complex in reality
    confidence: float

# Basic prediction endpoint
@protein_router.post("/predict", response_model=PredictionResponse)
def predict_structure(protein: ProteinSequence):
    """
    Predict protein structure from amino acid sequence
    """
    # This is a placeholder - actual implementation will use ESM models
    return {
        "sequence": protein.sequence,
        "predicted_structure": "placeholder_structure",
        "confidence": 0.85
    }

@protein_router.get("/models")
def list_available_models():
    """
    List available prediction models
    """
    return {
        "models": [
            "facebook/esm2_t6_8M_UR50D",  # Smallest, for CPU
            "facebook/esm2_t12_35M_UR50D",  # Medium
            "facebook/esm2_t30_150M_UR50D",  # Larger
            "facebook/esm2_t33_650M_UR50D",  # Largest
        ]
    }