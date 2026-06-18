# Usage Examples

## Text Encryption

```bash
python -m src.cli encrypt-text "Hello Secure World" -o sample_data/encrypted_text.json
python -m src.cli decrypt-text sample_data/encrypted_text.json
```

Expected decrypted output:

```text
Hello Secure World
```

## File Encryption

```bash
python -m src.cli encrypt-file sample_data/message.txt -o sample_data/message.enc.json
python -m src.cli decrypt-file sample_data/message.enc.json -o sample_data/message.decrypted.txt
```

Verify the decrypted file on Windows:

```bash
fc sample_data\message.txt sample_data\message.decrypted.txt
```

## Security Analysis

```bash
python -m src.cli analyze-text "Modified hybrid encryption analysis"
```

Example metrics:

```text
entropy: 6.492035
avalanche_effect_percent: 47.167969
npcr_percent: 98.437500
uaci_percent: 34.387255
adjacent_byte_correlation: 0.046191
```

Values vary between runs because the proposed model uses fresh nonces, timestamps, and AES IVs.
