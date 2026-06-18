# Architecture

## System Components

```mermaid
flowchart LR
    User["User / CLI / Streamlit UI"] --> Input["Text or File Input"]
    Input --> Model["Proposed Hybrid Model"]
    Model --> ECC["ECC Key Pair + ECDH Shared Secret"]
    ECC --> Session["Nonce + Timestamp + SHA-256 Session Key"]
    Session --> Keys["Round Key Derivation"]
    Keys --> AES1["AES-256-CBC Round 1"]
    AES1 --> AES2["AES-256-CBC Round 2"]
    AES2 --> AES3["AES-256-CBC Round 3"]
    Input --> Hash["SHA-256 Integrity Hash"]
    AES3 --> Payload["Encrypted Payload"]
    Hash --> Payload
    Payload --> Analysis["Entropy / Avalanche / NPCR / UACI / Correlation"]
    Payload --> Decrypt["Reverse Decryption + Integrity Verification"]
```

## Encryption Workflow

```mermaid
sequenceDiagram
    participant S as Sender
    participant R as Receiver
    participant C as Insecure Channel
    S->>S: Generate ECC sender key pair
    R->>R: Generate ECC receiver key pair
    S->>S: Compute ECDH shared secret
    S->>S: Generate nonce and timestamp
    S->>S: Derive session key with SHA-256
    S->>S: Derive K1, K2, K3
    S->>S: Encrypt plaintext through 3 AES layers
    S->>S: Generate SHA-256 integrity hash
    S->>C: Send ciphertext, nonce, timestamp, hash
    C->>R: Deliver encrypted payload
    R->>R: Recompute shared secret and session keys
    R->>R: Decrypt AES layers in reverse
    R->>R: Verify SHA-256 integrity hash
```

## Repository Layout

```text
Hybrid-Encryption-System/
├── analysis/              # Entropy, avalanche, NPCR, UACI, correlation, throughput
├── crypto/                # AES, ECC, key derivation, model implementations
├── network/               # Secure channel and attack simulations
├── visualization/         # Streamlit dashboard charts and components
├── src/                   # Portfolio-friendly package wrappers and CLI
├── scripts/               # Benchmarking utilities
├── tests/                 # Pytest unit tests
├── docs/                  # Architecture and workflow documentation
├── reports/               # Security analysis and benchmark outputs
└── sample_data/           # Example plaintext files
```
