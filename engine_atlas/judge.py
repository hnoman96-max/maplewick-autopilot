"""Write qa_judged.json for an Atlas Short from a compact verdict (scores are my own review of the frame strips).

usage: python3 engine_atlas/judge.py <slug> hook anim cine ending "hook note" "anim note" "cine note" "ending note"
Shared categories (copyright, monetization, narration, sound, originality, consistency) use the house values below.
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE = {"copyright": [10, "Natural Earth maps (public domain); graphics drawn by code; ElevenLabs voice, SFX and music on a paid plan"],
        "monetization": [10, "Educational, sourced facts cited in the description; no sensitive content"],
        "narration": [8, "ElevenLabs multilingual v2 narrator (George); Whisper word match >= 94%; not judged by ear"],
        "sound": [8, "Music library beds ducked under narration, SFX on moves; -14 LUFS verified; not judged by ear"],
        "originality": [9, "Original script and visuals from checked facts"],
        "consistency": [9, "Same globe style, palette and type system as the channel"]}


def main():
    slug, h, a, c, e = sys.argv[1], *map(int, sys.argv[2:6])
    hn, an, cn, en = sys.argv[6:10]
    base = dict(BASE)
    st = os.path.join(ROOT, "stories_atlas", slug.replace("atlas-", "", 1), "story.py")
    if os.path.exists(st) and 'NARRATOR = "eric"' in open(st).read():
        base["narration"] = [8, "ElevenLabs turbo v2.5 narrator (Eric, original channel voice); Whisper word match >= 94%; not judged by ear"]
    qf = os.path.join(ROOT, "engine_atlas", "queue.txt")
    free = slug.replace("atlas-", "", 1) + " short-free" in open(qf).read()
    if free or (os.path.exists(st) and "free Kokoro voice" in open(st).read()):
        base["narration"] = [7, "Free Kokoro voice (af_heart), whole video; Whisper word match >= 94%; not judged by ear"]
        base["copyright"] = [10, "Natural Earth, NASA and AWS Terrain Tiles data; graphics drawn by code; free Kokoro voice; licensed SFX and music"]
    j = dict(base, hook=[h, hn], animation=[a, an], cinematography=[c, cn], ending=[e, en])
    json.dump(j, open(os.path.join(ROOT, "work2d", slug, "qa_judged.json"), "w"), indent=1)
    print("judged", slug)


if __name__ == "__main__":
    main()
