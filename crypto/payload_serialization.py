"""JSON serialization helpers for encrypted payloads.

The cryptographic model returns byte-heavy Python dictionaries. These helpers
convert that structure to GitHub- and CLI-friendly JSON without changing the
underlying encryption logic.
"""

import base64
import json
from pathlib import Path
from typing import Any, Optional, Union

BYTES_FIELDS = {
    "ciphertext",
    "nonce",
    "integrity_hash",
    "shared_secret",
    "session_key",
    "c1",
    "c2",
}


def _encode_value(key: str, value: Any) -> Any:
    if isinstance(value, bytes):
        return {
            "__bytes__": True,
            "encoding": "base64",
            "value": base64.b64encode(value).decode("ascii"),
        }
    if isinstance(value, list):
        return [_encode_value(key, item) for item in value]
    if isinstance(value, dict):
        return {nested_key: _encode_value(nested_key, nested_value) for nested_key, nested_value in value.items()}
    return value


def _decode_value(key: str, value: Any) -> Any:
    if isinstance(value, dict) and value.get("__bytes__") is True:
        return base64.b64decode(value["value"].encode("ascii"))
    if isinstance(value, list):
        return [_decode_value(key, item) for item in value]
    if isinstance(value, dict):
        return {nested_key: _decode_value(nested_key, nested_value) for nested_key, nested_value in value.items()}
    return value


def to_json_document(payload: dict, key_material: Optional[dict] = None, metadata: Optional[dict] = None) -> dict:
    """Build a portable JSON document for encrypted data."""
    return {
        "format": "hybrid-crypto-payload-v1",
        "metadata": metadata or {},
        "payload": _encode_value("payload", payload),
        "key_material": key_material,
        "security_note": "Private keys are included only for local demonstration and testing.",
    }


def from_json_document(document: dict) -> tuple[dict, Optional[dict], dict]:
    """Decode a payload document into payload, key material, and metadata."""
    if document.get("format") != "hybrid-crypto-payload-v1":
        raise ValueError("Unsupported encrypted payload format.")
    payload = _decode_value("payload", document["payload"])
    return payload, document.get("key_material"), document.get("metadata", {})


def write_payload_file(
    path: Union[str, Path],
    payload: dict,
    key_material: Optional[dict] = None,
    metadata: Optional[dict] = None,
) -> None:
    document = to_json_document(payload, key_material=key_material, metadata=metadata)
    Path(path).write_text(json.dumps(document, indent=2), encoding="utf-8")


def read_payload_file(path: Union[str, Path]) -> tuple[dict, Optional[dict], dict]:
    document = json.loads(Path(path).read_text(encoding="utf-8"))
    return from_json_document(document)
