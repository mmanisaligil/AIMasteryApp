# Receipts

Every tile run and pack purchase produces a receipt. Receipts are immutable records containing a hash of the input/output and a cryptographic signature.

## Receipt JSON (canonical)
```json
{
  "trace_id": "uuid",
  "kind": "tile_run",
  "tile_key": "email",
  "input_hash": "sha256",
  "output_hash": "sha256",
  "tool_version": "email-v1",
  "price_cents": 29,
  "ledger_trace_id": "uuid",
  "created_at": "2024-01-01T00:00:00Z",
  "use_case": "crm_dedup"
}
```

## Signature Verification
The receipt payload is signed with HMAC-SHA256 using `RECEIPT_HMAC_SECRET`.

Python verification example:
```python
from app.utils.hashing import verify_signature

is_valid = verify_signature(payload, signature)
```
