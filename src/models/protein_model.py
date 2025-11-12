"""
Lightweight model implementation for CPU-only, low-resource environments
"""
import torch
from transformers import AutoTokenizer
from typing import Optional
import logging
import psutil  # For system resource monitoring
from config.settings import settings

logger = logging.getLogger(__name__)


class ProteinModel:
    def __init__(self, model_name: str = None):
        """
        Initialize the protein language model with resource-conscious approach
        :param model_name: Name of the ESM model to load (defaults to lightest model)
        """
        self.model_name = model_name or settings.model_name
        self.tokenizer = None
        self.model = None
        self.device = torch.device("cpu")  # Force CPU usage for Intel Iris compatibility
        
        # Check system resources before attempting to load
        if not self._check_system_resources():
            raise Exception("Insufficient system resources to load model safely")
        
        self._load_model()
    
    def _check_system_resources(self) -> bool:
        """
        Check if system has sufficient resources to load model safely
        """
        # Get available memory
        memory = psutil.virtual_memory()
        available_memory_gb = memory.available / (1024**3)
        
        # Estimate: smallest ESM model needs ~100MB RAM + additional for operations
        required_memory_gb = 0.5  # 500MB estimate for smallest model
        
        if available_memory_gb < required_memory_gb:
            logger.error(f"Insufficient memory: {available_memory_gb:.2f}GB available, "
                        f"{required_memory_gb:.2f}GB required")
            return False
        
        logger.info(f"Sufficient memory: {available_memory_gb:.2f}GB available")
        return True
    
    def _load_model(self):
        """
        Load the tokenizer and model from Hugging Face with resource considerations
        """
        logger.info(f"Loading real ESM model: {self.model_name}")
        try:
            # Load tokenizer
            logger.info("Loading tokenizer...")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            
            # Load the actual model with CPU optimization
            from transformers import AutoModel
            logger.info("Loading real model...")
            self.model = AutoModel.from_pretrained(
                self.model_name,
                torch_dtype=torch.float32,  # Using float32 for CPU compatibility
                low_cpu_mem_usage=True      # Optimize memory usage
            )
            
            # Set model to evaluation mode (for inference)
            self.model.eval()
            
            # Move model to CPU
            self.model = self.model.to(self.device)
            
            logger.info(f"Model {self.model_name} loaded successfully on {self.device}")
        except Exception as e:
            logger.error(f"Error loading model {self.model_name}: {e}")
            raise
    
    def predict(self, sequence: str):
        """
        Perform real prediction on a protein sequence using the ESM model
        :param sequence: Amino acid sequence string
        :return: Dictionary with prediction results
        """
        # Validate input length
        if len(sequence) > settings.max_sequence_length:
            raise ValueError(f"Sequence too long: {len(sequence)} > {settings.max_sequence_length}")
        
        # Tokenize the sequence
        inputs = self.tokenizer(sequence, return_tensors="pt", add_special_tokens=True)
        
        # Move inputs to the same device as model
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        
        # Perform inference
        with torch.no_grad():  # Don't compute gradients for inference
            outputs = self.model(**inputs)
        
        # Extract meaningful information from outputs
        # For ESM models, outputs.last_hidden_state contains the embeddings
        hidden_states = outputs.last_hidden_state
        sequence_length = hidden_states.shape[1]
        
        # Return meaningful results based on model outputs
        result = {
            "sequence": sequence,
            "length": len(sequence),
            "embedding_shape": list(hidden_states.shape),  # Shape of the protein embedding
            "mean_embedding": hidden_states.mean().item(),  # Overall representation
            "model_used": self.model_name,
            "device": str(self.device)
        }
        
        return result
    
    def get_model_info(self):
        """
        Get information about the loaded model
        """
        return {
            "model_name": self.model_name,
            "device": str(self.device),
            "max_sequence_length": settings.max_sequence_length,
            "is_mock": False,  # Now using real implementation
            "parameters": sum(p.numel() for p in self.model.parameters() if p.requires_grad) if self.model else 0
        }