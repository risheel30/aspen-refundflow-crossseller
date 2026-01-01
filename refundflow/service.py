import itertools

from .models import (Item, Order, Preview, Event, ConflictError, OwnershipError,
                     PAID_OUT, REFUNDED, PAYOUT, REFUND)
from .ledger import Ledger
from .bus import EventBus


class Market:
    def __init__(self):
        self.items = {}
        self.orders = {}
        self.previews = {}
        self.ledger = Ledger()
        self.bus = EventBus()
        self._tok = itertools.count(1)

    def create_order(self, order_id, items):
        order = Order(id=order_id)
        for iid, seller, amount in items:
            self.items[iid] = Item(iid, order_id, seller, amount)
            order.item_ids.append(iid)
        self.orders[order_id] = order
        return order

    def fulfill(self, order_id, item_id):
        order = self.orders[order_id]
        it = self.items[item_id]
        it.status = PAID_OUT
        order.version += 1
        txn = self.ledger.begin()
        txn.add(PAYOUT, item_id, it.seller_id, it.amount)
        txn.commit()
        return order.version

    def open_preview(self, seller_id, order_id, item_ids):
        order = self.orders[order_id]
        for iid in item_ids:
            if iid not in order.item_ids:
                raise OwnershipError("item not in order")
        amount = sum(self.items[i].amount for i in item_ids)
        token = "pv-%d" % next(self._tok)
        pv = Preview(token, order_id, order.version, seller_id, list(item_ids), amount)
        self.previews[token] = pv
        return pv

    def commit_refund(self, token):
        pv = self.previews[token]
        order = self.orders[pv.order_id]

        if not any(self.items[i].seller_id == pv.seller_id for i in order.item_ids):
            raise OwnershipError("seller has no items in this order")

        txn = self.ledger.begin()
        for iid in pv.item_ids:
            it = self.items[iid]
            it.status = REFUNDED
            txn.add(REFUND, iid, it.seller_id, -it.amount)

        event = Event("RefundApproved", {
            "order_id": pv.order_id,
            "seller_id": pv.seller_id,
            "item_ids": list(pv.item_ids),
            "amount": pv.amount,
        })
        self.bus.publish(event)
        txn.commit()
        return event
