from app.services.tiles.pricing import brief_price_cents, decision_memo_price_cents, er_price_cents


def test_pricing_overage():
    content = "a" * 2500
    assert brief_price_cents(content) == 20
    assert decision_memo_price_cents(content) == 30


def test_er_pricing():
    assert er_price_cents(1000, False) == 49
    assert er_price_cents(500, True) >= 19
