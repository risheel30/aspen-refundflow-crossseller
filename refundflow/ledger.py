from .models import LedgerEntry


class Transaction:
    def __init__(self, ledger):
        self._ledger = ledger
        self._pending = []
        self.committed = False

    def add(self, kind, item_id, seller_id, amount):
        self._pending.append((kind, item_id, seller_id, amount))

    def commit(self):
        for kind, item_id, seller_id, amount in self._pending:
            self._ledger._append(kind, item_id, seller_id, amount)
        self.committed = True


class Ledger:
    def __init__(self):
        self.entries = []
        self.balances = {}
        self._seq = 0

    def _append(self, kind, item_id, seller_id, amount):
        self._seq += 1
        self.entries.append(LedgerEntry(self._seq, kind, item_id, seller_id, amount))
        self.balances[seller_id] = self.balances.get(seller_id, 0) + amount

    def begin(self):
        return Transaction(self)

    def balance_of(self, seller_id):
        return self.balances.get(seller_id, 0)

    def entries_for(self, item_id):
        return [e for e in self.entries if e.item_id == item_id]
