import streamlit as st
import hashlib
from utils.data_conversion import bytes_to_b64str

def render_encryption_pipeline(payload: dict, model_type: str = "Proposed"):
    """Renders a visual step-by-step pipeline of the encryption process."""
    st.markdown(f"### 🔐 {model_type} Encryption Pipeline")
    
    if model_type == "Proposed":
        st.info("Step 1 & 2: ECC Key Exchange & Shared Secret generated.")
        with st.expander("View Shared Secret"):
            st.code(bytes_to_b64str(payload.get("shared_secret", b"")))
            
        st.info("Step 3 & 4: Nonce and Session Key derived using SHA256.")
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Nonce:**")
            st.code(bytes_to_b64str(payload.get("nonce", b"")))
        with col2:
            st.write("**Session Key:**")
            st.code(bytes_to_b64str(payload.get("session_key", b"")))
            
        st.info("Step 5: Multiple round keys generated for AES.")
        keys = payload.get("keys", [])
        if keys:
            for i, k in enumerate(keys):
                st.write(f"**Round {i+1} Key:**")
                st.code(bytes_to_b64str(k))
                
        st.info("Step 6: Multi-layer AES Encryption Applied.")
        st.success("Final Ciphertext Generated!")
        st.code(bytes_to_b64str(payload.get("ciphertext", b"")))
        
        st.info("Step 7: Integrity hash appended.")
        st.code(bytes_to_b64str(payload.get("integrity_hash", b"")))

def render_file_encryption_demonstration(file_name: str, file_bytes: bytes, enc_result: dict, dec_result: dict):
    """Renders an interactive demonstration of the file encryption pipeline."""
    st.markdown("---")
    st.markdown("### 🔍 Encryption & Decryption Demonstration")
    st.info("This section helps visually understand what happens internally when a file is encrypted.")

    payload = enc_result["payload"]
    original_size = enc_result["original_size"]
    recovered_bytes = dec_result["plaintext"]

    with st.expander("1. Plaintext File Representation"):
        st.write(f"**File Name:** {file_name}")
        st.write(f"**File Size:** {original_size} bytes")
        st.write("Files are converted into **byte streams (plaintext)** before cryptographic processing.")
        st.write("**Plaintext Bytes (HEX) [First 64 bytes]:**")
        st.code(file_bytes[:64].hex(' ').upper())

    with st.expander("2. ECC Key Exchange"):
        st.write("The system generates an ECC key pair using **SECP384R1** and derives a shared secret through **ECDH**.")
        st.text("Client Private Key → Client Public Key\nServer Private Key → Server Public Key\n↓\nECDH Shared Secret Generated")
        st.write("**Shared Secret (Base64):**")
        st.code(bytes_to_b64str(payload.get("shared_secret", b"")))

    with st.expander("3. Dynamic Key Derivation"):
        st.write("The session key is created using:")
        st.text("Shared Secret + Nonce + Timestamp\n↓\nDynamic Session Key")
        st.write("The system derives **multi-round encryption keys** from this dynamic input.")
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Nonce (Base64):**")
            st.code(bytes_to_b64str(payload.get("nonce", b"")))
        with col2:
            st.write("**Session Key (Base64):**")
            st.code(bytes_to_b64str(payload.get("session_key", b"")))

    with st.expander("4. 3-Layer AES Encryption"):
        st.write("The proposed model applies **three sequential AES-256-CBC encryption layers**.")
        st.text("Plaintext\n↓ AES Layer 1\n↓ AES Layer 2\n↓ AES Layer 3\n↓\nCiphertext")
        st.write("**Ciphertext (HEX) [First 64 bytes]:**")
        st.code(payload.get("ciphertext", b"")[:64].hex(' ').upper())

    with st.expander("5. Secure File Output"):
        st.write("The encrypted file package contains:")
        st.markdown("- Ciphertext\n- Nonce\n- Integrity hash")
        st.write("This secure package represents the encrypted file that gets downloaded.")

    with st.expander("6. Decryption Process"):
        st.write("The reverse pipeline when the file is decrypted.")
        st.text("Ciphertext\n↓ AES Layer 3 Decryption\n↓ AES Layer 2 Decryption\n↓ AES Layer 1 Decryption\n↓\nRecovered Plaintext Bytes")
        st.write("**Recovered Plaintext Bytes (HEX) [First 64 bytes]:**")
        st.code(recovered_bytes[:64].hex(' ').upper())

    with st.expander("7. SHA-256 Integrity Verification"):
        st.write("The system verifies file integrity using **SHA-256 hashing**.")
        st.text("Original File → SHA-256 Hash Generated\n↓\nEncryption & Transmission\n↓\nAfter Decryption → Hash Recomputed\n↓\nCompare Hashes")
        
        original_hash = payload.get("integrity_hash", hashlib.sha256(file_bytes).digest())
        recovered_hash = hashlib.sha256(recovered_bytes).digest()
        
        st.write("**Original Hash (HEX):**")
        st.code(original_hash.hex())
        st.write("**Recovered Hash (HEX):**")
        st.code(recovered_hash.hex())
        
        if original_hash == recovered_hash:
            st.success("✔ Integrity Verified – File Successfully Recovered")
        else:
            st.error("✖ Integrity Verification Failed")

    with st.expander("8. End-to-End Pipeline Visualization"):
        st.text("File Upload\n↓\nPlaintext Byte Conversion\n↓\nECC Key Exchange (SECP384R1)\n↓\nECDH Shared Secret\n↓\nDynamic Key Derivation (Nonce + Timestamp)\n↓\n3-Layer AES-256-CBC Encryption\n↓\nCiphertext File\n↓\nDecryption\n↓\nRecovered File\n↓\nSHA-256 Integrity Verification")
