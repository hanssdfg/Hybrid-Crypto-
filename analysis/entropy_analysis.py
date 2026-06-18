import numpy as np
from collections import Counter
import math

def calculate_entropy(data: bytes) -> float:
    """Calculates the Shannon entropy of given bytes."""
    if not data:
        return 0.0
    
    counts = Counter(data)
    probabilities = [count / len(data) for count in counts.values()]
    entropy = -sum(p * math.log2(p) for p in probabilities)
    return entropy
