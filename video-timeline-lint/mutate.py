"""Plant realistic wrong edits and see which check notices; then grade the linter itself."""
import copy
from timeline import correct_edit, FPS
from lint import shallow, lint

def v(edit, i):  # the i-th video clip
    return [c for c in edit["clips"] if c["track"] == "V1"][i]

def a(edit, i):
    return [c for c in edit["clips"] if c["track"] == "A1"][i]

def mutants():
    def m(name, change):
        e = copy.deepcopy(correct_edit()); change(e); return name, e
    yield m("audio of clip 2 slipped 3 frames (100 ms)", lambda e: a(e, 1).update({"in": a(e, 1)["in"] + 3, "out": a(e, 1)["out"] + 3}))
    yield m("2-frame black gap before clip 3", lambda e: [c.update(at=c["at"] + 2) for c in e["clips"] if c["at"] == v(e, 2)["at"]])
    def ripple_cut(e):  # end clip 1 inside a word, ripple the rest left, keep the length by extending the last clip
        [c.update(out=400) for c in e["clips"][:2]]
        [c.update(at=c["at"] - 14) for c in e["clips"][2:]]
        [c.update(out=c["out"] + 14) for c in e["clips"][4:6]]
    yield m("clip 1 ends 6 frames into 'slowly.' (ripple edit)", ripple_cut)
    yield m("clip 3 reads past the end of the source", lambda e: [c.update({"in": 8400, "out": 9094}) for c in e["clips"][4:6]])
    yield m("clip 3 overlaps clip 2 by 4 frames", lambda e: [c.update(at=c["at"] - 4) for c in e["clips"][4:6]])
    yield m("one caption 15 frames (0.5 s) late", lambda e: e["captions"][3].update(at=e["captions"][3]["at"] + 15, until=e["captions"][3]["until"] + 15))
    yield m("caption for 'week.' dropped", lambda e: e["captions"].pop(11))
    yield m("hook ends 20 frames (0.7 s) long", lambda e: [c.update(out=c["out"] + 20) for c in e["clips"][4:6]])

if __name__ == "__main__":
    good = correct_edit()
    assert not shallow(good) and not lint(good), (shallow(good), lint(good))
    print(f"{'planted wrong edit':50} shallow check  timeline linter")
    s_caught = l_caught = n = 0
    for name, e in mutants():
        s, l = shallow(e), lint(e)
        n += 1; s_caught += bool(s); l_caught += bool(l)
        best = next((p for p in l if not p.startswith("length")), l[0]) if l else None
        print(f"{name:50} {('CAUGHT' if s else 'missed'):13}  {('CAUGHT: ' + best) if best else 'missed'}")
    print(f"\ncaught: shallow {s_caught}/{n}, linter {l_caught}/{n}")
    print("\nGrading the linter: loosen it the way a hurried verifier might (sync within 5 frames, length within 1 second):")
    for name, e in mutants():
        if not lint(e, sync_tolerance=5, length_tolerance=FPS):
            print(f"  gets through: {name}")
