# Modified Hybrid Encryption System with Security Analysis

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Cryptography](https://img.shields.io/badge/Cryptography-ECC%20%2B%20AES-green)
![Security](https://img.shields.io/badge/Security-Analysis%20Dashboard-purple)
![Tests](https://img.shields.io/badge/Tests-pytest-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

A portfolio-quality cybersecurity research and engineering project that demonstrates a modified hybrid encryption workflow using **ECC/ECDH key exchange**, **AES-256-CBC encryption**, **SHA-256 integrity verification**, and statistical security analysis.

The project preserves the original research objective: compare a baseline hybrid encryption model with an enhanced model that adds nonce-based session keys, derived round keys, multi-layer AES encryption, and measurable security analysis.

## Problem Statement

Traditional hybrid encryption systems commonly use asymmetric cryptography for key exchange and a single symmetric encryption layer for data protection. While effective, many academic implementations do not include dynamic session handling, attack simulation, file encryption workflows, or measurable cryptographic analysis.

This project addresses that gap by building a complete experimental framework for encrypting text/files, simulating secure transmission, comparing baseline and proposed models, and evaluating metrics such as entropy, avalanche effect, NPCR, UACI, correlation, throughput, encryption time, and decryption time.

## Key Features

- Baseline hybrid encryption model using ECDH + AES.
- Proposed hybrid encryption model using ECDH, nonce/timestamp session keys, three derived AES keys, and multi-layer AES encryption.
- SHA-256 integrity verification after decryption.
- Text encryption and file encryption support.
- Command-line interface for repeatable demos.
- Streamlit dashboard for interactive visualization.
- Attack simulations for brute force and MITM interception.
- Benchmark script with CSV report output.
- Pytest unit tests for crypto round trips, tamper detection, serialization, and metrics.
- Mermaid architecture diagrams and research-style documentation.

## System Architecture

```mermaid
flowchart LR
    User["User / CLI / Streamlit UI"] --> Input["Text or File Input"]
    Input --> Model["Proposed Hybrid Model"]
    Model --> ECC["ECC Key Pair + ECDH Shared Secret"]
    ECC --> Session["Nonce + Timestamp + SHA-256 Session Key"]
    Session --> Keys["K1, K2, K3 Round Keys"]
    Keys --> AES1["AES-256-CBC Layer 1"]
    AES1 --> AES2["AES-256-CBC Layer 2"]
    AES2 --> AES3["AES-256-CBC Layer 3"]
    Input --> Hash["SHA-256 Integrity Hash"]
    AES3 --> Payload["Encrypted Payload"]
    Hash --> Payload
    Payload --> Analysis["Entropy / Avalanche / NPCR / UACI / Correlation"]
    Payload --> Decrypt["Reverse Decryption + Integrity Verification"]
```

More architecture detail is available in [docs/architecture.md](docs/architecture.md).

## Encryption Workflow

1. Generate ECC key pairs for sender and receiver.
2. Compute an ECDH shared secret.
3. Generate a random nonce and timestamp.
4. Derive a SHA-256 session key from the shared secret, nonce, and timestamp.
5. Derive three AES-256 round keys from the session key.
6. Encrypt plaintext through three AES-CBC layers.
7. Generate a SHA-256 integrity hash of the plaintext.
8. Decrypt in reverse order and verify the recovered plaintext hash.

## Repository Structure

```text
Hybrid-Encryption-System/
├── analysis/              # Entropy, avalanche, NPCR, UACI, correlation, throughput
├── crypto/                # AES, ECC, key derivation, integrity, hybrid models
├── network/               # Secure channel and attack simulations
├── visualization/         # Streamlit charts and dashboard components
├── src/                   # CLI and portfolio-friendly package wrappers
├── scripts/               # Benchmarking utilities
├── tests/                 # Pytest test suite
├── docs/                  # Architecture and workflow documentation
├── reports/               # Security reports and benchmark CSV output
├── sample_data/           # Example plaintext inputs
├── app.py                 # Streamlit dashboard
├── requirements.txt
└── LICENSE
```

## Installation Guide

```bash
git clone <your-repository-url>
cd hybrid_crypto_project
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On Linux/macOS, activate the environment with:

```bash
source .venv/bin/activate
```

## CLI Usage Examples

Encrypt text and save a portable JSON payload:

```bash
python -m src.cli encrypt-text "Hello Secure World" -o sample_data/encrypted_text.json
```

Decrypt text:

```bash
python -m src.cli decrypt-text sample_data/encrypted_text.json
```

Encrypt a file:

```bash
python -m src.cli encrypt-file sample_data/message.txt -o sample_data/message.enc.json
```

Decrypt a file:

```bash
python -m src.cli decrypt-file sample_data/message.enc.json -o sample_data/message.decrypted.txt
```

Run quick security metrics on text:

```bash
python -m src.cli analyze-text "Modified hybrid encryption analysis"
```

> Note: CLI JSON payloads include demo key material so encrypted examples can be decrypted across separate commands. This is suitable for academic demonstration, not production key management.

## Streamlit Dashboard

Run the interactive dashboard:

```bash
streamlit run app.py
```

Dashboard sections include:

- Encryption Playground
- File Encryption
- Secure Transmission Simulation
- Attack Simulation
- Security Metrics Dashboard

## Benchmarking

Run the benchmark script:

```bash
python scripts/benchmark.py --iterations 10 --sizes 64 1024 4096 --output reports/benchmark_results.csv
```

The generated CSV compares baseline and proposed models across:

- Average encryption time
- Average decryption time
- Throughput
- Entropy
- Avalanche effect
- NPCR
- UACI

## Security Analysis Metrics

| Metric | Meaning |
| --- | --- |
| Entropy | Randomness of ciphertext byte distribution |
| Avalanche Effect | Percentage of ciphertext bit changes after a small plaintext change |
| NPCR | Byte-position change rate between ciphertext samples |
| UACI | Average byte intensity change between ciphertext samples |
| Correlation | Linear relationship between adjacent ciphertext bytes |
| Throughput | Encryption performance in MB/s |

See [reports/security_analysis_report.md](reports/security_analysis_report.md) for a research-style summary.

## Results and Findings

- The baseline model provides a standard ECDH + AES hybrid encryption reference point.
- The proposed model adds nonce/timestamp session key generation and multiple derived AES keys.
- Re-encrypting the same plaintext produces different ciphertext due to fresh nonces, timestamps, and AES IVs.
- SHA-256 integrity verification detects tampering after decryption.
- Benchmark results should be regenerated on the target machine because timing depends on CPU, Python version, and installed cryptography backend.

## Testing

```bash
pytest
```

The test suite verifies:

- Baseline encryption/decryption round trip.
- Proposed encryption/decryption round trip.
- Tampered ciphertext failure behavior.
- Portable payload serialization.
- Core analysis metric edge cases.

## Future Improvements

- Add authenticated encryption mode support such as AES-GCM while retaining the current CBC implementation for research comparison.
- Separate long-term identity keys from per-session ECDH keys.
- Add structured JSON/HTML report generation for benchmark results.
- Add CI workflow for automated tests.
- Add richer sample datasets for text, image, and binary file analysis.
- Package the CLI as an installable console script.

## Academic Scope

This project is intended for final-year Computer Science portfolio demonstration in AI/ML and Cybersecurity tracks. It emphasizes secure software organization, cryptographic experimentation, statistical analysis, and explainable engineering documentation.
