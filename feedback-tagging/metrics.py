"""What customers act on, computed from tags: theme counts (one per thread), revenue at risk, and alerts."""
from data import ARR

BUG_ALERT_THREADS = 3   # alert when a bug theme reaches 3 distinct threads
def theme_threads(tags, items):
    out = {}
    for it in items:
        for t in tags[it["id"]]:
            out.setdefault(t, set()).add(it["thread"])
    return out

def revenue_at_risk(tags, items, theme):
    return sum(ARR[a] for a in {it["account"] for it in items if theme in tags[it["id"]]})

def alerts(tags, items):
    return sorted(t for t, threads in theme_threads(tags, items).items() if t.startswith("Bug") and len(threads) >= BUG_ALERT_THREADS)

def decisions(tags, items):
    return {"alerts": alerts(tags, items),
            "export crash ARR": revenue_at_risk(tags, items, "Bug > Export crash"),
            "churn-risk accounts": sorted({it["account"] for it in items if any(t.startswith("Churn risk") for t in tags[it["id"]])})}
