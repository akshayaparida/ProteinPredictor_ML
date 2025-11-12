"""
CLI interface for ProteinPredictor_ML
"""
import argparse
import sys
from typing import Optional
import os

# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models.protein_model import ProteinModel
from src.utils.protein_utils import validate_protein_sequence, calculate_molecular_weight


def predict_sequence(sequence: str, model_name: Optional[str] = None):
    """
    Predict protein embeddings for a given sequence
    """
    # Validate the sequence first
    is_valid, message = validate_protein_sequence(sequence)
    if not is_valid:
        print(f"Error: {message}")
        return None

    print(f"Processing sequence: {sequence[:20]}{'...' if len(sequence) > 20 else ''}")
    print(f"Sequence length: {len(sequence)} amino acids")
    print(f"Molecular weight: {calculate_molecular_weight(sequence)} Da")
    
    # Initialize model
    model = ProteinModel(model_name)
    
    # Make prediction
    result = model.predict(sequence)
    
    print(f"\nPrediction Results:")
    print(f"  Input sequence: {result['sequence'][:20]}{'...' if len(result['sequence']) > 20 else ''}")
    print(f"  Embedding shape: {result['embedding_shape']}")
    print(f"  Mean embedding value: {result['mean_embedding']:.6f}")
    print(f"  Model used: {result['model_used']}")
    print(f"  Device: {result['device']}")
    
    return result


def main():
    parser = argparse.ArgumentParser(description='ProteinPredictor_ML CLI: Protein sequence analysis using ESM models')
    parser.add_argument('sequence', nargs='?', help='Protein sequence to analyze')
    parser.add_argument('--model', default=None, help='Model name to use (default: from config)')
    parser.add_argument('--file', help='Read sequence from FASTA file')
    parser.add_argument('--example', action='store_true', help='Run with example sequence')
    
    args = parser.parse_args()
    
    sequence = None
    
    if args.example:
        # Use a well-known small protein sequence (Trp-cage, PDB: 1L2Y)
        sequence = "NLYIQWLKDGGPSSGRPPPS"
        print("Using example sequence (Trp-cage mini-protein):")
    elif args.file:
        if not os.path.exists(args.file):
            print(f"Error: File {args.file} not found")
            sys.exit(1)
        # Simple FASTA reader
        with open(args.file, 'r') as f:
            lines = f.readlines()
            if lines[0].startswith('>'):  # FASTA header
                sequence = ''.join(line.strip() for line in lines[1:] if not line.startswith('>'))
            else:
                sequence = lines[0].strip()
        print(f"Reading sequence from file: {args.file}")
    elif args.sequence:
        sequence = args.sequence
    else:
        parser.print_help()
        sys.exit(1)
    
    result = predict_sequence(sequence, args.model)
    
    if result is None:
        sys.exit(1)


if __name__ == "__main__":
    main()