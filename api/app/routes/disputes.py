from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..deps import get_current_user
from ..models import Dispute
from ..schemas import DisputeRequest, DisputeResponse

router = APIRouter(prefix="/disputes", tags=["disputes"])


@router.post("", response_model=DisputeResponse)
def create_dispute(payload: DisputeRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    dispute = Dispute(trace_id=payload.trace_id, message=payload.message)
    db.add(dispute)
    db.commit()
    return DisputeResponse(trace_id=dispute.trace_id, message=dispute.message, status=dispute.status.value)
