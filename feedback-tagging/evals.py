"""Two ways to accept a tagger's output before it reaches customers."""
from data import GOLD
from metrics import decisions

def accuracy(tags):
    return sum(tags[it["id"]] == it["themes"] for it in GOLD) / len(GOLD)

def shallow(tags):
    """A common bar: exact-match accuracy of at least 90% on the gold set."""
    return accuracy(tags) >= 0.90

SLICES = ["negation", "multi-theme", "same thread", "non-English"]
def decision_eval(tags, slices=SLICES):
    """Measurable and enforced: every slice the taxonomy is known to get wrong scores 100%, and the numbers customers
    act on (alerts, revenue at risk, churn-risk accounts) match the ones the gold tags give."""
    problems = []
    for s in slices:
        bad = [it["id"] for it in GOLD if it["slice"] == s and tags[it["id"]] != it["themes"]]
        if bad:
            problems.append(f"slice '{s}' wrong on item(s) {bad}")
    gold = {it["id"]: it["themes"] for it in GOLD}
    want, got = decisions(gold, GOLD), decisions(tags, GOLD)
    for k in want:
        if want[k] != got[k]:
            problems.append(f"{k}: {got[k]} instead of {want[k]}")
    return problems
