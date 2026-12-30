"""Make the firework sound in code (no paid credits) and store it in the sound cache under its prompt key."""
import hashlib
import os
import subprocess

import numpy as np
from scipy.signal import butter, sosfilt

PROMPT, DUR, SR = "made in code: distant fireworks", 3, 48000
rng = np.random.RandomState(7)
n = DUR * SR
out = np.zeros(n + SR * 2)
for at, g in ((0.05, 1.0), (0.42, 0.6), (0.8, 0.75), (1.2, 0.9), (1.65, 0.6), (2.0, 0.7)):
    L = int(1.3 * SR)
    t = np.arange(L) / SR
    boom = sosfilt(butter(2, 170, "low", fs=SR, output="sos"), rng.randn(L)) * np.exp(-t * 6) * 4.5
    boom += np.sin(2 * np.pi * (62 * t - 14 * t * t)) * np.exp(-t * 8) * 0.8
    pops = np.zeros(L)
    for p in rng.uniform(0.18, 0.95, 45):   # crackle
        i, k = int(p * SR), int(0.006 * SR)
        pops[i:i + k] += rng.randn(k) * np.exp(-np.arange(k) / (0.0012 * SR)) * rng.uniform(0.1, 0.5) * (1.1 - p)
    pops = sosfilt(butter(2, [1200, 7000], "band", fs=SR, output="sos"), pops)
    s = int(at * SR)
    out[s:s + L] += g * (boom + pops * 0.8)
for d, g in ((0.09, 0.3), (0.17, 0.2), (0.29, 0.12)):   # echo from far away
    k = int(d * SR)
    out[k:] += out[:-k] * g
out = out[:n] * np.minimum(1, np.linspace(DUR, 0, n) / 0.5)
out = (np.tanh(out / np.abs(out).max() * 1.4) * 0.7 * 32767).astype("<i2")
key = hashlib.sha1(f"{PROMPT}|{float(DUR)}".encode()).hexdigest()[:12]
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx2d", key + ".mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", dst], input=out.tobytes(), check=True)
print(dst)
