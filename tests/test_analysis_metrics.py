from analysis.avalanche_analysis import calculate_avalanche_effect
from analysis.entropy_analysis import calculate_entropy
from analysis.npcr_uaci_analysis import calculate_npcr, calculate_uaci


def test_entropy_handles_empty_input():
    assert calculate_entropy(b"") == 0.0


def test_entropy_for_repeated_bytes_is_zero():
    assert calculate_entropy(b"\x00" * 32) == 0.0


def test_avalanche_effect_counts_bit_changes():
    assert calculate_avalanche_effect(b"\x00", b"\xff") == 100.0


def test_npcr_and_uaci_for_opposite_bytes():
    assert calculate_npcr(b"\x00", b"\xff") == 100.0
    assert calculate_uaci(b"\x00", b"\xff") == 100.0
