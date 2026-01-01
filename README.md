# refundflow

A small marketplace order refund and payout service.

An order holds line items from one or more sellers. A seller opens a refund preview
for some of the line items, then commits it. Fulfilled items pay out to the seller
through a ledger. Refund commits write to the ledger inside a transaction and publish
a `RefundApproved` event that a payout service and an accounting sync consume.

## Layout

- `refundflow/models.py` order, item, preview, ledger entry, event types
- `refundflow/ledger.py` the ledger and its transactions
- `refundflow/bus.py` an in process event bus
- `refundflow/service.py` the `Market` API: create order, fulfill, open preview, commit refund
- `refundflow/consumers.py` the payout service and accounting sync
- `tests/` the test suite

## Run tests

```
pip install -e .
pytest
```
