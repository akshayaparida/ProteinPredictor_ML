---
title: ProteinPredictor_ML
emoji: 🧬
colorFrom: purple
colorTo: red
sdk: docker
pinned: false
license: mit
---

# 🧬 ProteinPredictor_ML

An accessible protein structure prediction tool using ESM models (Meta AI) that runs efficiently on CPU resources.

## Overview

This project demonstrates the integration of machine learning with biology to predict protein structures from amino acid sequences using state-of-the-art ESM models from Meta AI. The application is optimized to run on modest computational resources, making it accessible to students and researchers without expensive hardware.

## Features

- Uses ESM (Evolutionary Scale Modeling) protein language models from Meta AI
- CPU-optimized for deployment on resource-constrained environments
- Real-time protein embedding generation
- FastAPI-based web service
- Interactive Gradio interface
- Docker containerized for easy deployment

## How to Use

1. Enter a valid amino acid sequence in the input box
2. Click "Predict Embeddings" 
3. View the generated protein embeddings and related information

## Technical Details

- Model: facebook/esm2_t6_8M_UR50D (smallest ESM model, ~7.5M parameters)
- Embedding Dimension: 320-dimensional protein representations
- Optimized for: CPU-only inference
- Architecture: Transformer-based protein language model

## Architecture

This application uses the ESM (Evolutionary Scale Modeling) architecture from Meta AI to generate contextual protein embeddings. The embeddings capture evolutionary and structural information about the protein sequence, which can be used for downstream tasks like structure prediction, function annotation, and similarity analysis.