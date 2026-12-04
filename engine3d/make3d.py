"""Full 3D production for one story3d.json:

  python3 engine3d/make3d.py stories/<slug>/story3d.json [--stage voice|stills|render|final|thumb|all] [--res 720]

Stages are resumable: narration and rendered frames are cached under work/<slug>/.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import music  # noqa: E402

FPS = 30
SR = 24000
LEAD, TAIL = 0.25, 0.45


# ------------------------------------------------------------------ voice

_K = None


def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(os.path.join(ROOT, "voices", "kokoro-v1.0.onnx"), os.path.join(ROOT, "voices", "voices-v1.0.bin"))
    return _K


SPEED = {"dread": 0.93, "creep": 0.94, "warm": 0.96, "sad": 0.92, "mystery": 0.97, "tension": 1.02, "reveal": 0.95, "triumph": 1.0, "calm": 1.0}


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]


def pitch_shift(audio, sr, semis):
    """Lift a speaker's pitch (kids voiced by adult models) with rubberband, keeping length."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        src, dst = os.path.join(td, "a.wav"), os.path.join(td, "b.wav")
        sf.write(src, audio, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af",
                        f"rubberband=pitch={2 ** (semis / 12):.4f}:formant=shifted:transients=smooth", dst],
                       check=True)
        out, _ = sf.read(dst, dtype="float32")
    return out if out.ndim == 1 else out.mean(axis=1)


def voice_stage(story, work):
    os.makedirs(work, exist_ok=True)
    meta_path = os.path.join(work, "voice.json")
    meta = []
    for i, shot in enumerate(story["shots"]):
        who = shot.get("speaker")
        voice = story["cast"][who]["voice"] if who else story.get("narrator_voice", "af_heart")
        speed = SPEED.get(shot.get("mood"), 1.0)
        chunks, words = [], []
        t = LEAD
        for sent in sentences(shot["line"]):
            audio, sr = kokoro().create(sent, voice=voice, speed=speed, lang="en-us")
            audio = np.asarray(audio, dtype=np.float32)
            semis = story["cast"][who].get("pitch", 0) if who else 0
            if semis:
                audio = pitch_shift(audio, sr, semis)
            # trim leading/trailing silence for tight timing
            nz = np.where(np.abs(audio) > 0.01)[0]
            if len(nz):
                audio = audio[max(0, nz[0] - 200): nz[-1] + 1200]
            dur = len(audio) / sr
            ws = sent.split()
            weights = [max(2, len(re.sub(r"[^A-Za-z0-9]", "", w))) + 1.5 for w in ws]
            tot = sum(weights)
            acc = t
            for w, wt in zip(ws, weights):
                d = dur * wt / tot
                words.append([w, round(acc, 3), round(acc + d, 3)])
                acc += d
            chunks.append(audio)
            gap = 0.28 if sent.endswith((".", "?", "!")) else 0.12
            chunks.append(np.zeros(int(gap * sr), dtype=np.float32))
            t += dur + gap
        speech = np.concatenate(chunks)
        total = LEAD + len(speech) / SR + TAIL
        full = np.concatenate([np.zeros(int(LEAD * SR), np.float32), speech, np.zeros(int(TAIL * SR), np.float32)])
        wav = os.path.join(work, f"shot{i:02d}.wav")
        sf.write(wav, full, SR)
        nframes = int(round(total * FPS))
        meta.append({"wav": wav, "dur": nframes / FPS, "frames": nframes, "words": words, "speaker": who})
        print(f"shot {i + 1}: {nframes / FPS:.1f}s  {voice}")
    json.dump(meta, open(meta_path, "w"), indent=1)
    print("TOTAL", round(sum(m["dur"] for m in meta), 1), "s")
    return meta


# ------------------------------------------------------------------ render

