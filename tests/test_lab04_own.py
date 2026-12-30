from panel import Variant, sorted_copy, sort_variants
from lookup import kmer_counts, safe_expression

def test_sorted_copy_leaves_input_unchanged():
    original = [5, 2, 9, 1]
    original_copy = list(original)
    result = sorted_copy(original)
    assert result == [1, 2, 5, 9]
    assert original == original_copy  # Proves input list is untouched

def test_sort_variants_chromosome_order():
    vs = [
        Variant("M", 1, "A", "G"),
        Variant("10", 5, "C", "T"),
        Variant("chr2", 9, "G", "A"),
        Variant("X", 3, "T", "C")
    ]
    sorted_vs = sort_variants(vs)
    chroms = [v.chrom for v in sorted_vs]
    assert chroms == ['chr2', '10', 'X', 'M']

def test_kmer_counts_edge_cases():
    # k larger than sequence length returns empty dict
    assert kmer_counts("ATC", 5) == {}
    # empty string returns empty dict
    assert kmer_counts("", 2) == {}

def test_safe_expression_zero_and_missing():
    expr = {"BRCA1": 0.0, "TP53": 12.5}
    # Genuine 0.0 is kept as 0.0
    assert safe_expression(expr, "BRCA1") == 0.0
    # Missing gene returns None without adding key
    assert safe_expression(expr, "MYC") is None
    assert "MYC" not in expr