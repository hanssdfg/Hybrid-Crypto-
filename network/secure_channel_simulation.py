from crypto.proposed_hybrid_model import ProposedHybridModel

def simulate_transmission(sender_model: ProposedHybridModel, plaintext: bytes) -> dict:
    """Simulates sending data through a secure channel."""
    # Sender encrypts
    payload = sender_model.encrypt(plaintext)
    
    # Simulation block
    channel_data = {
        "status": "Transmitting",
        "interceptable_payload": {
            "ciphertext": payload["ciphertext"],
            "nonce": payload["nonce"],
            "timestamp": payload["timestamp"],
            "integrity_hash": payload["integrity_hash"]
        },
        "full_payload": payload # Contains debug inner details (keys, c1, c2) for visualization
    }
    
    return channel_data
