# Security Analysis Report

## Objective

This project evaluates a modified hybrid encryption workflow that combines ECC-based ECDH key exchange, nonce-driven SHA-256 session key generation, multi-layer AES-256-CBC encryption, and SHA-256 integrity verification.

## Metrics

| Metric | Purpose | Expected Interpretation |
| --- | --- | --- |
| Entropy | Measures ciphertext randomness | Higher values indicate stronger byte-level randomness |
| Avalanche Effect | Measures bit changes after a small plaintext change | Values near 50% are desirable for bit-level diffusion |
| NPCR | Measures byte-position change rate | Higher values indicate stronger ciphertext variability |
| UACI | Measures average byte intensity change | Higher values indicate stronger byte-level difference |
| Correlation | Measures adjacent-byte relationship | Values close to 0 indicate low linear correlation |
| Throughput | Measures encryption speed | Higher MB/s indicates better performance |

## Findings Summary

- The baseline model demonstrates traditional hybrid encryption: ECDH shared secret generation followed by AES encryption.
- The proposed model extends the baseline with nonce and timestamp based session keys, derived round keys, three AES encryption layers, and plaintext integrity verification.
- The proposed model is expected to produce different ciphertext for repeated plaintext because each encryption call uses a fresh nonce, timestamp, and AES IVs.
- Benchmark values should be regenerated on the target machine with `python scripts/benchmark.py` because timing results depend on hardware and Python environment.

## Security Notes

- This project is designed for academic analysis and portfolio demonstration.
- AES-CBC is used to preserve the original research implementation. Production systems should prefer authenticated encryption modes such as AES-GCM or ChaCha20-Poly1305.
- CLI payloads can include private key material for local demonstration so data can be decrypted across separate commands. Do not use that payload format for real secret exchange.
