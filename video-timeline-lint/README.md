# A linter for an agent's video edit, and a test of the linter

After an AI agent edits a video, how does it know the result is good? There's no linter for video. This is a small, runnable start on the technical half of that, plus the check I'd put on the checker.

**The setup.** An agent's edit for "a 30-second hook from the interview, cut on word boundaries, captions on every spoken word": linked video and audio clips on V1/A1, frame positions at 30 fps, and captions, built from a source with word timings (`timeline.py`).

**Two checks.**
- *Shallow*: the length is within a second of the target and every clip points at real media.
- *Timeline linter* (`lint.py`): frame-exact length, clips inside their source (nothing freezes or glitches), no gaps or overlaps on a track, linked audio in sync with its video, cuts on word boundaries, and every spoken word captioned on time.

**Planted wrong edits.** Eight mistakes an agent really makes: audio slipped 3 frames, a 2-frame black gap, a cut inside a word, a clip that reads past the end of its source, an overlap, a caption half a second late, a dropped caption, a hook 0.7 s long.

```
$ python3 mutate.py
planted wrong edit                                 shallow check  timeline linter
audio of clip 2 slipped 3 frames (100 ms)          missed         CAUGHT: audio -3 frames out of sync at frame 118
2-frame black gap before clip 3                    missed         CAUGHT: V1: 2-frame gap at frame 206
clip 1 ends 6 frames into 'slowly.' (ripple edit)  missed         CAUGHT: cut inside the word 'slowly.' at source frame 400
clip 3 reads past the end of the source            missed         CAUGHT: V1 clip at 206 reads outside its source
clip 3 overlaps clip 2 by 4 frames                 missed         CAUGHT: V1: 4-frame overlap at frame 202
one caption 15 frames (0.5 s) late                 missed         CAUGHT: caption for 'video' missing or off its word
caption for 'week.' dropped                        missed         CAUGHT: caption for 'week.' missing or off its word
hook ends 20 frames (0.7 s) long                   missed         CAUGHT: length 920 frames, target 900

caught: shallow 0/8, linter 8/8

Grading the linter: loosen it the way a hurried verifier might (sync within 5 frames, length within 1 second):
  gets through: audio of clip 2 slipped 3 frames (100 ms)
  gets through: hook ends 20 frames (0.7 s) long
```

**What it shows.**
1. None of these show up in a quick check, and each one is something a viewer notices: lips out of sync, a black flash, a clipped word.
2. Planting mistakes also grades the verifier. Loosen sync to 5 frames and length to a second, and two mistakes get through; each survivor says which tolerance is too loose. That's how I'd decide a verifier is strict enough to gate a release, or to trust as a reward signal.
3. The same loop scales to the hard half (taste): every production failure becomes a planted case, so taste checks (pacing, story arc) get a regression suite instead of a vibe check.

This is the same idea as taskvet (github.com/suvvvv/taskvet), which plants small bugs in the reference solutions of AI coding benchmarks to check whether their tests would notice.
