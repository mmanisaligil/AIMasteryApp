from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..deps import get_current_user
from ..models import Receipt, Dispute
from ..schemas import ReceiptResponse

router = APIRouter(prefix="/receipts", tags=["receipts"])


@router.get("", response_model=list[ReceiptResponse])
def list_receipts(db: Session = Depends(get_db), user=Depends(get_current_user)):
    receipts = db.query(Receipt).order_by(Receipt.created_at.desc()).all()
    disputes = {dispute.trace_id: dispute.status.value for dispute in db.query(Dispute).all()}
    return [
        ReceiptResponse(
            trace_id=receipt.trace_id,
            kind=receipt.kind,
            json_blob=receipt.json_blob,
            signature=receipt.signature,
            created_at=receipt.created_at.isoformat(),
            dispute_status=disputes.get(receipt.trace_id),
        )
        for receipt in receipts
    ]


@router.get("/{trace_id}", response_model=ReceiptResponse)
def get_receipt(trace_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    receipt = db.query(Receipt).filter(Receipt.trace_id == trace_id).first()
    if not receipt:
        raise HTTPException(status_code=404, detail="Receipt not found")
    return ReceiptResponse(
        trace_id=receipt.trace_id,
        kind=receipt.kind,
        json_blob=receipt.json_blob,
        signature=receipt.signature,
        created_at=receipt.created_at.isoformat(),
        dispute_status=(
            db.query(Dispute).filter(Dispute.trace_id == receipt.trace_id).first().status.value
            if db.query(Dispute).filter(Dispute.trace_id == receipt.trace_id).first()
            else None
        ),
    )
