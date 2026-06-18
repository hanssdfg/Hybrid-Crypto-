import hashlib
import time
import os

def derive_aes_key(shared_secret: bytes) -> bytes:
    """Derives a single AES key from a shared secret using SHA256 (Baseline model)."""
    return hashlib.sha256(shared_secret).digest()

def generate_nonce() -> bytes:
    """Generates a random 16-byte nonce."""
    return os.urandom(16)

def generate_session_key(shared_secret: bytes, nonce: bytes, ts: str = None) -> bytes:
    """Generates a dynamic session key from shared secret, nonce, and a timestamp."""
    if ts is None:
        ts = str(time.time())
    data_to_hash = shared_secret + nonce + ts.encode('utf-8')
    return hashlib.sha256(data_to_hash).digest()

def derive_multiple_keys(session_key: bytes, rounds: int = 3) -> list:
    """Derives multiple keys for multi-round encryption."""
    keys = []
    for i in range(1, rounds + 1):
        round_material = session_key + f"round{i}".encode('utf-8')
        round_key = hashlib.sha256(round_material).digest()
        keys.append(round_key)
    return keys
