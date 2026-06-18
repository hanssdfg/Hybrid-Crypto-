def str_to_bits(s):
    """Convert string to list of bits."""
    result = []
    for c in s:
        bits = bin(ord(c))[2:].zfill(8)
        result.extend([int(b) for b in bits])
    return result

def bytes_to_bits(b):
    """Convert bytes to list of bits."""
    result = []
    for byte in b:
        bits = bin(byte)[2:].zfill(8)
        result.extend([int(b) for b in bits])
    return result