def render_stage(story_path, story, meta, work, res, still=False, only=None):
    for i, m in enumerate(meta):
        if only is not None and i not in only:
            continue
        out = os.path.join(work, ("still" if still else "frames") + f"{i:02d}")
        if not still and os.path.exists(os.path.join(out, f"f_{m['frames'] - 1:04d}.png")):
            continue
        cmd = [sys.executable, os.path.join(HERE, "build.py"), story_path, str(i), out, str(m["frames"]),
               "--res", str(res)] + (["--still"] if still else [])
        print("render shot", i + 1, "frames", m["frames"], flush=True)
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# ------------------------------------------------------------------ sfx

ASR = 44100


def env(n, a, r):
    e = np.ones(n, np.float32)
    a, r = int(a * ASR), int(r * ASR)
    if a:
        e[:a] = np.linspace(0, 1, a)
    if r:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def sfx(kind, rng):
    if kind == "whoosh":
        n = int(0.9 * ASR)
        x = rng.standard_normal(n).astype(np.float32)
        out = np.zeros(n, np.float32)
        # sweeping one-pole low-pass
        a = np.linspace(0.02, 0.35, n) * np.sin(np.linspace(0, np.pi, n)) + 0.01
        y = 0.0
        for i in range(n):
            y += a[i] * (x[i] - y)
            out[i] = y
        o = out * np.sin(np.linspace(0, np.pi, n)) ** 2
        return o / (np.abs(o).max() + 1e-9) * 0.35
    if kind == "knock":
        out = np.zeros(int(1.4 * ASR), np.float32)
        for k, at in enumerate((0.0, 0.28, 0.56)):
            n = int(0.18 * ASR)
            t = np.arange(n) / ASR
            hit = (np.sin(2 * np.pi * 110 * t) * 0.8 + rng.standard_normal(n) * 0.25) * np.exp(-t * 38)
            s = int(at * ASR)
            out[s:s + n] += hit.astype(np.float32) * 0.45
        return out
    if kind == "creak":  # slow door hinge: rubbing friction with a wandering pitch
        n = int(1.5 * ASR)
        t = np.arange(n) / ASR
        f0 = 140 + 70 * np.sin(2 * np.pi * 0.6 * t) + 40 * np.sin(2 * np.pi * 2.3 * t)
        ph = 2 * np.pi * np.cumsum(f0) / ASR
        saw = (ph / np.pi % 2 - 1)
        grit = (rng.random(n) < 0.04 + 0.03 * np.sin(2 * np.pi * 7 * t)).astype(np.float32)
        o = (saw * 0.5 + np.sin(ph * 2) * 0.3) * (0.6 + 0.4 * grit) * np.sin(np.pi * t / t[-1]) ** 0.7
        return (o * 0.11).astype(np.float32)
    if kind == "steps":  # four soft footsteps on a wooden floor
        out = np.zeros(int(2.4 * ASR), np.float32)
        for at in (0.0, 0.6, 1.2, 1.8):
            m = int(0.16 * ASR)
            t = np.arange(m) / ASR
            hit = (np.sin(2 * np.pi * 75 * t) * 0.9 + rng.standard_normal(m) * 0.2) * np.exp(-t * 30)
            out[int(at * ASR):int(at * ASR) + m] += hit.astype(np.float32) * 0.32
        return out
    if kind == "scratch":  # something scratching behind a door
        n = int(1.6 * ASR)
        x = rng.standard_normal(n).astype(np.float32)
        x = x - np.concatenate([[0], x[:-1]]) * 0.9
        t = np.arange(n) / ASR
        gate = (np.sin(2 * np.pi * 5.5 * t) > 0.2).astype(np.float32) * np.sin(np.pi * t / t[-1])
        return (x * gate * 0.05).astype(np.float32)
    if kind == "hoot":  # owl: hoo... hoo-hoo
        out = np.zeros(int(1.8 * ASR), np.float32)
        for at, d in ((0.0, 0.45), (0.75, 0.22), (1.05, 0.4)):
            m = int(d * ASR)
            t = np.arange(m) / ASR
            out[int(at * ASR):int(at * ASR) + m] += (np.sin(2 * np.pi * (390 - 30 * t / d) * t) *
                                                     np.sin(np.pi * t / t[-1]) * 0.14).astype(np.float32)
        return out
    if kind == "bark":  # two small puppy yips
        out = np.zeros(int(0.9 * ASR), np.float32)
        for at in (0.0, 0.32):
            m = int(0.14 * ASR)
            t = np.arange(m) / ASR
            f = 900 - 2500 * t
            y = np.sin(2 * np.pi * np.cumsum(f) / ASR) + 0.3 * rng.standard_normal(m)
            out[int(at * ASR):int(at * ASR) + m] += (y * np.exp(-t * 14) * 0.18).astype(np.float32)
        return out
    if kind == "dig":  # paws scraping dirt
        n = int(1.8 * ASR)
        x = rng.standard_normal(n).astype(np.float32)
        k = np.ones(30, np.float32) / 30
        x = np.convolve(x, k, mode="same") * 4
        t = np.arange(n) / ASR
        gate = np.clip(np.sin(2 * np.pi * 3.2 * t), 0, 1) ** 2
        return (x * gate * 0.06).astype(np.float32)
    if kind == "thud":
        n = int(0.6 * ASR)
        t = np.arange(n) / ASR
        return ((np.sin(2 * np.pi * 55 * t) + rng.standard_normal(n) * 0.15) * np.exp(-t * 12) * 0.5).astype(np.float32)
    if kind == "sad":
        n = int(1.6 * ASR)
        t = np.arange(n) / ASR
        return (np.sin(2 * np.pi * (330 - 60 * t) * t) * np.exp(-t * 1.8) * 0.12).astype(np.float32)
    return np.zeros(1, np.float32)


