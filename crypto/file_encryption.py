import time
from crypto.proposed_hybrid_model import ProposedHybridModel

def encrypt_file(file_content: bytes, model: ProposedHybridModel) -> dict:
    start_time = time.time()
    payload = model.encrypt(file_content)
    end_time = time.time()
    
    return {
        "payload": payload,
        "encryption_time": end_time - start_time,
        "original_size": len(file_content),
        "encrypted_size": len(payload["ciphertext"])
    }

def decrypt_file(payload: dict, model: ProposedHybridModel) -> dict:
    start_time = time.time()
    plaintext = model.decrypt(payload)
    end_time = time.time()
    
    return {
        "plaintext": plaintext,
        "decryption_time": end_time - start_time
    }
