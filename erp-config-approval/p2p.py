"""A purchase-order approval policy as data, and the routing an ERP would apply to it.

Requirement (what a consultant would write down):
  R1. Orders under 10,000 USD need one approval, from the buyer's manager.
  R2. Orders of 10,000 USD or more also need the finance controller.
  R3. Orders of 50,000 USD or more also need the CFO.
  R4. Orders to a supplier on hold are blocked, whatever the amount.
  R5. Amounts in other currencies are converted to USD before the limits apply.
"""
from dataclasses import dataclass

RATES_TO_USD = {"USD": 1.0, "EUR": 1.08, "INR": 0.012}

CORRECT = {
    "currency": "USD",
    "convert": True,
    "block_on_hold": True,
    "tiers": [  # (minimum amount, inclusive?, approver added)
        {"min": 0, "inclusive": True, "approver": "manager"},
        {"min": 10_000, "inclusive": True, "approver": "finance_controller"},
        {"min": 50_000, "inclusive": True, "approver": "cfo"},
    ],
}


@dataclass
class Order:
    amount: float
    currency: str = "USD"
    supplier_on_hold: bool = False


def route(policy: dict, order: Order) -> list[str] | str:
    """The approvers an ERP would ask, in order, or "BLOCKED"."""
    amount = order.amount * (RATES_TO_USD[order.currency] if policy.get("convert") else 1.0)
    if policy.get("block_on_hold") and order.supplier_on_hold and amount >= policy.get("hold_min", 0):
        return "BLOCKED"
    approvers = []
    for tier in policy["tiers"]:
        hit = amount >= tier["min"] if tier["inclusive"] else amount > tier["min"]
        if hit:
            approvers.append(tier["approver"])
    return approvers
