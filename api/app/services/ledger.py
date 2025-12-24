from sqlalchemy.orm import Session
from sqlalchemy import func
from ..models import LedgerEntry, LedgerEntryType


def get_balance_cents(db: Session, wallet_id: int) -> int:
    credits = db.query(func.coalesce(func.sum(LedgerEntry.amount_cents), 0)).filter(
        LedgerEntry.wallet_id == wallet_id,
        LedgerEntry.entry_type == LedgerEntryType.CREDIT,
    ).scalar()
    debits = db.query(func.coalesce(func.sum(LedgerEntry.amount_cents), 0)).filter(
        LedgerEntry.wallet_id == wallet_id,
        LedgerEntry.entry_type == LedgerEntryType.DEBIT,
    ).scalar()
    return int(credits) - int(debits)


def create_ledger_entry(
    db: Session,
    wallet_id: int,
    amount_cents: int,
    entry_type: LedgerEntryType,
    trace_id: str | None,
    description: str | None,
) -> LedgerEntry:
    entry = LedgerEntry(
        wallet_id=wallet_id,
        amount_cents=amount_cents,
        entry_type=entry_type,
        trace_id=trace_id,
        description=description,
    )
    db.add(entry)
    db.flush()
    return entry
