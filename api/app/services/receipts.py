from datetime import datetime
from sqlalchemy.orm import Session
from ..models import Receipt
from ..utils.hashing import sign_receipt


def create_receipt(db: Session, trace_id: str, kind: str, payload: dict) -> Receipt:
    signature = sign_receipt(payload)
    receipt = Receipt(
        trace_id=trace_id,
        kind=kind,
        json_blob=payload,
        signature=signature,
        created_at=datetime.utcnow(),
    )
    db.add(receipt)
    db.flush()
    return receipt
