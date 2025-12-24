from app.models import User, Wallet, LedgerEntryType
from app.security import hash_password
from app.services.ledger import create_ledger_entry, get_balance_cents
from app.services.tiles.runner import run_tile


def test_insufficient_funds_blocks_debit(db_session):
    user = User(email="test@example.com", hashed_password=hash_password("pw"))
    db_session.add(user)
    db_session.flush()
    wallet = Wallet(user_id=user.id)
    db_session.add(wallet)
    db_session.flush()

    try:
        run_tile(
            db_session,
            wallet_id=wallet.id,
            tile_key="email",
            input_payload={"content": "Merhaba"},
            price_cents=50,
            output_payload={"ok": True},
            tool_version="test",
        )
    except ValueError as exc:
        assert str(exc) == "INSUFFICIENT_FUNDS"
    else:
        raise AssertionError("Expected insufficient funds")

    balance = get_balance_cents(db_session, wallet.id)
    assert balance == 0

    create_ledger_entry(
        db_session,
        wallet_id=wallet.id,
        amount_cents=100,
        entry_type=LedgerEntryType.CREDIT,
        trace_id="seed",
        description="seed",
    )
    db_session.commit()

    balance = get_balance_cents(db_session, wallet.id)
    assert balance == 100
