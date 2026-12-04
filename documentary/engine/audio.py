"""Documentary soundtrack: narration bed, original orchestral score, procedural SFX + ambience, final mix.

usage: python3 documentary/engine/audio.py <slug>   -> work/doc-<slug>/mix.wav (48 kHz stereo, -14 LUFS)

Score: MIDI written here, rendered with FluidSynth + FluidR3_GM (MIT SoundFont) -> original, monetizable.
SFX: synthesized from noise/oscillators -> no third-party samples, no licensing questions.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

import mido
import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ASR, CONFIG, load, work_dir  # noqa: E402

SF2 = next((p for p in ("/usr/share/sounds/sf2/FluidR3_GM.sf2", "/usr/share/soundfonts/FluidR3_GM.sf2")
            if os.path.exists(p)), None)

# ------------------------------------------------------------------ score

STR, TREM, CELLO, BASS, HORN, TROMB, TIMP, PIANO, CHOIR, HARP, CELESTA, OBOE = 48, 44, 42, 43, 60, 57, 47, 0, 52, 46, 8, 68
# mood -> (root midi, minor, progression degrees, layers)
MOODS = {
    "calm":    (50, True, [0, 5, 2, 6], {"pad": STR, "arp": HARP, "mel": OBOE}),
    "mystery": (50, True, [0, 0, 5, 4], {"pad": TREM, "arp": CELESTA, "bass": BASS}),
    "tension": (50, True, [0, 1, 0, 5], {"pad": TREM, "ost": CELLO, "bass": BASS, "timp": TIMP, "brass": TROMB}),
    "sad":     (50, True, [0, 5, 3, 4], {"pad": STR, "mel": PIANO, "choir": CHOIR}),
    "reveal":  (50, True, [5, 3, 0, 4], {"pad": STR, "brass": HORN, "bass": BASS, "timp": TIMP}),
    "triumph": (53, False, [0, 4, 5, 3], {"pad": STR, "brass": HORN, "arp": HARP, "bass": BASS}),
}
MAJ = [0, 2, 4, 5, 7, 9, 11]
MIN = [0, 2, 3, 5, 7, 8, 10]
BPM = 72
BEAT = 60.0 / BPM
BAR = BEAT * 4
TPB = 480


def chord(root, minor, deg):
    sc = MIN if minor else MAJ
    return [root + sc[(deg + k) % 7] + 12 * ((deg + k) // 7) for k in (0, 2, 4)]


def compose(sections, total, out_wav, seed=7):
    """sections: [{start, dur, mood}] contiguous. Writes a WAV of `total` seconds."""
    rnd = np.random.default_rng(seed)
    ev = []  # (sec, ch, type, a, b)

    def note(ch, n, t0, d, v):
        ev.append((t0, ch, "on", int(n), int(max(1, min(127, v)))))
        ev.append((t0 + d, ch, "off", int(n), 0))
    chans = {}

    def ch_for(prog):
        if prog not in chans:
            c = len(chans)
            c = c + 1 if c >= 9 else c  # skip GM drum channel
            chans[prog] = c
            ev.append((0.0, c, "prog", prog, 0))
        return chans[prog]

    # merge adjacent same-mood sections so the music breathes across shots
    merged = []
    for s in sections:
        if merged and merged[-1]["mood"] == s["mood"]:
            merged[-1]["dur"] += s["dur"]
        else:
            merged.append(dict(s))
    for si, s in enumerate(merged):
        root, minor, prog, layers = MOODS.get(s["mood"], MOODS["calm"])
        t0, t1 = s["start"], s["start"] + s["dur"]
        nb = max(1, int(round(s["dur"] / BAR)))
        bar = s["dur"] / nb  # stretch bars to land exactly on the cut
        motif = rnd.choice([[0, 2, 1, 0], [4, 2, 3, 1], [0, 4, 3, 2], [2, 1, 0, -1]])
        for b in range(nb):
            tb = t0 + b * bar
            c = chord(root, minor, prog[b % len(prog)])
            fade_in = min(1.0, (b + 1) / 2)
            if "pad" in layers:
                for n in c:
                    note(ch_for(layers["pad"]), n, tb, bar * 1.02, 52 * fade_in)
            if "bass" in layers:
                note(ch_for(layers["bass"]), c[0] - 12, tb, bar, 62)
            if "choir" in layers and b % 2 == 0:
                note(ch_for(layers["choir"]), c[2] + 12, tb, bar * 2, 40)
            if "arp" in layers:
                for k in range(8):
                    note(ch_for(layers["arp"]), c[k % 3] + 12 * (1 + k // 3 % 2), tb + k * bar / 8, bar / 4, 44)
            if "ost" in layers:  # driving low-string ostinato
                for k in range(8):
                    note(ch_for(layers["ost"]), c[0] - (0 if k % 2 else 12), tb + k * bar / 8, bar / 9, 72 + (k == 0) * 14)
            if "timp" in layers and (b % 2 == 0 or s["mood"] == "tension"):
                note(ch_for(layers["timp"]), c[0] - 12, tb, bar / 2, 90)
            if "brass" in layers and b % 2 == 1:
                note(ch_for(layers["brass"]), c[0], tb, bar, 70)
                note(ch_for(layers["brass"]), c[2], tb, bar, 62)
            if "mel" in layers and b % 2 == 0 and b + 1 < nb:
                sc = MIN if minor else MAJ
                for k, deg in enumerate(motif):
                    p = root + 12 + sc[deg % 7] + 12 * (deg // 7)
                    note(ch_for(layers["mel"]), p, tb + k * bar / 2, bar / 2 * 0.95, 58)
    ev.sort(key=lambda e: (e[0], {"prog": 0, "off": 1, "on": 2}[e[2]]))
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
    for c in set(chans.values()):  # gentle hall
        tr.append(mido.Message("control_change", channel=c, control=91, value=70, time=0))
    last = 0
    for t, ch, typ, a, b in ev:
        tick = int(round(t / BEAT * TPB))
        dt = max(0, tick - last)
        last = max(last, tick)
        if typ == "prog":
            tr.append(mido.Message("program_change", channel=ch, program=a, time=dt))
        elif typ == "on":
            tr.append(mido.Message("note_on", channel=ch, note=a, velocity=b, time=dt))
        else:
            tr.append(mido.Message("note_off", channel=ch, note=a, velocity=0, time=dt))
    with tempfile.TemporaryDirectory() as td:
        mp = os.path.join(td, "s.mid")
        mid.save(mp)
        raw = os.path.join(td, "s.wav")
        subprocess.run(["fluidsynth", "-ni", "-g", "0.6", "-r", str(ASR), "-F", raw, SF2, mp], check=True,
                       capture_output=True)
        a, sr = sf.read(raw, dtype="float32")
    a = a if a.ndim == 2 else np.stack([a, a], 1)
    n = int(total * ASR)
    out = np.zeros((n, 2), np.float32)
    out[: min(n, len(a))] = a[:n]
    sf.write(out_wav, out, ASR)


# ------------------------------------------------------------------ SFX (all synthesized)

def _lp(x, a):
    """one-pole low-pass; a in (0,1], smaller = darker"""
    from scipy.signal import lfilter
    return lfilter([a], [1, a - 1], x).astype(np.float32)


def _bp(x, lo, hi):
    from scipy.signal import butter, sosfilt
    sos = butter(2, [lo, hi], btype="band", fs=ASR, output="sos")
    return sosfilt(sos, x).astype(np.float32)


def _env(n, a, r):
    e = np.ones(n, np.float32)
    a, r = int(a * ASR), int(r * ASR)
    if a:
        e[:a] = np.linspace(0, 1, a)
    if r:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def sfx(kind, dur, rng):
    n = max(1, int(dur * ASR))
    t = np.arange(n) / ASR
    noise = rng.standard_normal(n).astype(np.float32)
    if kind == "harbor":
        lap = _lp(noise, 0.02) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t) ** 2)
        out = lap / (np.abs(lap).max() + 1e-9) * 0.05
        for _ in range(int(dur / 6) + 1):  # distant gull
            s = int(rng.uniform(0, max(1, dur - 1)) * ASR)
            m = int(0.5 * ASR)
            tt = np.arange(m) / ASR
            f = 1400 + 500 * np.exp(-tt * 6) + 120 * np.sin(tt * 40)
            g = np.sin(2 * np.pi * np.cumsum(f) / ASR) * np.sin(np.pi * tt / tt[-1]) ** 2 * 0.012
            out[s:s + m] += g[: max(0, min(m, n - s))]
        return out
    if kind == "gulls":
        return sfx("harbor", dur, rng) * 1.6
    if kind == "city":
        out = _lp(noise, 0.01)
        out = out / (np.abs(out).max() + 1e-9) * 0.04
        for _ in range(int(dur * 1.5)):  # hooves/cart clops, far away
            s = int(rng.uniform(0, dur) * ASR)
            m = int(0.05 * ASR)
            c = rng.standard_normal(m).astype(np.float32) * np.exp(-np.arange(m) / ASR * 90) * 0.04
            out[s:s + m] += _lp(c, 0.3)[: max(0, min(m, n - s))]
        return out
    if kind in ("room", "clock"):
        out = _lp(noise, 0.008)
        out = out / (np.abs(out).max() + 1e-9) * 0.012
        if kind == "clock":
            for k in np.arange(0.2, dur, 1.0):
                s = int(k * ASR)
                m = int(0.03 * ASR)
                tick = np.sin(2 * np.pi * 2400 * np.arange(m) / ASR) * np.exp(-np.arange(m) / ASR * 200) * 0.05
                out[s:s + m] += tick[: max(0, min(m, n - s))]
        return out
    if kind == "groan":  # stressed steel: slow inharmonic moan
        f = 46 + 6 * np.sin(2 * np.pi * 0.17 * t)
        ph = 2 * np.pi * np.cumsum(f) / ASR
        g = (np.sin(ph) + 0.5 * np.sin(2.76 * ph) + 0.3 * np.sin(5.4 * ph)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.31 * t))
        return (g * _env(n, 1.5, 1.5) * 0.06).astype(np.float32)
    if kind == "rivets":  # rapid sharp pops
        out = np.zeros(n, np.float32)
        tt = 0.2
        while tt < min(dur, 3.5):
            s = int(tt * ASR)
            m = int(0.06 * ASR)
            p = rng.standard_normal(m).astype(np.float32) * np.exp(-np.arange(m) / ASR * 120)
            out[s:s + m] += (p * 0.5)[: max(0, min(m, n - s))]
            tt += rng.uniform(0.05, 0.25)
        return _bp(out, 900, 7000) * 1.5
    if kind in ("tear", "metal"):
        f = 300 + 900 * np.abs(np.sin(2 * np.pi * 0.7 * t)) + 200 * rng.standard_normal(n) * 0.05
        sq = np.sign(np.sin(2 * np.pi * np.cumsum(f) / ASR)) * 0.2
        out = _bp(noise * 0.6 + sq, 400, 4000) * _env(n, 0.02, dur * 0.6)
        return (out * 0.25).astype(np.float32)
    if kind == "roar":  # the wave: building low rumble with a hiss on top
        rum = _lp(noise, 0.004)
        rum = rum / (np.abs(rum).max() + 1e-9)
        hiss = _bp(noise, 1500, 6000)
        hiss = hiss / (np.abs(hiss).max() + 1e-9)
        env = np.clip(t / 1.5, 0, 1) * _env(n, 0, min(2.0, dur * 0.3))
        return ((rum * 0.34 + hiss * 0.04) * env).astype(np.float32)
    if kind == "crash":
        out = np.zeros(n, np.float32)
        for _ in range(int(dur * 1.2) + 2):
            s = int(rng.uniform(0, dur * 0.8) * ASR)
            m = int(0.5 * ASR)
            c = rng.standard_normal(m).astype(np.float32) * np.exp(-np.arange(m) / ASR * 9)
            out[s:s + m] += (_lp(c, 0.15) * 0.35)[: max(0, min(m, n - s))]
        return out
    if kind == "wind":
        w = _lp(noise, 0.006) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.08 * t + 1))
        return (w / (np.abs(w).max() + 1e-9) * 0.05).astype(np.float32)
    if kind in ("water", "hose", "pump"):
        out = _bp(noise, 300, 3000) * 0.05
        if kind == "pump":
            out += np.sin(2 * np.pi * 55 * t) * (np.sin(2 * np.pi * 0.9 * t) > 0.6) * 0.05
        return out.astype(np.float32)
    if kind in ("drip",):
        out = np.zeros(n, np.float32)
        for k in np.arange(0.5, dur, rng.uniform(0.9, 1.4)):
            s = int(k * ASR)
            m = int(0.12 * ASR)
            tt = np.arange(m) / ASR
            d = np.sin(2 * np.pi * (700 + 900 * tt) * tt) * np.exp(-tt * 40) * 0.05
            out[s:s + m] += d[: max(0, min(m, n - s))]
        return out
    if kind in ("brush", "paper", "wood", "steps", "wade"):
        rate = {"brush": 1.2, "paper": 0.5, "wood": 0.8, "steps": 3.0, "wade": 1.0}[kind]
        band = {"brush": (2000, 8000), "paper": (1500, 9000), "wood": (300, 2500), "steps": (100, 1500),
                "wade": (80, 900)}[kind]
        out = np.zeros(n, np.float32)
        for k in np.arange(0.3, dur, 1 / rate):
            s = int((k + rng.uniform(-0.05, 0.05)) * ASR)
            m = int((0.35 if kind in ("brush", "wade") else 0.12) * ASR)
            c = rng.standard_normal(m).astype(np.float32) * np.sin(np.pi * np.arange(m) / m) ** 2
            out[max(0, s):max(0, s) + m] += c[: max(0, min(m, n - max(0, s)))] * 0.06
        return _bp(out, *band)
    if kind == "train":
        out = _lp(noise, 0.01) * 0.3
        for k in np.arange(0, dur, 0.45):
            s = int(k * ASR)
            m = int(0.08 * ASR)
            c = rng.standard_normal(m).astype(np.float32) * np.exp(-np.arange(m) / ASR * 60)
            out[s:s + m] += c[: max(0, min(m, n - s))] * 0.3
        return _lp(out, 0.2) * 0.25
    if kind == "bell":
        out = np.zeros(n, np.float32)
        for k in (0.4, 1.4, 2.4):
            s = int(k * ASR)
            m = int(min(2.5, dur) * ASR)
            tt = np.arange(m) / ASR
            b = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((620, 1), (1520, 0.5), (2730, 0.3))) * np.exp(-tt * 2.2)
            out[s:s + m] += (b * 0.03)[: max(0, min(m, n - s))]
        return out
    if kind in ("boom", "stamp"):
        m = n
        tt = t
        f = 70 * np.exp(-tt * 3) + 30
        b = np.sin(2 * np.pi * np.cumsum(f) / ASR) * np.exp(-tt * (2.0 if kind == "boom" else 12)) * (0.5 if kind == "boom" else 0.3)
        return b.astype(np.float32)
    if kind == "tick":
        out = np.zeros(n, np.float32)
        for k in np.arange(0.3, dur, 1.6):
            s = int(k * ASR)
            m = int(0.04 * ASR)
            out[s:s + m] += (np.sin(2 * np.pi * 1800 * np.arange(m) / ASR) * np.exp(-np.arange(m) / ASR * 150) * 0.04)[
                : max(0, min(m, n - s))]
        return out
    return np.zeros(n, np.float32)


ONESHOT = {"boom": 4.0, "stamp": 1.0}


def whoosh(rng, d=1.0):
    n = int(d * ASR)
    x = _bp(rng.standard_normal(n).astype(np.float32), 300, 3000)
    return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.08


# ------------------------------------------------------------------ mix

def run(slug):
    doc, _ = load(slug)
    work = work_dir(doc["slug"])
    tm = json.load(open(os.path.join(work, "timing.json")))
    total = tm["total"]
    n = int(total * ASR) + ASR
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    rng = np.random.default_rng(1919)
    shots = {s["id"]: s for s in doc["shots"]}
    sections = []
    for seg in tm["shots"]:
        s0 = int(seg["start"] * ASR)
        if seg.get("wav"):
            v, sr = sf.read(seg["wav"], dtype="float32")
            v = np.interp(np.linspace(0, len(v), int(len(v) * ASR / sr), endpoint=False), np.arange(len(v)), v)
            voice[s0:s0 + len(v)] += v[: n - s0].astype(np.float32)
        shot = shots.get(seg["id"])
        mood = shot.get("mood", "calm") if shot else "reveal"
        sections.append({"start": seg["start"], "dur": seg["dur"], "mood": mood})
        kinds = shot.get("sfx", []) if shot else ["boom"]
        for k in kinds:
            d = ONESHOT.get(k, seg["dur"])
            e = sfx(k, d, rng)
            if k not in ONESHOT:
                e = e * _env(len(e), 0.4, 0.5)
            if k == "roar" and shot and shot.get("burst_at") is not None:  # the roar starts when the tank bursts
                off = int(shot["burst_at"] * seg["dur"] * ASR)
                e = np.concatenate([np.zeros(off, np.float32), e[: max(0, len(e) - off)]])
            if k in ("rivets", "tear") and shot and shot.get("burst_at") is not None:
                off = int(max(0, shot["burst_at"] * seg["dur"] - 0.8) * ASR)
                e = np.concatenate([np.zeros(off, np.float32), e[: max(0, len(e) - off)]])
            fx[s0:s0 + len(e)] += e[: n - s0]
        if seg["start"] > 0:  # soft transition whoosh on every cut into a non-3D segment
            if not shot or shot["kind"] != "3d":
                w = whoosh(rng, 0.9)
                a = max(0, s0 - int(0.45 * ASR))
                fx[a:a + len(w)] += w[: n - a]
    mus = os.path.join(work, "music.wav")
    compose(sections, total, mus)
    vpath, fpath = os.path.join(work, "voice_full.wav"), os.path.join(work, "fx.wav")
    sf.write(vpath, voice[: int(total * ASR)], ASR)
    sf.write(fpath, fx[: int(total * ASR)], ASR)
    out = os.path.join(work, "mix.wav")
    vchain = ("highpass=f=80,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3000:t=q:w=1.0:g=2,"
              "deesser=i=0.3,acompressor=threshold=0.1:ratio=3:attack=6:release=150:makeup=1.5")
    filt = ("[0:a]" + vchain + ",asplit=2[v][vk];"
            "[1:a]volume=0.55[m];[m][vk]sidechaincompress=threshold=0.04:ratio=6:attack=25:release=400[md];"
            "[2:a]volume=0.9,pan=stereo|c0=c0|c1=c0[fx];"
            "[v]pan=stereo|c0=c0|c1=c0[vs];"
            "[vs][md][fx]amix=inputs=3:duration=first:normalize=0,"
            "alimiter=limit=0.9:level=disabled[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vpath, "-i", mus, "-i", fpath,
                    "-filter_complex", filt, "-map", "[o]", "-ar", str(ASR), "-ac", "2", out + ".pre.wav"], check=True)
    target = float(CONFIG.get("loudness_lufs", -14))
    r = subprocess.run(["ffmpeg", "-nostats", "-i", out + ".pre.wav", "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    gain = target - float(m[-1]) if m else 0.0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out + ".pre.wav", "-af",
                    f"volume={gain:.2f}dB,alimiter=limit=0.89:attack=3:release=80:level=disabled", "-ar", str(ASR), out],
                   check=True)
    os.remove(out + ".pre.wav")
    print("OK", out, f"gain {gain:+.1f} dB")


if __name__ == "__main__":
    run(sys.argv[1])
