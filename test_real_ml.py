#!/usr/bin/env python3
"""
Test script to verify real ML model functionality locally
"""
import sys
import os
# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models.protein_model import ProteinModel
from src.utils.protein_utils import validate_protein_sequence
import time

def main():
    print("Testing real ML model functionality...")
    
    # Test protein sequence (this is a real, valid protein sequence)
    test_sequence = "MKTVRQERLKSIVRILERSKEPVSGAQLAEELSVSRQVIVQDIAYLRSLGYNIVATPRGYVLAGG"
    
    print(f"Test sequence: {test_sequence[:20]}... (length: {len(test_sequence)})")
    
    # Validate the sequence
    is_valid, message = validate_protein_sequence(test_sequence)
    print(f"Sequence validation: {is_valid}, {message}")
    
    if not is_valid:
        print("Error: Invalid protein sequence")
        return
    
    print("\nLoading ESM model...")
    start_time = time.time()
    
    try:
        # Initialize the real model
        model = ProteinModel()
        load_time = time.time() - start_time
        
        print(f"Model loaded successfully in {load_time:.2f} seconds")
        print(f"Model info: {model.get_model_info()}")
        
        print("\nMaking prediction...")
        start_time = time.time()
        result = model.predict(test_sequence)
        prediction_time = time.time() - start_time
        
        print(f"Prediction completed in {prediction_time:.2f} seconds")
        print(f"Prediction result: {result}")
        
        print("\n✅ Real ML model is working successfully!")
        print("Your local setup can run actual protein structure predictions.")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()