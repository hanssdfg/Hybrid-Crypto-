import pytest

from crypto.baseline_hybrid_model import BaselineHybridModel
from crypto.payload_serialization import from_json_document, to_json_document
from crypto.proposed_hybrid_model import ProposedHybridModel


def test_baseline_model_roundtrip():
    model = BaselineHybridModel()
    plaintext = b"final year cybersecurity project"

    ciphertext = model.encrypt(plaintext)

    assert ciphertext != plaintext
    assert model.decrypt(ciphertext) == plaintext


def test_proposed_model_roundtrip():
    model = ProposedHybridModel()
    plaintext = b"modified hybrid encryption system"

    payload = model.encrypt(plaintext)

    assert payload["ciphertext"] != plaintext
    assert model.decrypt(payload) == plaintext


def test_proposed_model_detects_tampered_ciphertext():
    model = ProposedHybridModel()
    payload = model.encrypt(b"integrity protected message")
    payload["ciphertext"] = payload["ciphertext"][:-1] + bytes([payload["ciphertext"][-1] ^ 1])

    with pytest.raises(ValueError):
        model.decrypt(payload)


def test_payload_serialization_roundtrip_with_exported_keys():
    model = ProposedHybridModel()
    plaintext = b"portable encrypted payload"
    payload = model.encrypt(plaintext)
    document = to_json_document(payload, key_material=model.export_key_material())

    restored_payload, key_material, _metadata = from_json_document(document)
    restored_model = ProposedHybridModel.from_key_material(key_material)

    assert restored_model.decrypt(restored_payload) == plaintext
