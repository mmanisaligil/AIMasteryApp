from app.utils.hashing import sign_receipt, verify_signature


def test_receipt_signature():
    payload = {"trace_id": "123", "amount_cents": 100}
    signature = sign_receipt(payload)
    assert verify_signature(payload, signature)
