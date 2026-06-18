"""Benchmark baseline and proposed hybrid encryption models.

Usage:
    python scripts/benchmark.py --iterations 10 --sizes 64 1024 4096
"""

from __future__ import annotations

import argparse
import csv
import os
import statistics
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from analysis.avalanche_analysis import calculate_avalanche_effect
from analysis.entropy_analysis import calculate_entropy
from analysis.npcr_uaci_analysis import calculate_npcr, calculate_uaci
from analysis.performance_metrics import measure_throughput
from crypto.baseline_hybrid_model import BaselineHybridModel
from crypto.proposed_hybrid_model import ProposedHybridModel


def _time_roundtrip(model, plaintext: bytes, proposed: bool) -> dict:
    start_encrypt = time.perf_counter()
    encrypted = model.encrypt(plaintext)
    encrypt_seconds = time.perf_counter() - start_encrypt

    start_decrypt = time.perf_counter()
    decrypted = model.decrypt(encrypted)
    decrypt_seconds = time.perf_counter() - start_decrypt

    ciphertext = encrypted["ciphertext"] if proposed else encrypted
    if decrypted != plaintext:
        raise ValueError("Round-trip verification failed during benchmark.")

    return {
        "encrypt_seconds": encrypt_seconds,
        "decrypt_seconds": decrypt_seconds,
        "throughput_mb_s": measure_throughput(len(plaintext), encrypt_seconds),
        "entropy": calculate_entropy(ciphertext),
        "ciphertext": ciphertext,
    }


def run_benchmark(iterations: int, sizes: list[int]) -> list[dict]:
    rows = []
    for size in sizes:
        for model_name, model, proposed in (
            ("baseline", BaselineHybridModel(), False),
            ("proposed", ProposedHybridModel(), True),
        ):
            results = []
            for _ in range(iterations):
                plaintext = os.urandom(size)
                modified = bytearray(plaintext)
                modified[0] ^= 1
                first = _time_roundtrip(model, plaintext, proposed)
                second = _time_roundtrip(model, bytes(modified), proposed)
                first["avalanche_effect_percent"] = calculate_avalanche_effect(first["ciphertext"], second["ciphertext"])
                first["npcr_percent"] = calculate_npcr(first["ciphertext"], second["ciphertext"])
                first["uaci_percent"] = calculate_uaci(first["ciphertext"], second["ciphertext"])
                results.append(first)

            rows.append(
                {
                    "model": model_name,
                    "payload_size_bytes": size,
                    "iterations": iterations,
                    "avg_encrypt_seconds": statistics.mean(item["encrypt_seconds"] for item in results),
                    "avg_decrypt_seconds": statistics.mean(item["decrypt_seconds"] for item in results),
                    "avg_throughput_mb_s": statistics.mean(item["throughput_mb_s"] for item in results),
                    "avg_entropy": statistics.mean(item["entropy"] for item in results),
                    "avg_avalanche_effect_percent": statistics.mean(item["avalanche_effect_percent"] for item in results),
                    "avg_npcr_percent": statistics.mean(item["npcr_percent"] for item in results),
                    "avg_uaci_percent": statistics.mean(item["uaci_percent"] for item in results),
                }
            )
    return rows


def write_csv(rows: list[dict], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Benchmark hybrid encryption models.")
    parser.add_argument("--iterations", type=int, default=5, help="Iterations per model and payload size.")
    parser.add_argument("--sizes", type=int, nargs="+", default=[64, 1024, 4096], help="Payload sizes in bytes.")
    parser.add_argument("--output", type=Path, default=Path("reports/benchmark_results.csv"), help="CSV report path.")
    args = parser.parse_args()

    rows = run_benchmark(args.iterations, args.sizes)
    write_csv(rows, args.output)
    for row in rows:
        print(row)
    print(f"Benchmark report written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
