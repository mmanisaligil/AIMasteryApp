from math import ceil


def email_price_cents(content: str) -> int:
    return 29


def brief_price_cents(content: str) -> int:
    base = 19
    overage = max(len(content) - 2000, 0)
    extra = ceil(overage / 500)
    return base + extra


def meeting_followup_price_cents(content: str) -> int:
    return 25


def decision_memo_price_cents(content: str) -> int:
    base = 29
    overage = max(len(content) - 2000, 0)
    extra = ceil(overage / 500)
    return base + extra


def er_price_cents(row_count: int, review_mode: bool) -> int:
    base = max(1, row_count) / 1000 * 49
    base_cents = int(round(base))
    if review_mode:
        base_cents += 19
    return base_cents
