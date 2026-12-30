"""Lab 4 - dictionaries and sets for biological lookup."""
import itertools
from collections import Counter


_AMINO_ACIDS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAASSDDEEGGGG"

CODON_TABLE = {
    "".join(codon): aa 
    for codon, aa in zip(itertools.product("TCAG", repeat=3), _AMINO_ACIDS)
}

def count_bases(seq: str) -> dict[str, int]:
    """Counts each character of the upper-cased sequence and returns a dict sorted by key ({} for empty string)."""
    if not seq:
        return {}
    return dict(sorted(Counter(seq.upper()).items()))

def kmer_counts(seq: str, k: int) -> dict[str, int]:
    """Counts overlapping k-mers of the upper-cased sequence, sorted by key.
    Returns {} when k is longer than the sequence, raises ValueError when k < 1.
    """
    if k < 1:
        raise ValueError("k must be at least 1")
    upper_seq = seq.upper()
    if k > len(upper_seq):
        return {}
    
    kmers = [upper_seq[i:i+k] for i in range(len(upper_seq) - k + 1)]
    return dict(sorted(Counter(kmers).items()))

def shared_genes(panel: list[str], detected: list[str]) -> set[str]:
    """Returns the set of genes that are both on the panel and detected (inputs unchanged)."""
    return set(panel).intersection(set(detected))

def safe_expression(expression: dict[str, float], gene: str) -> float | None:
    """Returns the value for the gene, or None when the gene is missing.
    A real value of 0.0 must still be returned as 0.0, and the lookup must not add the key.
    """
    if gene in expression:
        return expression[gene]
    return None

def translate(dna: str) -> str:
    """Returns the protein string for a DNA sequence (upper-case or lower-case).
    A stop codon is written '*' and translation does not stop at it.
    Raise ValueError if length is not a multiple of 3 or a codon is not in CODON_TABLE.
    Empty string gives ''.
    """
    if not dna:
        return ""
    
    if len(dna) % 3 != 0:
        raise ValueError("DNA sequence length must be a multiple of 3")
    
    upper_dna = dna.upper()
    protein = []
    
    for i in range(0, len(upper_dna), 3):
        codon = upper_dna[i:i+3]
        if codon not in CODON_TABLE:
            raise ValueError(f"Invalid codon found: {codon}")
        protein.append(CODON_TABLE[codon])
        
    return "".join(protein)s