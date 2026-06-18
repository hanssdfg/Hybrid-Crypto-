from crypto.ecc_key_exchange import (
    compute_shared_secret,
    generate_ecc_key_pair,
    private_key_from_pem,
    private_key_to_pem,
    public_key_from_pem,
    public_key_to_pem,
)
from crypto.key_derivation import generate_nonce, generate_session_key, derive_multiple_keys
from crypto.aes_encryption import aes_encrypt, aes_decrypt
from crypto.integrity_verification import generate_integrity_hash, verify_integrity
import time

class ProposedHybridModel:
    def __init__(
        self,
        sender_private=None,
        sender_public=None,
        receiver_private=None,
        receiver_public=None,
    ):
        if sender_private is None or sender_public is None:
            sender_private, sender_public = generate_ecc_key_pair()
        if receiver_private is None or receiver_public is None:
            receiver_private, receiver_public = generate_ecc_key_pair()

        self.sender_private = sender_private
        self.sender_public = sender_public
        self.receiver_private = receiver_private
        self.receiver_public = receiver_public

    def export_key_material(self) -> dict:
        """Export demo key material so CLI payloads can be decrypted later.

        This preserves the original ECDH flow while making command-line examples
        reproducible across separate Python processes. Do not publish private
        keys from real systems.
        """
        return {
            "sender_private_pem": private_key_to_pem(self.sender_private).decode("utf-8"),
            "sender_public_pem": public_key_to_pem(self.sender_public).decode("utf-8"),
            "receiver_private_pem": private_key_to_pem(self.receiver_private).decode("utf-8"),
            "receiver_public_pem": public_key_to_pem(self.receiver_public).decode("utf-8"),
        }

    @classmethod
    def from_key_material(cls, key_material: dict):
        """Create a model from key material exported by export_key_material."""
        return cls(
            sender_private=private_key_from_pem(key_material["sender_private_pem"].encode("utf-8")),
            sender_public=public_key_from_pem(key_material["sender_public_pem"].encode("utf-8")),
            receiver_private=private_key_from_pem(key_material["receiver_private_pem"].encode("utf-8")),
            receiver_public=public_key_from_pem(key_material["receiver_public_pem"].encode("utf-8")),
        )
        
    def encrypt(self, plaintext: bytes) -> dict:
        # Step 1 & 2: Key exchange and shared secret
        shared_secret = compute_shared_secret(self.sender_private, self.receiver_public)
        
        # Step 3: Generate nonce
        nonce = generate_nonce()
        ts = str(time.time())
        
        # Step 4: Generate session key
        session_key = generate_session_key(shared_secret, nonce, ts)
        
        # Step 5: Derive multiple encryption keys
        keys = derive_multiple_keys(session_key, rounds=3)
        
        # Step 6: Multi-layer encryption
        c1 = aes_encrypt(plaintext, keys[0])
        c2 = aes_encrypt(c1, keys[1])
        c3 = aes_encrypt(c2, keys[2])
        
        # Step 7: Integrity hash
        integrity_hash = generate_integrity_hash(plaintext)
        
        return {
            "ciphertext": c3,
            "nonce": nonce,
            "timestamp": ts,
            "integrity_hash": integrity_hash,
            # Used for visualizations
            "shared_secret": shared_secret,
            "session_key": session_key,
            "keys": keys,
            "c1": c1,
            "c2": c2
        }
        
    def decrypt(self, payload: dict) -> bytes:
        ciphertext = payload["ciphertext"]
        nonce = payload["nonce"]
        ts = payload["timestamp"]
        integrity_hash = payload["integrity_hash"]
        
        # Step 2: Recompute session key using shared secret and nonce
        shared_secret = compute_shared_secret(self.receiver_private, self.sender_public)
        session_key = generate_session_key(shared_secret, nonce, ts)
        
        # Step 3: Regenerate derived keys
        keys = derive_multiple_keys(session_key, rounds=3)
        
        # Step 4: Decrypt sequentially
        c2_decrypted = aes_decrypt(ciphertext, keys[2])
        c1_decrypted = aes_decrypt(c2_decrypted, keys[1])
        plaintext = aes_decrypt(c1_decrypted, keys[0])
        
        # Step 5: Verify integrity
        is_valid = verify_integrity(plaintext, integrity_hash)
        if not is_valid:
            raise ValueError("Integrity verification failed.")
            
        return plaintext
