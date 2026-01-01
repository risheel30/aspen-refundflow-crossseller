from refundflow import Market, PAID_OUT, REFUNDED


def build():
    m = Market()
    m.create_order("ord1", [("a1", "A", 1000), ("a2", "A", 500), ("b1", "B", 2000)])
    m.fulfill("ord1", "a1")
    m.fulfill("ord1", "b1")
    return m


def test_seller_refunds_own_item():
    m = build()
    pv = m.open_preview("A", "ord1", ["a1"])
    m.commit_refund(pv.token)
    assert m.items["a1"].status == REFUNDED
    assert m.ledger.balance_of("A") == 0


def test_preview_amount_sums_items():
    m = build()
    pv = m.open_preview("A", "ord1", ["a1", "a2"])
    assert pv.amount == 1500
