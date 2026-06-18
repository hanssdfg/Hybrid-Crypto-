from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec

def generate_ecc_key_pair():
    """Generates an ECC key pair (SECP384R1)."""
    private_key = ec.generate_private_key(ec.SECP384R1())
    public_key = private_key.public_key()
    return private_key, public_key

def compute_shared_secret(private_key, peer_public_key):
    """Computes the ECDH shared secret."""
    shared_secret = private_key.exchange(ec.ECDH(), peer_public_key)
    return shared_secret


def private_key_to_pem(private_key) -> bytes:
    """Serialize an ECC private key to unencrypted PEM for local demos/tests."""
    return private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


def public_key_to_pem(public_key) -> bytes:
    """Serialize an ECC public key to PEM."""
    return public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )


def private_key_from_pem(pem_data: bytes):
    """Load an ECC private key from PEM bytes."""
    return serialization.load_pem_private_key(pem_data, password=None)


def public_key_from_pem(pem_data: bytes):
    """Load an ECC public key from PEM bytes."""
    return serialization.load_pem_public_key(pem_data)
