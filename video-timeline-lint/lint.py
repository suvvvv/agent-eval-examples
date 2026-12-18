"""Checks on the agent's edit. `shallow` is what a quick automated check might do; `lint` is the timeline linter."""
from timeline import SOURCE, FPS

def _track(edit, name):
    return sorted((c for c in edit["clips"] if c["track"] == name), key=lambda c: c["at"])

def shallow(edit) -> list[str]:
    """Length within one second of the target and every clip points at real media."""
    end = max(c["at"] + c["out"] - c["in"] for c in edit["clips"])
    problems = []
    if abs(end - edit["target_frames"]) > FPS:
        problems.append(f"length {end} frames, target {edit['target_frames']}")
    problems += [f"unknown source {c['src']}" for c in edit["clips"] if c["src"] not in SOURCE]
    return problems

def lint(edit, sync_tolerance=0, length_tolerance=0) -> list[str]:
    problems = shallow(edit) if length_tolerance == FPS else []
    clips = edit["clips"]
    end = max(c["at"] + c["out"] - c["in"] for c in clips)
    if length_tolerance < FPS and abs(end - edit["target_frames"]) > length_tolerance:
        problems.append(f"length {end} frames, target {edit['target_frames']}")
    for c in clips:  # inside the source media, so nothing freezes or glitches
        if c["in"] < 0 or c["out"] > SOURCE[c["src"]]["frames"] or c["out"] <= c["in"]:
            problems.append(f"{c['track']} clip at {c['at']} reads outside its source")
    for name in ("V1", "A1"):  # no gaps (black frames, silence) and no overlaps on a track
        t = 0
        for c in _track(edit, name):
            if c["at"] > t:
                problems.append(f"{name}: {c['at'] - t}-frame gap at frame {t}")
            if c["at"] < t:
                problems.append(f"{name}: {t - c['at']}-frame overlap at frame {c['at']}")
            t = max(t, c["at"] + c["out"] - c["in"])
    for c in clips:  # audio in sync with its linked video: same source frame at the same timeline frame
        if c["track"] == "A1":
            v = clips[c["link"]]
            drift = (c["at"] - c["in"]) - (v["at"] - v["in"])
            if abs(drift) > sync_tolerance:
                problems.append(f"audio {drift:+d} frames out of sync at frame {c['at']}")
    words = SOURCE["interview.mp4"]["words"]
    for c in _track(edit, "V1"):  # cuts on word boundaries
        for cut in (c["in"], c["out"]):
            for word, ws, we in words:
                if ws < cut < we:
                    problems.append(f"cut inside the word '{word}' at source frame {cut}")
    spoken = []
    for c in _track(edit, "V1"):
        for word, ws, we in words:
            if c["in"] <= ws and we <= c["out"]:
                spoken.append((word, c["at"] + ws - c["in"], c["at"] + we - c["in"]))
    captions = {(cap["text"], cap["at"], cap["until"]) for cap in edit["captions"]}
    for word, s, e in spoken:  # every spoken word captioned, on time
        if (word, s, e) not in captions:
            problems.append(f"caption for '{word}' missing or off its word")
    return problems