def ambience(kind, dur, rng):
    n = int(dur * ASR)
    x = rng.standard_normal(n).astype(np.float32)
    # soft wind bed: heavily low-passed noise
    k = np.ones(400, np.float32) / 400
    bed = np.convolve(x, k, mode="same")
    bed = bed / (np.abs(bed).max() + 1e-9) * 0.025
    if kind in ("day", "dawn", "sunset"):
        for _ in range(int(dur * 0.8)):
            s = rng.integers(0, max(1, n - ASR))
            m = int(0.09 * ASR)
            t = np.arange(m) / ASR
            f0 = rng.uniform(2800, 4200)
            chirp = np.sin(2 * np.pi * (f0 + 1500 * np.sin(t * 60)) * t) * np.sin(np.pi * t / t[-1]) * 0.018
            for rep in range(int(rng.integers(1, 4))):
                ss = s + rep * int(0.13 * ASR)
                bed[ss:ss + m] += chirp[: max(0, min(m, n - ss))]
    elif kind == "night":
        t = np.arange(n) / ASR
        cr = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0.6) * (np.sin(2 * np.pi * 0.7 * t) > 0)
        bed += (cr * 0.006).astype(np.float32)
    elif kind == "interior":
        bed *= 0.4
    return bed


# ------------------------------------------------------------------ final mix + composite

