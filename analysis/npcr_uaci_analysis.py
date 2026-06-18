def calculate_npcr(cipher1: bytes, cipher2: bytes) -> float:
    """Number of Pixel Change Rate (adapted for byte arrays)."""
    if not cipher1 or not cipher2:
        return 0.0
        
    min_len = min(len(cipher1), len(cipher2))
    max_len = max(len(cipher1), len(cipher2))
    
    differences = sum(1 for i in range(min_len) if cipher1[i] != cipher2[i])
    differences += (max_len - min_len)
    
    return (differences / max_len) * 100

def calculate_uaci(cipher1: bytes, cipher2: bytes) -> float:
    """Unified Average Changing Intensity (adapted for byte arrays)."""
    if not cipher1 or not cipher2:
        return 0.0
        
    min_len = min(len(cipher1), len(cipher2))
    max_len = max(len(cipher1), len(cipher2))
    
    diff_sum = sum(abs(cipher1[i] - cipher2[i]) for i in range(min_len))
    diff_sum += (max_len - min_len) * 255
    
    return (diff_sum / (max_len * 255)) * 100
