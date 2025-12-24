import uuid
from dataclasses import dataclass


@dataclass
class PaymentResult:
    provider_payment_id: str
    status: str


class PaymentProvider:
    name: str

    def purchase_pack(self, pack_sku: str, amount_cents: int) -> PaymentResult:
        raise NotImplementedError


class FakeProvider(PaymentProvider):
    name = "fake"

    def purchase_pack(self, pack_sku: str, amount_cents: int) -> PaymentResult:
        return PaymentResult(provider_payment_id=str(uuid.uuid4()), status="SUCCESS")


class PartnerProviderStub(PaymentProvider):
    name = "partner_stub"

    def purchase_pack(self, pack_sku: str, amount_cents: int) -> PaymentResult:
        return PaymentResult(provider_payment_id=f"stub-{uuid.uuid4()}", status="SUCCESS")


PROVIDERS = {
    "fake": FakeProvider(),
    "partner_stub": PartnerProviderStub(),
}
