"""Security analysis helpers exposed through the source layout."""

from analysis.avalanche_analysis import calculate_avalanche_effect
from analysis.correlation_analysis import calculate_correlation
from analysis.entropy_analysis import calculate_entropy
from analysis.npcr_uaci_analysis import calculate_npcr, calculate_uaci

__all__ = [
    "calculate_avalanche_effect",
    "calculate_correlation",
    "calculate_entropy",
    "calculate_npcr",
    "calculate_uaci",
]
