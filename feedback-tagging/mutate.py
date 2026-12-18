"""Plant realistic tagging mistakes and see which bar notices; then grade the eval set itself."""
import copy
from data import GOLD
from evals import accuracy, shallow, decision_eval, SLICES

CORRECT = {it["id"]: set(it["themes"]) for it in GOLD}

def mutants():
    def m(name, change):
        t = copy.deepcopy(CORRECT); change(t); return name, t
    yield m("'no longer crashes' tagged as an export crash", lambda t: t.update({4: {"Bug > Export crash"}}))
    yield m("second theme dropped on multi-theme feedback", lambda t: t.update({9: {"Billing > Invoice error"}, 13: {"Churn risk > Evaluating competitors"}}))
    yield m("churn signal tagged as plain bug", lambda t: t.update({13: {"Bug > Export crash"}}))
    yield m("German feedback left untagged", lambda t: t.update({10: set()}))
    yield m("follow-up in the same thread tagged as a new theme", lambda t: t.update({2: {"Bug > Export crash", "Request > Sheets export"}}))
    yield m("'SSO works fine now' tagged as an SSO bug", lambda t: t.update({17: {"Bug > SSO login"}}))

if __name__ == "__main__":
    assert shallow(CORRECT) and not decision_eval(CORRECT)
    print(f"{'planted tagging mistake':52} accuracy  90% bar   decision eval")
    s_c = d_c = n = 0
    for name, tags in mutants():
        acc, s_ok, probs = accuracy(tags), shallow(tags), decision_eval(tags)
        n += 1; s_c += not s_ok; d_c += bool(probs)
        print(f"{name:52} {acc:6.1%}   {('passes' if s_ok else 'FAILS'):8}  {('CAUGHT: ' + probs[-1]) if probs else 'missed'}")
    print(f"\ncaught: 90% accuracy bar {s_c}/{n}, decision eval {d_c}/{n}")
    print("\nGrading the eval set: drop the 'negation' slice and the decision checks, keep only slice scores:")
    weak = [s for s in SLICES if s != "negation"]
    for name, tags in mutants():
        probs = [p for p in decision_eval(tags, weak) if p.startswith("slice")]
        if not probs:
            print(f"  gets through: {name}")
