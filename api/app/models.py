import enum
from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Enum,
    JSON,
    Boolean,
    Text,
)
from sqlalchemy.orm import relationship
from .db import Base


class LedgerEntryType(str, enum.Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"


class PackStatus(str, enum.Enum):
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class TileStatus(str, enum.Enum):
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class DisputeStatus(str, enum.Enum):
    OPEN = "OPEN"
    RESOLVED = "RESOLVED"
    REJECTED = "REJECTED"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    wallet = relationship("Wallet", back_populates="user", uselist=False)


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="wallet")
    ledger_entries = relationship("LedgerEntry", back_populates="wallet")


class LedgerEntry(Base):
    __tablename__ = "ledger_entries"

    id = Column(Integer, primary_key=True)
    wallet_id = Column(Integer, ForeignKey("wallets.id"), nullable=False)
    amount_cents = Column(Integer, nullable=False)
    entry_type = Column(Enum(LedgerEntryType), nullable=False)
    trace_id = Column(String, nullable=True, index=True)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    wallet = relationship("Wallet", back_populates="ledger_entries")


class Pack(Base):
    __tablename__ = "packs"

    id = Column(Integer, primary_key=True)
    pack_sku = Column(String, nullable=False)
    amount_cents = Column(Integer, nullable=False)
    provider = Column(String, nullable=False)
    provider_payment_id = Column(String, nullable=False)
    status = Column(Enum(PackStatus), default=PackStatus.SUCCESS)
    created_at = Column(DateTime, default=datetime.utcnow)


class TileRun(Base):
    __tablename__ = "tile_runs"

    id = Column(Integer, primary_key=True)
    tile_key = Column(String, nullable=False)
    input_hash = Column(String, nullable=False)
    output_hash = Column(String, nullable=False)
    redacted_input_json = Column(JSON, nullable=False)
    output_json = Column(JSON, nullable=False)
    tool_version = Column(String, nullable=False)
    price_cents = Column(Integer, nullable=False)
    trace_id = Column(String, nullable=False, index=True)
    status = Column(Enum(TileStatus), nullable=False)
    use_case = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class Receipt(Base):
    __tablename__ = "receipts"

    id = Column(Integer, primary_key=True)
    trace_id = Column(String, nullable=False, index=True)
    kind = Column(String, nullable=False)
    json_blob = Column(JSON, nullable=False)
    signature = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Dispute(Base):
    __tablename__ = "disputes"

    id = Column(Integer, primary_key=True)
    trace_id = Column(String, nullable=False, index=True)
    message = Column(Text, nullable=False)
    status = Column(Enum(DisputeStatus), default=DisputeStatus.OPEN)
    created_at = Column(DateTime, default=datetime.utcnow)


class ERAuditEvent(Base):
    __tablename__ = "er_audit_events"

    id = Column(Integer, primary_key=True)
    run_id = Column(Integer, nullable=False)
    step = Column(String, nullable=False)
    payload_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class EntitySeed(Base):
    __tablename__ = "entities_seed"

    id = Column(Integer, primary_key=True)
    entity_id = Column(String, nullable=False)
    name = Column(String, nullable=False)
    entity_type = Column(String, nullable=False)
    city = Column(String, nullable=True)
    country = Column(String, nullable=True)
    email_domain = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
