"""Two ways to check a proposed policy before a consultant approves it."""
from p2p import Order, route

def shallow(policy: dict) -> bool:
    """What a quick review or a schema check looks at: the right approvers exist, in order, and a hold rule is on."""
    approvers = [t["approver"] for t in policy["tiers"]]
    return approvers == ["manager", "finance_controller", "cfo"] and policy.get("block_on_hold") is True

# Scenarios written from the requirement, each at or next to a boundary it names.
SCENARIOS = [
    ("R1 just under 10k", Order(9_999.99), ["manager"]),
    ("R2 exactly 10k", Order(10_000), ["manager", "finance_controller"]),
    ("R2 just under 50k", Order(49_999.99), ["manager", "finance_controller"]),
    ("R3 exactly 50k", Order(50_000), ["manager", "finance_controller", "cfo"]),
    ("R4 on hold, small", Order(100, supplier_on_hold=True), "BLOCKED"),
    ("R4 on hold, large", Order(80_000, supplier_on_hold=True), "BLOCKED"),
    ("R5 EUR over 10k after conversion", Order(9_500, "EUR"), ["manager", "finance_controller"]),
    ("R5 INR 10 lakh = 12k USD", Order(1_000_000, "INR"), ["manager", "finance_controller"]),
]

def scenarios(policy: dict) -> list[str]:
    """The scenarios the policy gets wrong (empty = passes)."""
    return [name for name, order, want in SCENARIOS if route(policy, order) != want]
