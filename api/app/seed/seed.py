import json
import os
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models import User, Wallet, Pack, LedgerEntryType, EntitySeed
from ..security import hash_password
from ..services.ledger import create_ledger_entry
from ..services.receipts import create_receipt

DEFAULT_EMAIL = os.getenv("DEV_USER_EMAIL", "dev@aimastery.app")
DEFAULT_PASSWORD = os.getenv("DEV_USER_PASSWORD", "devpassword")


def seed_user(db: Session) -> User:
    user = db.query(User).filter(User.email == DEFAULT_EMAIL).first()
    if user:
        return user
    user = User(email=DEFAULT_EMAIL, hashed_password=hash_password(DEFAULT_PASSWORD))
    db.add(user)
    db.flush()
    wallet = Wallet(user_id=user.id)
    db.add(wallet)
    db.flush()

    pack = Pack(
        pack_sku="pack_10",
        amount_cents=1000,
        provider="seed",
        provider_payment_id="seed-pack",
        status="SUCCESS",
    )
    db.add(pack)
    db.flush()

    trace_id = f"seed-pack-{pack.id}"
    create_ledger_entry(
        db,
        wallet_id=wallet.id,
        amount_cents=1000,
        entry_type=LedgerEntryType.CREDIT,
        trace_id=trace_id,
        description="Seed pack",
    )

    receipt_payload = {
        "trace_id": trace_id,
        "kind": "pack_purchase",
        "pack_sku": "pack_10",
        "amount_cents": 1000,
        "provider": "seed",
        "provider_payment_id": "seed-pack",
    }
    create_receipt(db, trace_id=trace_id, kind="pack_purchase", payload=receipt_payload)

    return user


def seed_entities(db: Session):
    if db.query(EntitySeed).first():
        return
    seed_path = os.path.join(os.path.dirname(__file__), "entities_seed.json")
    with open(seed_path, "r", encoding="utf-8") as handle:
        entries = json.load(handle)
    for entry in entries:
        db.add(EntitySeed(**entry))


def run_seed():
    db = SessionLocal()
    try:
        seed_user(db)
        seed_entities(db)
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
