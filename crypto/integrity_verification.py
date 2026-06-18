import hashlib

def generate_integrity_hash(data: bytes) -> bytes:
    """Generates a SHA256 hash of the given data."""
    return hashlib.sha256(data).digest()

def verify_integrity(data: bytes, received_hash: bytes) -> bool:
    """Verifies that the SHA256 hash of the data matches the received hash."""
    return generate_integrity_hash(data) == received_hash