def build_audio(story, meta, work):
    rng = np.random.default_rng(3)
    total = sum(m["dur"] for m in meta)
    n = int(total * ASR) + ASR
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    amb = np.zeros(n, np.float32)
    sections, stingers = [], []
    t0 = 0.0
    for shot, m in zip(story["shots"], meta):
        v, sr = sf.read(m["wav"], dtype="float32")
        if v.ndim > 1:
            v = v.mean(axis=1)
        v = np.interp(np.linspace(0, len(v), int(len(v) * ASR / sr), endpoint=False), np.arange(len(v)), v)
        s = int(t0 * ASR)
        voice[s:s + len(v)] += v[: n - s].astype(np.float32)
        a = ambience("interior" if shot["set"] == "interior" else shot.get("time", "day"), m["dur"], rng)
        amb[s:s + len(a)] += a[: n - s]
        sections.append({"start": t0, "dur": m["dur"], "mood": shot.get("mood", "calm")})
        for k in shot.get("sfx", []):
            at = 0.05 / max(m["dur"], 0.1)
            if "@" in k:  # "creak@0.4": at 40% of the shot
                k, at = k.split("@")[0], float(k.split("@")[1])
            when = t0 + at * m["dur"]
            if k in ("hit", "magic", "riser", "sting", "heartbeat"):
                stingers.append((when, k))
            elif k == "coins":
                pass
            else:
                e = sfx(k, rng)
                ss = int(when * ASR)
                fx[ss:ss + len(e)] += e[: max(0, n - ss)]
        for a_ in shot.get("actors", []):
            if "coin_pop" in a_:
                stingers.append((t0 + a_["coin_pop"] * m["dur"], "coin"))
        for fl in shot.get("coin_flights", []):
            at = t0 + fl[2] * m["dur"] + 0.75
            if fl[0] == "crowd":
                for k in range(8):
                    stingers.append((at + k * 0.09, "coin"))
            else:
                stingers.append((at, "coin"))
        t0 += m["dur"]
    mus_path = os.path.join(work, "music.wav")
    music.compose(sections, stingers, total, mus_path)
    vpath, fpath = os.path.join(work, "voice_full.wav"), os.path.join(work, "fx.wav")
    sf.write(vpath, voice[: int(total * ASR)], ASR)
    sf.write(fpath, (fx + amb)[: int(total * ASR)], ASR)
    mix = os.path.join(work, "mix.wav")
    # duck the music under the voice, then loudness-normalise for YouTube (-14 LUFS)
    # voice chain: rumble cut, de-mud, presence lift, de-ess, gentle levelling, a touch of room
    vchain = ("highpass=f=85,equalizer=f=280:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.0:g=2.5,"
              "equalizer=f=9000:t=h:w=0.7:g=1.5,deesser=i=0.35,"
              "acompressor=threshold=0.12:ratio=2.5:attack=8:release=160:makeup=1.4,"
              "aecho=0.85:0.6:28|47:0.07|0.04")
    filt = ("[1:a]volume=0.42,highpass=f=40[m];[0:a]" + vchain + ",asplit=2[v][vk];"
            "[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];"
            "[2:a]volume=1.0[fx];"
            "[v][md][fx]amix=inputs=3:duration=first:normalize=0,"
            "acompressor=threshold=0.25:ratio=3:attack=5:release=120,"
            "loudnorm=I=-14:TP=-1.5:LRA=9[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vpath, "-i", mus_path, "-i", fpath,
                    "-filter_complex", filt, "-map", "[out]", "-ar", "48000", "-ac", "2", mix], check=True)
    # second pass: measure, then trim to exactly -14 LUFS with a true-peak limiter
    import re
    r = subprocess.run(["ffmpeg", "-nostats", "-i", mix, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    if m:
        gain = max(-6.0, min(6.0, -14.0 - float(m[-1])))
        tmp = mix + ".tmp.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mix, "-af",
                        f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled",
                        "-ar", "48000", tmp], check=True)
        os.replace(tmp, mix)
    return mix


GRADES = {
    None: "vignette=PI/5,eq=saturation=1.08:contrast=1.03",
    # suspense: cooler shadows, a little less colour, deeper blacks, heavy vignette, moving film grain
    "thriller": ("eq=saturation=0.86:contrast=1.10:brightness=-0.015,"
                 "colorbalance=bs=0.07:bm=0.03:rh=0.03:gs=-0.01,"
                 "vignette=PI/3.8,noise=alls=6:allf=t+u"),
}


