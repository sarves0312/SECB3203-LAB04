"""Lab 4 - lists and tuples for a gene panel and variant records."""
from typing import NamedTuple


class Variant(NamedTuple):
    chrom: str
    pos: int
    ref: str
    alt: str

def filter_panel(genes: list[str], priority: set[str]) -> list[str]:
    """Returns the genes that are in the set priority, in the original order
    of genes (duplicates stay; the input list is not changed).
    """
    return [gene for gene in genes if gene in priority]

def sorted_copy(items: list) -> list:
    """Returns a new sorted list and leaves the original list untouched."""
    return sorted(items)

def sort_variants(variants: list[Variant]) -> list[Variant]:
    """Returns a new list of Variant sorted by chromosome in numeric order 
    (1 to 22, then X, Y, M) and then by pos. Chromosome names may carry a 
    'chr' prefix. The input list is not changed.
    """
    def chromosome_sort_key(v: Variant):
        # Normalize chromosome name by removing 'chr' prefix
        chrom_clean = v.chrom
        if chrom_clean.lower().startswith("chr"):
            chrom_clean = chrom_clean[3:]
            
        # Assign rank/sorting order for numeric chromosomes vs sex/mitochondrial chromosomes
        if chrom_clean.isdigit():
            return (0, int(chrom_clean), v.pos)
        else:
            # Handle X, Y, M or other custom chromosome strings after numeric ones
            mapping = {"X": 1, "Y": 2, "M": 3, "MT": 3}
            rank = mapping.get(chrom_clean.upper(), 4)
            return (1, rank, chrom_clean.upper(), v.pos)

    return sorted(variants, key=chromosome_sort_key)