from utils.bit_utils import bytes_to_bits

def calculate_avalanche_effect(cipher1: bytes, cipher2: bytes) -> float:
    """Calculates the percentage of bit changes between two ciphertexts."""
    bits1 = bytes_to_bits(cipher1)
    bits2 = bytes_to_bits(cipher2)
    
    # Ensure they are the same length by padding if necessary
    min_len = min(len(bits1), len(bits2))
    max_len = max(len(bits1), len(bits2))
    
    differences = sum(1 for i in range(min_len) if bits1[i] != bits2[i])
    differences += (max_len - min_len) # Any extra bits count as differences
    
    total_bits = max_len
    if total_bits == 0:
        return 0.0
        
    avalanche = (differences / total_bits) * 100
    return avalanche
