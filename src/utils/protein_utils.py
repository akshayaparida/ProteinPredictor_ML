"""
Utility functions for protein sequence processing
"""
import re
from typing import List, Tuple

# Valid amino acid characters (20 standard amino acids)
VALID_AMINO_ACIDS = set('ACDEFGHIKLMNPQRSTVWY')

def validate_protein_sequence(sequence: str) -> Tuple[bool, str]:
    """
    Validate a protein sequence for valid amino acid characters
    
    Args:
        sequence: Amino acid sequence string
        
    Returns:
        Tuple of (is_valid, message)
    """
    if not sequence:
        return False, "Sequence cannot be empty"
    
    # Check for invalid characters
    invalid_chars = set(sequence) - VALID_AMINO_ACIDS - set('UO')  # Include selenocysteine and pyrrolysine
    
    if invalid_chars:
        return False, f"Invalid characters in sequence: {invalid_chars}"
    
    # Check length (ESM models have max length limits)
    if len(sequence) > 1024:  # Typical max for smaller ESM models
        return False, f"Sequence too long: {len(sequence)} > 1024"
    
    return True, "Valid sequence"

def calculate_molecular_weight(sequence: str) -> float:
    """
    Calculate approximate molecular weight of a protein sequence
    Based on average amino acid weights, excludes water molecules from peptide bonds
    
    Args:
        sequence: Amino acid sequence string
        
    Returns:
        Molecular weight in Daltons
    """
    # Average amino acid weights (in Daltons) minus water for peptide bond formation
    aa_weights = {
        'A': 71.08, 'R': 156.19, 'N': 114.11, 'D': 115.09,
        'C': 103.14, 'E': 129.12, 'Q': 128.13, 'G': 57.05,
        'H': 137.14, 'I': 113.16, 'L': 113.16, 'K': 128.18,
        'M': 131.20, 'F': 147.18, 'P': 97.12, 'S': 87.08,
        'T': 101.11, 'W': 186.21, 'Y': 163.18, 'V': 99.13,
        'U': 150.04, 'O': 237.30  # Selenocysteine and Pyrrolysine
    }
    
    if not sequence:
        return 0.0
    
    # Calculate total weight
    total_weight = sum(aa_weights.get(aa, 0) for aa in sequence.upper())
    
    # Subtract water molecules formed during peptide bond formation
    if len(sequence) > 1:
        total_weight -= (len(sequence) - 1) * 18.02  # Weight of water molecule
    
    return round(total_weight, 2)

def format_sequence(sequence: str, line_length: int = 80) -> str:
    """
    Format a sequence with line breaks for better readability
    
    Args:
        sequence: Amino acid sequence string
        line_length: Maximum length of each line
        
    Returns:
        Formatted sequence string
    """
    if not sequence:
        return ""
    
    lines = []
    for i in range(0, len(sequence), line_length):
        lines.append(sequence[i:i + line_length])
    
    return "\n".join(lines)

def find_motifs(sequence: str, motif: str) -> List[int]:
    """
    Find all occurrences of a motif in a sequence
    
    Args:
        sequence: Amino acid sequence string
        motif: Motif to search for
        
    Returns:
        List of starting positions of motif occurrences
    """
    if not sequence or not motif:
        return []
    
    positions = []
    start = 0
    while True:
        pos = sequence.find(motif, start)
        if pos == -1:
            break
        positions.append(pos)
        start = pos + 1
    
    return positions