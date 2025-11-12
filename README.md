# ProteinPredictor_ML

An accessible protein structure prediction tool that runs on modest computational resources and can be deployed on free cloud tiers.

## Overview

This project demonstrates the integration of machine learning with biology to predict protein structures from amino acid sequences using freely available models and tools.

## Features

- Uses ESM (Evolutionary Scale Modeling) protein language models
- CPU-optimized for deployment on free cloud tiers
- FastAPI-based web service
- Docker containerized for easy deployment
- Accessible to students and researchers without expensive hardware

## Tech Stack

- Python 3.11+
- PyTorch with torch.compile for CPU optimization
- ESM models (Meta AI) - Free for academic and commercial use
- FastAPI for web API
- Docker for containerization
- Biopython for bioinformatics tools

## Getting Started

1. Clone the repository
2. Install dependencies: `uv sync` or `uv pip install -e .`
3. Run the application: `python -m src.app`