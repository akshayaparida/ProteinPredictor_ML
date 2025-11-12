# Use an official Python runtime as the base image
FROM python:3.11-slim

# Set environment variables for optimization
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONPATH=/app

# Set the working directory in the container
WORKDIR /app

# Install system dependencies needed for PyTorch and transformers
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv package manager
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir uv

# Copy only pyproject.toml initially to leverage Docker layer caching
COPY pyproject.toml .

# Install project dependencies using uv with optimizations
RUN --mount=type=cache,target=/root/.cache/uv \
    uv pip install --system --no-cache -e .

# Copy application code
COPY . .

# Create cache directories for model downloads
RUN mkdir -p /root/.cache/huggingface

# Expose the port the app runs on
EXPOSE 8000

# Set health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run the application with production settings
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]