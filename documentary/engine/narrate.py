"""Narration stage: Kokoro (Apache-2.0, local) voice per shot + word timings + shot durations.

usage: python3 documentary/engine/narrate.py <slug>
writes work/doc-<slug>/voice/sNN.wav and work/doc-<slug>/timing.json
"""
import json
import os
import re
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, SR, load, work_dir  # noqa: E402

LEAD, TAIL = 0.35, 0.75
CHAPTER_CARD = 3.5
VISUAL_PAD = {"title": 2.5, "map": 1.5, "timeline": 1.5, "chart": 1.2, "memorial": 2.5, "end": 3.0, "archival": 1.0}

# spoken forms for things TTS reads badly; captions keep the written form
SAY = [
    (r"\b1919\b", "nineteen nineteen"), (r"\b1915\b", "nineteen fifteen"), (r"\b1917\b", "nineteen seventeen"),
    (r"\b1925\b", "nineteen twenty-five"), (r"\b2016\b", "twenty sixteen"), (r"\b1914\b", "nineteen fourteen"),
    (r"U\.S\.S\.", "U S S"), (r"\bIantosca\b", "Yan-toss-kah"), (r"\bDistasio\b", "Dee-stah-zee-oh"),
    (r"\bJell\b", "Jell"), (r"\bOgden\b", "Ogden"),
]


def spoken(text):
    for a, b in SAY:
        text = re.sub(a, b, text)
    return text


_K = None


def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(os.path.join(ROOT, "voices", "kokoro-v1.0.onnx"), os.path.join(ROOT, "voices", "voices-v1.0.bin"))
    return _K


def sentences(text):
    return [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]


def synth_line(text, voice, speed):
    chunks, words, t = [], [], LEAD
    for sent in sentences(text):
        audio, sr = kokoro().create(spoken(sent), voice=voice, speed=speed, lang="en-us")
        audio = np.asarray(audio, dtype=np.float32)
        nz = np.where(np.abs(audio) > 0.008)[0]
        if len(nz):
            audio = audio[max(0, nz[0] - 240): nz[-1] + 1600]
        dur = len(audio) / sr
        ws = sent.split()
        wts = [max(2, len(re.sub(r"[^A-Za-z0-9]", "", w))) + 1.6 + (2.5 if w[-1] in ",;:" else 0) for w in ws]
        acc = t
        for w, wt in zip(ws, wts):
            d = dur * wt / sum(wts)
            words.append([w, round(acc, 3), round(acc + d, 3)])
            acc += d
        chunks.append(audio)
        gap = 0.42 if sent.endswith((".", "?", "!")) else 0.2
        chunks.append(np.zeros(int(gap * SR), np.float32))
        t += dur + gap
    speech = np.concatenate(chunks) if chunks else np.zeros(1, np.float32)
    return speech, words


def run(slug):
    doc, _ = load(slug)
    work = work_dir(doc["slug"])
    vdir = os.path.join(work, "voice")
    os.makedirs(vdir, exist_ok=True)
    voice, speed = doc.get("narrator_voice", "af_bella"), doc.get("narrator_speed", 0.95)
    timing, t0 = [], 0.0
    chapters = {c["id"]: c["title"] for c in doc.get("chapters", [])}
    prev_ch = None
    for shot in doc["shots"]:
        if shot.get("ch") != prev_ch and prev_ch is not None and shot.get("ch") in chapters:
            # chapter card: a short breath between acts (music + title over the set)
            timing.append({"id": "ch-" + shot["ch"], "chapter_card": chapters[shot["ch"]], "start": round(t0, 3),
                           "dur": CHAPTER_CARD, "wav": None, "words": []})
            t0 += CHAPTER_CARD
        prev_ch = shot.get("ch")
        line = shot.get("line", "")
        wav = os.path.join(vdir, shot["id"] + ".wav")
        if line:
            speech, words = synth_line(line, voice, speed)
            dur = LEAD + len(speech) / SR + TAIL + VISUAL_PAD.get(shot["kind"], 0.0)
        else:
            speech, words = np.zeros(1, np.float32), []
            dur = float(shot.get("hold", 4.0))
        dur = max(dur, float(shot.get("min_dur", 0)))
        dur = round(dur * 30) / 30.0
        full = np.zeros(int(dur * SR), np.float32)
        s = int(LEAD * SR)
        full[s:s + len(speech)] = speech[: len(full) - s]
        sf.write(wav, full, SR)
        timing.append({"id": shot["id"], "start": round(t0, 3), "dur": dur, "wav": wav, "words": words})
        print(f"{shot['id']} {shot['kind']:9s} {dur:5.1f}s")
        t0 += dur
    json.dump({"total": round(t0, 2), "shots": timing}, open(os.path.join(work, "timing.json"), "w"), indent=1)
    kinds = {s["id"]: s["kind"] for s in doc["shots"]}
    n3d = sum(tm["dur"] for tm in timing if kinds.get(tm["id"]) == "3d")
    print(f"TOTAL {t0:.1f}s ({t0 / 60:.2f} min)  3D {n3d:.0f}s")


if __name__ == "__main__":
    run(sys.argv[1])
