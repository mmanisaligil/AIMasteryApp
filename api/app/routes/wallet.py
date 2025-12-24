from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..deps import get_current_user
from ..models import LedgerEntryType, Pack, LedgerEntry
from ..schemas import WalletResponse, PackPurchaseRequest, PackPurchaseResponse, LedgerEntryResponse
from ..services.ledger import get_balance_cents, create_ledger_entry
from ..services.payments import PROVIDERS
from ..services.receipts import create_receipt

PACKS = {
    "pack_3": 300,
    "pack_10": 1000,
    "pack_25": 2500,
}

router = APIRouter(prefix="/wallet", tags=["wallet"])


@router.get("", response_model=WalletResponse)
def get_wallet(db: Session = Depends(get_db), user=Depends(get_current_user)):
    balance = get_balance_cents(db, user.wallet.id)
    return WalletResponse(balance_cents=balance)


@router.get("/ledger", response_model=list[LedgerEntryResponse])
def get_ledger(db: Session = Depends(get_db), user=Depends(get_current_user)):
    entries = (
        db.query(LedgerEntry)
        .filter(LedgerEntry.wallet_id == user.wallet.id)
        .order_by(LedgerEntry.created_at.desc())
        .all()
    )
    return [
        LedgerEntryResponse(
            amount_cents=entry.amount_cents,
            entry_type=entry.entry_type.value,
            trace_id=entry.trace_id,
            description=entry.description,
            created_at=entry.created_at.isoformat(),
        )
        for entry in entries
    ]


@router.post("/purchase-pack", response_model=PackPurchaseResponse)
def purchase_pack(
    payload: PackPurchaseRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    if payload.pack_sku not in PACKS:
        raise HTTPException(status_code=400, detail="Unknown pack")
    amount_cents = PACKS[payload.pack_sku]
    provider = PROVIDERS["fake"]
    payment = provider.purchase_pack(payload.pack_sku, amount_cents)

    pack = Pack(
        pack_sku=payload.pack_sku,
        amount_cents=amount_cents,
        provider=provider.name,
        provider_payment_id=payment.provider_payment_id,
        status=payment.status,
    )
    db.add(pack)
    db.flush()

    trace_id = f"pack-{pack.id}"
    create_ledger_entry(
        db,
        wallet_id=user.wallet.id,
        amount_cents=amount_cents,
        entry_type=LedgerEntryType.CREDIT,
        trace_id=trace_id,
        description=f"Pack purchase {payload.pack_sku}",
    )

    receipt_payload = {
        "trace_id": trace_id,
        "kind": "pack_purchase",
        "pack_sku": payload.pack_sku,
        "amount_cents": amount_cents,
        "provider": provider.name,
        "provider_payment_id": payment.provider_payment_id,
    }
    create_receipt(db, trace_id=trace_id, kind="pack_purchase", payload=receipt_payload)
    db.commit()

    balance = get_balance_cents(db, user.wallet.id)
    return PackPurchaseResponse(
        pack_sku=payload.pack_sku,
        amount_cents=amount_cents,
        provider_payment_id=payment.provider_payment_id,
        balance_cents=balance,
    )