def composite(story, meta, work, out_mp4, res):
    import overlay
    mix = build_audio(story, meta, work)
    W, H = 1080, 1920
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-i", mix,
        "-vf", GRADES.get(story.get("style"), GRADES[None]),
        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-profile:v", "high",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    ov = overlay.Overlay(W, H)
    t_global = 0.0
    for i, (shot, m) in enumerate(zip(story["shots"], meta)):
        fdir = os.path.join(work, f"frames{i:02d}")
        track = json.load(open(os.path.join(fdir, "track.json")))
        counters = {a["who"]: a["counter"] for a in shot["actors"] if "counter" in a}
        for f in range(m["frames"]):
            img = overlay.load_frame(os.path.join(fdir, f"f_{f:04d}.png"), W, H)
            u = f / max(1, m["frames"] - 1)
            t = f / FPS
            # coin counters above heads
            for who, steps in counters.items():
                val = steps[0][1]
                changed_at = None
                for at, v in steps:
                    if u >= at:
                        if v != val:
                            changed_at = at
                        val = v
                pos = track["heads"].get(who, [None] * m["frames"])[min(f, len(track["heads"].get(who, [])) - 1)] \
                    if track["heads"].get(who) else None
                if pos and pos[2] > 0:
                    bump = 0.0
                    for at, v in steps[1:]:
                        dt = (u - at) * m["dur"]
                        if 0 <= dt < 0.35:
                            bump = 1 - dt / 0.35
                    ov.counter(img, pos[0] * W, pos[1] * H, val, bump, story.get("counter_icon", "coin"))
            # banners
            b = shot.get("banner")
            if b == "hook" and t < 3.2:
                ov.banner(img, story["hook_text"], t)
            elif b and b != "hook" and u >= shot.get("banner_at", 0.0):
                ov.banner(img, b, (u - shot.get("banner_at", 0.0)) * m["dur"])
            # in face-filling close-ups the default caption height lands on the mouth: drop to the chest
            yf = 0.83 if shot.get("camera", {}).get("preset") == "extreme_close" else 0.705
            if story.get("style") == "thriller":
                cd = shot.get("card")
                if cd:
                    ov.card(img, cd["text"], cd.get("sub"), t - cd.get("at", 0.0), cd.get("dur", 2.4))
                ov.subtitle_thriller(img, m["words"], t, y_frac=max(yf, 0.72))
                if i > 0 and f < 8:  # slower dip through black between scenes
                    img = overlay.dip(img, (f / 8) ** 1.5)
            else:
                ov.subtitle(img, m["words"], t, speaker=shot.get("speaker"), y_frac=yf)
                if i > 0 and f < 6:  # quick dip to soften cuts
                    img = overlay.dip(img, f / 6)
            ff.stdin.write(img.tobytes())
        t_global += m["dur"]
        print("composited shot", i + 1, flush=True)
    ff.stdin.close()
    ff.wait()
    print("OK", out_mp4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--stage", default="all")
    ap.add_argument("--res", type=int, default=720)
    ap.add_argument("--shots", default=None, help="comma list of 1-based shots (stills/render)")
    a = ap.parse_args()
    story = json.load(open(a.story))
    slug = story["slug"]
    work = os.path.join(ROOT, "work", slug)
    meta_path = os.path.join(work, "voice.json")
    only = [int(x) - 1 for x in a.shots.split(",")] if a.shots else None
    if a.stage in ("voice", "all") or not os.path.exists(meta_path):
        meta = voice_stage(story, work)
    else:
        meta = json.load(open(meta_path))
    if a.stage == "stills":
        render_stage(a.story, story, meta, work, 405, still=True, only=only)
    if a.stage in ("render", "all"):
        render_stage(a.story, story, meta, work, a.res, only=only)
    if a.stage in ("final", "all"):
        os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
        composite(story, meta, work, os.path.join(ROOT, "output", slug + ".mp4"), a.res)


if __name__ == "__main__":
    main()
