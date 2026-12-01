"""Narration (Piper TTS, offline), procedural background music and sound effects.

Everything here is generated locally, so there is no copyrighted music and no paid API.
"""
import os
import subprocess
import wave

import numpy as np

SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICE_DIR = os.environ.get("MAPLEWICK_VOICES", os.path.join(ROOT, "voices"))
DEFAULT_VOICE = "en_US-ryan-high"


def read_wav(path):
    with wave.open(path, "rb") as w:
        sr = w.getframerate()
        n = w.getnframes()
        ch = w.getnchannels()
        data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    if sr != SR:
        x_old = np.linspace(0, 1, len(data), endpoint=False)
        x_new = np.linspace(0, 1, int(len(data) * SR / sr), endpoint=False)
        data = np.interp(x_new, x_old, data).astype(np.float32)
    return data


def write_wav(path, data):
    data = np.clip(data, -1, 1)
    pcm = (data * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def tts(text, out_path, voice=DEFAULT_VOICE, speed=1.0):
    model = os.path.join(VOICE_DIR, voice + ".onnx")
    if not os.path.exists(model):
        raise FileNotFoundError(f"voice model missing: {model} (run setup.sh)")
    cmd = ["python3", "-m", "piper", "-m", model, "-f", out_path,
           "--length-scale", str(round(1.0 / speed, 3)), "--sentence-silence", "0.15"]
    subprocess.run(cmd, input=text.encode(), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return read_wav(out_path)


# ---------------------------------------------------------------- music

NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7,
        "G#": 8, "A": 9, "A#": 10, "B": 11}


def hz(semitones_from_a4):
    return 440.0 * 2 ** (semitones_from_a4 / 12.0)


MOODS = {
    # (root note, scale intervals, chord degrees, bpm)
    "upbeat":     ("C", [0, 2, 4, 5, 7, 9, 11], [0, 4, 5, 3], 112),
    "mysterious": ("A", [0, 2, 3, 5, 7, 8, 10], [0, 5, 3, 4], 84),
    "sad":        ("D", [0, 2, 3, 5, 7, 8, 10], [0, 3, 5, 4], 72),
    "epic":       ("E", [0, 2, 3, 5, 7, 8, 10], [0, 5, 6, 4], 96),
    "funny":      ("F", [0, 2, 4, 5, 7, 9, 11], [0, 3, 4, 0], 124),
}


def _env(n, attack, release):
    e = np.ones(n, dtype=np.float32)
    a = min(n, int(attack * SR))
    r = min(n - a, int(release * SR))
    if a:
        e[:a] = np.linspace(0, 1, a)
    if r:
        e[n - r:] = np.linspace(1, 0, r)
    return e


def music(duration, mood="upbeat", seed=0):
    root, scale, prog, bpm = MOODS.get(mood, MOODS["upbeat"])
    rng = np.random.default_rng(seed)
    n = int(duration * SR)
    out = np.zeros(n + SR, dtype=np.float32)
    beat = 60.0 / bpm
    bar = beat * 4
    base = NOTE[root] - 9 - 12  # semitones from A4, one octave down
    t_bar = 0.0
    i = 0
    while t_bar < duration:
        deg = prog[i % len(prog)]
        chord = [scale[(deg + k) % 7] + 12 * ((deg + k) // 7) for k in (0, 2, 4)]
        # soft pad
        start = int(t_bar * SR)
        ln = int(bar * SR)
        t = np.arange(ln) / SR
        pad = np.zeros(ln, dtype=np.float32)
        for c in chord:
            f = hz(base + c)
            pad += 0.5 * np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2 * f * t)
        pad *= _env(ln, 0.3, 0.4) * 0.05
        out[start:start + ln] += pad[: len(out) - start]
        # bass
        bl = int(beat * 2 * SR)
        for b in range(2):
            s = start + b * bl
            tt = np.arange(bl) / SR
            bass = np.sin(2 * np.pi * hz(base - 12 + chord[0]) * tt) * _env(bl, 0.01, 0.3) * 0.09
            out[s:s + bl] += bass[: max(0, len(out) - s)]
        # plucked arpeggio, eighth notes
        el = int(beat / 2 * SR)
        for k in range(8):
            if rng.random() < 0.15:
                continue
            c = chord[[0, 1, 2, 1, 0, 2, 1, 2][k]] + 12
            s = start + k * el
            tt = np.arange(el) / SR
            f = hz(base + c)
            pl = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 3 * f * tt))
            pl *= np.exp(-tt * 9) * 0.045
            out[s:s + el] += pl[: max(0, len(out) - s)]
        t_bar += bar
        i += 1
    out = out[:n]
    fade = min(n, int(1.5 * SR))
    out[n - fade:] *= np.linspace(1, 0, fade)
    return out


# ---------------------------------------------------------------- sfx

def sfx(name):
    if name in (None, "", "none"):
        return np.zeros(1, dtype=np.float32)
    if name == "ding":
        ln = int(0.5 * SR)
        t = np.arange(ln) / SR
        s = np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 8)
        s[int(0.08 * SR):] += (np.sin(2 * np.pi * 2093 * t) * np.exp(-t * 7))[: ln - int(0.08 * SR)]
        return (s * 0.25).astype(np.float32)
    if name == "whoosh":
        ln = int(0.6 * SR)
        noise = np.random.default_rng(1).standard_normal(ln).astype(np.float32)
        k = np.ones(40) / 40
        noise = np.convolve(noise, k, mode="same")
        return (noise * np.sin(np.linspace(0, np.pi, ln)) * 0.5).astype(np.float32)
    if name == "boom":
        ln = int(0.9 * SR)
        t = np.arange(ln) / SR
        f = 90 * np.exp(-t * 3) + 40
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4) * 0.6).astype(np.float32)
    if name == "pop":
        ln = int(0.15 * SR)
        t = np.arange(ln) / SR
        return (np.sin(2 * np.pi * (600 + 900 * t / 0.15) * t) * np.exp(-t * 30) * 0.4).astype(np.float32)
    if name == "sad":
        ln = int(1.0 * SR)
        t = np.arange(ln) / SR
        f = 392 - 120 * t
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2) * 0.18).astype(np.float32)
    if name == "gasp":
        ln = int(0.4 * SR)
        noise = np.random.default_rng(2).standard_normal(ln).astype(np.float32)
        noise = np.convolve(noise, np.ones(8) / 8, mode="same")
        return (noise * np.linspace(1, 0, ln) ** 2 * 0.25).astype(np.float32)
    return np.zeros(1, dtype=np.float32)
