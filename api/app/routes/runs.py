from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..deps import get_current_user
from ..models import TileRun
from ..schemas import RecentRunResponse

router = APIRouter(prefix="/runs", tags=["runs"])


@router.get("/recent", response_model=list[RecentRunResponse])
def recent_runs(db: Session = Depends(get_db), user=Depends(get_current_user)):
    runs = db.query(TileRun).order_by(TileRun.created_at.desc()).limit(5).all()
    return [
        RecentRunResponse(
            trace_id=run.trace_id,
            tile_key=run.tile_key,
            price_cents=run.price_cents,
            created_at=run.created_at.isoformat(),
        )
        for run in runs
    ]
