"""Quality gate for a finished Short.

    python3 engine2d/qa.py <slug>            -> measures, builds frame strips, prints the scorecard
    (judged categories come from work2d/<slug>/qa_judged.json: {"category": [score, "reason"], ...})

Scores 13 categories /10 (scaled to 100). Pass = total >= 85 and no critical category below 7.
Measured: technical integrity (ffprobe/decode/loudness), subtitle accuracy (Whisper transcript vs
script), animation evidence (per-shot frame-difference motion), pacing (duration + first-cut time).
Judged (after looking at the strips): originality, hook, animation quality, character consistency,
cinematography, narration, sound design, ending, copyright, monetization suitability.
"""
import difflib
import importlib.util
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import db  # noqa: E402
from produce import validate, shot_spans, load_story  # noqa: E402

CATS = ["originality", "hook", "animation", "consistency", "cinematography", "narration", "sound",
        "subtitles", "pacing", "ending", "technical", "copyright", "monetization"]
CRITICAL = {"animation", "originality", "copyright", "technical"}


def frames_at(mp4, times, w=270, h=480):
    out = []
    for t in times:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", mp4, "-frames:v", "1", "-vf",
                              f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        out.append(np.frombuffer(raw, np.uint8).reshape(h, w, 3) if len(raw) == w * h * 3 else np.zeros((h, w, 3), np.uint8))
    return out


def norm(s):
    s = s.lower().replace("3:40", "three forty").replace("a.m.", "am").replace("p.m.", "pm")
    return re.sub(r"[^a-z' ]", " ", s).split()


def main(slug):
    story = load_story(os.path.join(ROOT, "stories2d", slug, "story.py"))
    work = os.path.join(ROOT, "work2d", slug)
    mp4 = os.path.join(ROOT, "output", f"{slug}.mp4")
    tl = json.load(open(os.path.join(work, "timeline.json")))
    spans = shot_spans(story, tl, tl["total"])
    measured = {}

    tech = validate(mp4, getattr(story, "MIN_SECONDS", 480))
    measured["technical"] = (10 if tech["pass"] else 3, "all ffprobe/decode/loudness checks pass" if tech["pass"]
                             else "failed: " + ", ".join(k for k, v in tech["checks"].items() if not v))

    # motion per shot: mean abs difference of frames 0.25 s apart, sampled 4x per shot (small = static)
    motion = []
    strips = []
    for k, (a, b) in enumerate(spans):
        ts = [a + (b - a) * u for u in (0.1, 0.35, 0.6, 0.85)]
        fr = frames_at(mp4, ts + [min(b - 0.02, t + 0.25) for t in ts], 135, 240)
        d = np.mean([np.abs(fr[i].astype(int) - fr[i + 4].astype(int)).mean() for i in range(4)])
        motion.append(round(float(d), 2))
        strips.append(np.concatenate(fr[:4], axis=1))
    sheet = np.concatenate(strips, axis=0)
    Image.fromarray(sheet).save(os.path.join(work, "qa_strips.png"))
    static = [i for i, m in enumerate(motion) if m < 0.6]
    measured["animation_evidence"] = motion
    an_auto = 10 if not static else max(3, 10 - 2 * len(static))

    # subtitles: Whisper transcript vs script
    from faster_whisper import WhisperModel
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    segs, _ = model.transcribe(np.frombuffer(pcm, np.float32), word_timestamps=True, vad_filter=True)
    heard = " ".join(s.text for s in segs)
    script = " ".join(ln["text"] for ln in story.LINES)
    sm = difflib.SequenceMatcher(None, norm(script), norm(heard))
    acc = sm.ratio()
    measured["subtitles"] = (10 if acc > 0.93 else 9 if acc > 0.88 else 7 if acc > 0.8 else 4,
                             f"script vs Whisper word match {acc:.0%}; captions are timed from ElevenLabs alignment")
    dur = tech["duration"]
    first_cut = spans[1][0] if len(spans) > 1 else dur
    pace_ok = 20 <= dur <= 45.5 and first_cut <= 6.5  # Shorts target is 20-30 s (RUN_ATLAS.md)
    measured["pacing"] = (9 if pace_ok else 6, f"{dur:.1f}s, first cut at {first_cut:.1f}s, {len(spans)} shots")

    judged_path = os.path.join(work, "qa_judged.json")
    judged = json.load(open(judged_path)) if os.path.exists(judged_path) else {}
    scores = {}
    for c in CATS:
        if c in ("technical", "subtitles", "pacing"):
            scores[c] = measured[c]
        elif c in judged:
            scores[c] = tuple(judged[c])
        else:
            scores[c] = (None, "NOT JUDGED YET: inspect qa_strips.png and fill qa_judged.json")
    if "animation" in judged:
        s, r = judged["animation"]
        scores["animation"] = (min(s, an_auto), r + f"; motion per shot {motion}" + (f"; STATIC shots {static}" if static else ""))
    missing = [c for c, (s, _) in scores.items() if s is None]
    total = round(sum(s for s, _ in scores.values() if s is not None) / (10 * len(CATS)) * 100, 1)
    crit = [c for c in CRITICAL if scores[c][0] is not None and scores[c][0] < 7]
    passed = not missing and total >= 85 and not crit
    print(f"\nQA {slug}")
    for c in CATS:
        s, r = scores[c]
        print(f"  {c:<15} {'--' if s is None else s:>3}/10  {r}")
    print(f"  TOTAL {total}/100   critical fails: {crit or 'none'}   missing: {missing or 'none'}")
    print("  RESULT:", "PASS" if passed else "FAIL")
    print("  heard:", heard[:400])
    db.add("qa", slug=slug, scores=json.dumps(scores), total=total, critical=json.dumps(crit), passed=int(passed),
           created=db.now())
    db.add("renders", slug=slug, path=mp4, duration=dur, lufs=tech["lufs"], passed=int(tech["pass"]), created=db.now())
    return passed


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1]) else 1)
