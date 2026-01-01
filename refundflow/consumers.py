from .models import REFUND, PAYOUT


class PayoutService:
    def __init__(self, market):
        self.market = market
        self.settled = {}
        market.bus.subscribe("RefundApproved", self.on_refund_approved)

    def on_refund_approved(self, event):
        seller = event.payload["seller_id"]
        self.settled[seller] = self.market.ledger.balance_of(seller)


class AccountingSync:
    def __init__(self, ledger):
        self.ledger = ledger
        self.reversals = []

    def _find(self, item_id, kind):
        for e in self.ledger.entries:
            if e.item_id == item_id and e.kind == kind:
                return e
        raise KeyError("%s row not found for %s" % (kind, item_id))

    def apply(self, event):
        if event.name == "CommissionReversed":
            item_id = event.payload["item_id"]
            refund = self._find(item_id, REFUND)
            self.reversals.append((item_id, refund.seq))

    def replay(self, events):
        for ev in events:
            self.apply(ev)
