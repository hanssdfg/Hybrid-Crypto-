import numpy as np

def calculate_correlation(data: bytes) -> float:
    """Calculates correlation between adjacent bytes in the ciphertext."""
    if len(data) < 2:
        return 0.0
        
    arr = np.frombuffer(data, dtype=np.uint8)
    x = arr[:-1]
    y = arr[1:]
    
    # Prevent division by zero if all values are identical
    if np.std(x) == 0 or np.std(y) == 0:
        return 0.0
        
    correlation_matrix = np.corrcoef(x, y)
    return correlation_matrix[0, 1]
