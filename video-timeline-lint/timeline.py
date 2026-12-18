"""A tiny timeline model (frames at 30 fps) and the edit an agent returned for: "make a 30-second hook from the interview,
cut on word boundaries, captions on every spoken word"."""
FPS = 30

# Source media: one interview take, with word timings from a transcript (start, end frame in the source).
SOURCE = {
    "interview.mp4": {
        "frames": 9000,  # 5 minutes
        "words": [("Most", 300, 312), ("teams", 314, 330), ("ship", 334, 350), ("video", 352, 370), ("too", 372, 382),
                  ("slowly.", 384, 410), ("We", 1200, 1208), ("fixed", 1210, 1228), ("that", 1230, 1242), ("in", 1244, 1250),
                  ("a", 1251, 1254), ("week.", 1256, 1280), ("Here's", 2400, 2414), ("how.", 2416, 2440)],
    }
}

# The agent's output: linked video/audio clips (same source range) placed back to back, plus captions.
def correct_edit():
    clips = []
    t = 0
    for src_in, src_out in [(296, 414), (1196, 1284), (2396, 3090)]:
        n = src_out - src_in
        clips.append({"track": "V1", "src": "interview.mp4", "in": src_in, "out": src_out, "at": t, "link": len(clips)})
        clips.append({"track": "A1", "src": "interview.mp4", "in": src_in, "out": src_out, "at": t, "link": len(clips) - 1})
        t += n
    captions = []
    for clip in clips:
        if clip["track"] != "V1":
            continue
        for word, ws, we in SOURCE["interview.mp4"]["words"]:
            if clip["in"] <= ws and we <= clip["out"]:
                captions.append({"text": word, "at": clip["at"] + ws - clip["in"], "until": clip["at"] + we - clip["in"]})
    return {"target_frames": 30 * FPS, "clips": clips, "captions": captions}
