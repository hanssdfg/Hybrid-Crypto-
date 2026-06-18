from crypto.ecc_key_exchange import generate_ecc_key_pair, compute_shared_secret
from crypto.key_derivation import derive_aes_key
from crypto.aes_encryption import aes_encrypt, aes_decrypt

class BaselineHybridModel:
    def __init__(self):
        self.sender_private, self.sender_public = generate_ecc_key_pair()
        self.receiver_private, self.receiver_public = generate_ecc_key_pair()
        
    def encrypt(self, plaintext: bytes) -> tuple:
        # Step 1 & 2: ECC key exchange and shared secret
        shared_secret = compute_shared_secret(self.sender_private, self.receiver_public)
        # Step 3: Derive AES key using SHA256
        aes_key = derive_aes_key(shared_secret)
        # Step 4 & 5: Encrypt plaintext using AES
        ciphertext = aes_encrypt(plaintext, aes_key)
        
        return ciphertext
        
    def decrypt(self, ciphertext: bytes) -> bytes:
        # Receiver recomputes shared secret
        shared_secret = compute_shared_secret(self.receiver_private, self.sender_public)
        # Re-derive AES key
        aes_key = derive_aes_key(shared_secret)
        # Decrypt ciphertext
        plaintext = aes_decrypt(ciphertext, aes_key)
        return plaintext
