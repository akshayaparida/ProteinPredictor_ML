"""
Configuration settings for ProteinPredictor_ML using Pydantic BaseSettings
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Model settings
    model_name: str = "facebook/esm2_t6_8M_UR50D"  # Default small ESM model for CPU efficiency
    max_sequence_length: int = 1024  # Maximum sequence length the model can handle
    available_models: list = [
        "facebook/esm2_t6_8M_UR50D",
        "facebook/esm2_t12_35M_UR50D", 
        "facebook/esm2_t30_150M_UR50D",
        "facebook/esm2_t33_650M_UR50D"
    ]

    # API settings
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    
    # Paths
    model_cache_dir: str = "models/"
    data_dir: str = "data/"
    output_dir: str = "output/"
    
    # Performance settings
    batch_size: int = 1  # For CPU-only environments
    num_workers: int = 1
    
    # Environment variables for cloud deployment
    # These can be overridden by environment variables
    class Config:
        env_file = ".env"
        case_sensitive = False

# Create settings instance
settings = Settings()