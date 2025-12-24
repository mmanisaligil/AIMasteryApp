import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from ...models import LedgerEntryType, TileRun, TileStatus
from ...services.ledger import create_ledger_entry, get_balance_cents
from ...services.receipts import create_receipt
from ...utils.hashing import sha256_hash
from ...utils.redaction import redact_input


def run_tile(
    db: Session,
    wallet_id: int,
    tile_key: str,
    input_payload: dict,
    price_cents: int,
    output_payload: dict,
    tool_version: str,
    use_case: str | None = None,
) -> dict:
    balance = get_balance_cents(db, wallet_id)
    if balance < price_cents:
        raise ValueError("INSUFFICIENT_FUNDS")

    trace_id = str(uuid.uuid4())

    create_ledger_entry(
        db,
        wallet_id=wallet_id,
        amount_cents=price_cents,
        entry_type=LedgerEntryType.DEBIT,
        trace_id=trace_id,
        description=f"Tile run {tile_key}",
    )

    redacted_input = redact_input(input_payload)
    input_hash = sha256_hash(redacted_input)
    output_hash = sha256_hash(output_payload)

    tile_run = TileRun(
        tile_key=tile_key,
        input_hash=input_hash,
        output_hash=output_hash,
        redacted_input_json=redacted_input,
        output_json=output_payload,
        tool_version=tool_version,
        price_cents=price_cents,
        trace_id=trace_id,
        status=TileStatus.SUCCESS,
        use_case=use_case,
    )
    db.add(tile_run)
    db.flush()

    receipt_payload = {
        "trace_id": trace_id,
        "kind": "tile_run",
        "tile_key": tile_key,
        "input_hash": input_hash,
        "output_hash": output_hash,
        "tool_version": tool_version,
        "price_cents": price_cents,
        "ledger_trace_id": trace_id,
        "created_at": datetime.utcnow().isoformat(),
        "use_case": use_case,
    }

    receipt = create_receipt(db, trace_id=trace_id, kind="tile_run", payload=receipt_payload)

    return {
        "run_id": tile_run.id,
        "trace_id": trace_id,
        "price_cents": price_cents,
        "output": output_payload,
        "receipt": {
            "payload": receipt_payload,
            "signature": receipt.signature,
        },
    }
