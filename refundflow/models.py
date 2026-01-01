from dataclasses import dataclass, field

PENDING = "pending"
FULFILLED = "fulfilled"
PAID_OUT = "paid_out"
REFUNDED = "refunded"

CHARGE = "charge"
PAYOUT = "payout"
REFUND = "refund"
COMMISSION_REVERSAL = "commission_reversal"


@dataclass
class Item:
    id: str
    order_id: str
    seller_id: str
    amount: int
    status: str = PENDING


@dataclass
class Order:
    id: str
    version: int = 1
    item_ids: list = field(default_factory=list)


@dataclass
class Preview:
    token: str
    order_id: str
    order_version: int
    seller_id: str
    item_ids: list
    amount: int


@dataclass
class LedgerEntry:
    seq: int
    kind: str
    item_id: str
    seller_id: str
    amount: int


@dataclass
class Event:
    name: str
    payload: dict


class ConflictError(Exception):
    pass


class OwnershipError(Exception):
    pass
