"""
Lightweight configuration for CPU-only, low-resource environments
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Model settings - using only the smallest model to minimize resource usage
    model_name: str = "facebook/esm2_t6_8M_UR50D"  # Smallest ESM model (~50MB)
    max_sequence_length: int = 256  # Further reduced for smaller memory usage
    available_models: list = [
        "facebook/esm2_t6_8M_UR50D",  # Smallest model available
    ]

    # API settings
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = False
    
    # Paths - using relative paths for easy management
    model_cache_dir: str = "./model_cache/"
    data_dir: str = "./data/"
    output_dir: str = "./output/"
    
    # Performance settings - optimized for CPU-only, low-resource systems
    batch_size: int = 1  # Minimal batch size
    num_workers: int = 1  # Single worker for CPU-only systems
    cpu_threads: int = 2  # Limit CPU threads to avoid system pressure
    
    # Memory management
    max_memory_usage_percent: float = 0.5  # Use max 50% of available memory
    enable_memory_cleanup: bool = True  # Enable automatic memory cleanup
    
    class Config:
        env_file = ".env"
        case_sensitive = False

# Create settings instance
settings = Settings()