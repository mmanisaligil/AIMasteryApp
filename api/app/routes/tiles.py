from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..deps import get_current_user
from ..schemas import TileInputBase, TileRunResponse, ERRunRequest
from ..services.tiles.pricing import (
    email_price_cents,
    brief_price_cents,
    meeting_followup_price_cents,
    decision_memo_price_cents,
    er_price_cents,
)
from ..services.tiles.content import (
    run_email,
    run_brief,
    run_meeting_followup,
    run_decision_memo,
)
from ..services.tiles.runner import run_tile
from ..services.er.pipeline import run_pipeline, Entity
from ..models import ERAuditEvent, EntitySeed

router = APIRouter(prefix="/tiles", tags=["tiles"])


@router.post("/email/run", response_model=TileRunResponse)
def run_email_tile(payload: TileInputBase, db: Session = Depends(get_db), user=Depends(get_current_user)):
    price = email_price_cents(payload.content)
    output = run_email(payload.content)
    try:
        result = run_tile(
            db,
            wallet_id=user.wallet.id,
            tile_key="email",
            input_payload=payload.dict(),
            price_cents=price,
            output_payload=output,
            tool_version="email-v1",
        )
        db.commit()
        return result
    except ValueError:
        db.rollback()
        raise HTTPException(status_code=402, detail={"error": "INSUFFICIENT_FUNDS"})


@router.post("/brief/run", response_model=TileRunResponse)
def run_brief_tile(payload: TileInputBase, db: Session = Depends(get_db), user=Depends(get_current_user)):
    price = brief_price_cents(payload.content)
    output = run_brief(payload.content)
    try:
        result = run_tile(
            db,
            wallet_id=user.wallet.id,
            tile_key="brief",
            input_payload=payload.dict(),
            price_cents=price,
            output_payload=output,
            tool_version="brief-v1",
        )
        db.commit()
        return result
    except ValueError:
        db.rollback()
        raise HTTPException(status_code=402, detail={"error": "INSUFFICIENT_FUNDS"})


@router.post("/meeting_followup/run", response_model=TileRunResponse)
def run_meeting_followup_tile(payload: TileInputBase, db: Session = Depends(get_db), user=Depends(get_current_user)):
    price = meeting_followup_price_cents(payload.content)
    output = run_meeting_followup(payload.content)
    try:
        result = run_tile(
            db,
            wallet_id=user.wallet.id,
            tile_key="meeting_followup",
            input_payload=payload.dict(),
            price_cents=price,
            output_payload=output,
            tool_version="meeting-v1",
        )
        db.commit()
        return result
    except ValueError:
        db.rollback()
        raise HTTPException(status_code=402, detail={"error": "INSUFFICIENT_FUNDS"})


@router.post("/decision_memo/run", response_model=TileRunResponse)
def run_decision_memo_tile(payload: TileInputBase, db: Session = Depends(get_db), user=Depends(get_current_user)):
    price = decision_memo_price_cents(payload.content)
    output = run_decision_memo(payload.content)
    try:
        result = run_tile(
            db,
            wallet_id=user.wallet.id,
            tile_key="decision_memo",
            input_payload=payload.dict(),
            price_cents=price,
            output_payload=output,
            tool_version="decision-v1",
        )
        db.commit()
        return result
    except ValueError:
        db.rollback()
        raise HTTPException(status_code=402, detail={"error": "INSUFFICIENT_FUNDS"})


@router.post("/er/run", response_model=TileRunResponse)
def run_er_tile(payload: ERRunRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    rows = [row for row in payload.csv_text.splitlines() if row.strip()]
    row_count = max(len(rows) - 1, 0)
    price = er_price_cents(row_count, payload.review_mode)

    entities = [
        Entity(
            entity_id=seed.entity_id,
            name=seed.name,
            entity_type=seed.entity_type,
            city=seed.city,
            country=seed.country,
            email_domain=seed.email_domain,
        )
        for seed in db.query(EntitySeed).all()
    ]

    results, audit = run_pipeline(payload.csv_text, entities, payload.use_case)

    output = {
        "use_case": payload.use_case,
        "results": results,
        "review_mode": payload.review_mode,
    }

    try:
        result = run_tile(
            db,
            wallet_id=user.wallet.id,
            tile_key="entity_resolver",
            input_payload=payload.dict(),
            price_cents=price,
            output_payload=output,
            tool_version="er-v1",
            use_case=payload.use_case,
        )
        run_id = result["run_id"]
        for event in audit:
            db.add(ERAuditEvent(run_id=run_id, step=event["step"], payload_json=event["payload"]))
        db.commit()
        return result
    except ValueError:
        db.rollback()
        raise HTTPException(status_code=402, detail={"error": "INSUFFICIENT_FUNDS"})
