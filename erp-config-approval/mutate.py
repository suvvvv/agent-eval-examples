"""Plant realistic configuration mistakes in the correct policy and see which check notices each one."""
import copy
from p2p import CORRECT
from checks import shallow, scenarios

def mutants():
    def m(name, change):
        p = copy.deepcopy(CORRECT); change(p); return name, p
    yield m("10k limit written as 'more than' instead of 'at least'", lambda p: p["tiers"][1].update(inclusive=False))
    yield m("50k limit written as 'more than'", lambda p: p["tiers"][2].update(inclusive=False))
    yield m("controller limit typed as 100,000", lambda p: p["tiers"][1].update(min=100_000))
    yield m("CFO limit typed as 5,000", lambda p: p["tiers"][2].update(min=5_000))
    yield m("currency conversion left off", lambda p: p.update(convert=False))
    yield m("hold rule on, but only checked above 10k", lambda p: p.update(block_on_hold=True) or p.setdefault("hold_min", 10_000))
    yield m("controller and CFO limits swapped", lambda p: (p["tiers"][1].update(min=50_000), p["tiers"][2].update(min=10_000)))

def weak_suite_report():
    """Grade the grader: drop the exact-boundary scenarios, as a hurried test writer might, and list the mistakes
    that now get through. Each survivor names the scenario the suite is missing."""
    import checks
    full = checks.SCENARIOS
    checks.SCENARIOS = [s for s in full if "exactly" not in s[0]]
    print("\nWith the exact-boundary scenarios removed:")
    for name, policy in mutants():
        if not checks.scenarios(policy):
            print(f"  gets through: {name}")
    checks.SCENARIOS = full

if __name__ == "__main__":
    assert shallow(CORRECT) and not scenarios(CORRECT), "the correct policy must pass both checks"
    print(f"{'planted mistake':58} shallow check   scenario check")
    caught_shallow = caught_scen = total = 0
    for name, policy in mutants():
        s_ok, wrong = shallow(policy), scenarios(policy)
        total += 1; caught_shallow += not s_ok; caught_scen += bool(wrong)
        print(f"{name:58} {'missed' if s_ok else 'CAUGHT':14}  {'CAUGHT: ' + wrong[0] if wrong else 'missed'}")
    print(f"\ncaught: shallow {caught_shallow}/{total}, scenarios {caught_scen}/{total}")
    weak_suite_report()
