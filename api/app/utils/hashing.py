import hashlib
import hmac
import json
import os
from typing import Any

RECEIPT_HMAC_SECRET = os.getenv("RECEIPT_HMAC_SECRET", "dev-receipt-secret")


def canonical_json(data: Any) -> str:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_hash(data: Any) -> str:
    payload = canonical_json(data)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def sign_receipt(payload: dict) -> str:
    message = canonical_json(payload).encode("utf-8")
    secret = RECEIPT_HMAC_SECRET.encode("utf-8")
    return hmac.new(secret, message, hashlib.sha256).hexdigest()


def verify_signature(payload: dict, signature: str) -> bool:
    return hmac.compare_digest(sign_receipt(payload), signature)
