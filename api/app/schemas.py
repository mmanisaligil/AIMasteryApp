from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class AuthRegister(BaseModel):
    email: EmailStr
    password: str


class AuthLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class WalletResponse(BaseModel):
    balance_cents: int


class LedgerEntryResponse(BaseModel):
    amount_cents: int
    entry_type: str
    trace_id: Optional[str]
    description: Optional[str]
    created_at: str


class PackPurchaseRequest(BaseModel):
    pack_sku: str


class PackPurchaseResponse(BaseModel):
    pack_sku: str
    amount_cents: int
    provider_payment_id: str
    balance_cents: int


class TileInputBase(BaseModel):
    content: str


class TileRunResponse(BaseModel):
    trace_id: str
    price_cents: int
    output: dict
    receipt: dict


class ERRunRequest(BaseModel):
    csv_text: str
    use_case: str = "crm_dedup"
    review_mode: bool = False


class ReceiptResponse(BaseModel):
    trace_id: str
    kind: str
    json_blob: dict
    signature: str
    created_at: str
    dispute_status: Optional[str] = None


class DisputeRequest(BaseModel):
    trace_id: str
    message: str


class DisputeResponse(BaseModel):
    trace_id: str
    message: str
    status: str


class HealthResponse(BaseModel):
    status: str


class RecentRunResponse(BaseModel):
    trace_id: str
    tile_key: str
    price_cents: int
    created_at: str
