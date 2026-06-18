"""Command-line interface for text/file encryption and security analysis."""

from __future__ import annotations

import argparse
import logging
import sys
import time
from pathlib import Path
from typing import Optional

from analysis.avalanche_analysis import calculate_avalanche_effect
from analysis.correlation_analysis import calculate_correlation
from analysis.entropy_analysis import calculate_entropy
from analysis.npcr_uaci_analysis import calculate_npcr, calculate_uaci
from crypto.payload_serialization import read_payload_file, write_payload_file
from crypto.proposed_hybrid_model import ProposedHybridModel
from utils.data_conversion import bytes_to_b64str

LOGGER = logging.getLogger("hybrid_crypto")


def configure_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")


def _load_model_from_payload(path: Path) -> tuple[ProposedHybridModel, dict, dict]:
    payload, key_material, metadata = read_payload_file(path)
    if not key_material:
        raise ValueError("Encrypted payload does not contain demo key material.")
    return ProposedHybridModel.from_key_material(key_material), payload, metadata


def encrypt_text(args: argparse.Namespace) -> int:
    model = ProposedHybridModel()
    plaintext = args.text.encode("utf-8")
    start = time.perf_counter()
    payload = model.encrypt(plaintext)
    elapsed = time.perf_counter() - start

    if args.output:
        write_payload_file(
            args.output,
            payload,
            key_material=model.export_key_material(),
            metadata={"type": "text", "plaintext_size": len(plaintext), "encryption_time_seconds": elapsed},
        )
        LOGGER.info("Encrypted text payload written to %s", args.output)
    else:
        print(bytes_to_b64str(payload["ciphertext"]))
    LOGGER.info("Encryption completed in %.6f seconds", elapsed)
    return 0


def decrypt_text(args: argparse.Namespace) -> int:
    model, payload, _metadata = _load_model_from_payload(args.input)
    plaintext = model.decrypt(payload).decode("utf-8")
    if args.output:
        Path(args.output).write_text(plaintext, encoding="utf-8")
        LOGGER.info("Decrypted text written to %s", args.output)
    else:
        print(plaintext)
    return 0


def encrypt_file(args: argparse.Namespace) -> int:
    model = ProposedHybridModel()
    plaintext = Path(args.input).read_bytes()
    start = time.perf_counter()
    payload = model.encrypt(plaintext)
    elapsed = time.perf_counter() - start
    write_payload_file(
        args.output,
        payload,
        key_material=model.export_key_material(),
        metadata={
            "type": "file",
            "source_file": str(args.input),
            "plaintext_size": len(plaintext),
            "encryption_time_seconds": elapsed,
        },
    )
    LOGGER.info("Encrypted file payload written to %s", args.output)
    LOGGER.info("Encryption completed in %.6f seconds", elapsed)
    return 0


def decrypt_file(args: argparse.Namespace) -> int:
    model, payload, _metadata = _load_model_from_payload(args.input)
    plaintext = model.decrypt(payload)
    Path(args.output).write_bytes(plaintext)
    LOGGER.info("Decrypted file written to %s", args.output)
    return 0


def analyze_text(args: argparse.Namespace) -> int:
    model = ProposedHybridModel()
    plaintext = args.text.encode("utf-8")
    modified = bytearray(plaintext)
    if modified:
        modified[0] ^= 1

    payload_1 = model.encrypt(plaintext)
    payload_2 = model.encrypt(bytes(modified))
    cipher_1 = payload_1["ciphertext"]
    cipher_2 = payload_2["ciphertext"]

    metrics = {
        "entropy": calculate_entropy(cipher_1),
        "avalanche_effect_percent": calculate_avalanche_effect(cipher_1, cipher_2),
        "npcr_percent": calculate_npcr(cipher_1, cipher_2),
        "uaci_percent": calculate_uaci(cipher_1, cipher_2),
        "adjacent_byte_correlation": calculate_correlation(cipher_1),
    }
    for name, value in metrics.items():
        print(f"{name}: {value:.6f}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hybrid-crypto",
        description="Modified Hybrid Encryption System with Security Analysis",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    encrypt_text_parser = subparsers.add_parser("encrypt-text", help="Encrypt a UTF-8 text message.")
    encrypt_text_parser.add_argument("text", help="Plaintext message.")
    encrypt_text_parser.add_argument("-o", "--output", type=Path, help="Write portable encrypted JSON payload.")
    encrypt_text_parser.set_defaults(func=encrypt_text)

    decrypt_text_parser = subparsers.add_parser("decrypt-text", help="Decrypt a text JSON payload.")
    decrypt_text_parser.add_argument("input", type=Path, help="Encrypted JSON payload.")
    decrypt_text_parser.add_argument("-o", "--output", type=Path, help="Optional plaintext output file.")
    decrypt_text_parser.set_defaults(func=decrypt_text)

    encrypt_file_parser = subparsers.add_parser("encrypt-file", help="Encrypt a file into a JSON payload.")
    encrypt_file_parser.add_argument("input", type=Path, help="Input file path.")
    encrypt_file_parser.add_argument("-o", "--output", type=Path, required=True, help="Encrypted JSON output path.")
    encrypt_file_parser.set_defaults(func=encrypt_file)

    decrypt_file_parser = subparsers.add_parser("decrypt-file", help="Decrypt a JSON payload into a file.")
    decrypt_file_parser.add_argument("input", type=Path, help="Encrypted JSON payload.")
    decrypt_file_parser.add_argument("-o", "--output", type=Path, required=True, help="Decrypted file output path.")
    decrypt_file_parser.set_defaults(func=decrypt_file)

    analyze_parser = subparsers.add_parser("analyze-text", help="Encrypt text and print security metrics.")
    analyze_parser.add_argument("text", help="Plaintext message to analyze.")
    analyze_parser.set_defaults(func=analyze_text)

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    configure_logging(args.verbose)
    try:
        return args.func(args)
    except Exception as exc:
        LOGGER.error("%s", exc)
        if args.verbose:
            LOGGER.exception("Detailed error")
        return 1


if __name__ == "__main__":
    sys.exit(main())
