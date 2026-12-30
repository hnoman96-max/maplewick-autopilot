"""Make the small "pop" for speech bubbles and characters in code (no paid sound credits), cached where produce.elsfx looks for it."""
import hashlib
import os
import subprocess

import numpy as np

PROMPT, DUR, SR = "made in code: cartoon pop", 0.3, 48000
t = np.arange(int(DUR * SR)) / SR
f = 420 + 900 * np.minimum(1, t / 0.055) ** 1.5   # quick rising blip
x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34) * np.minimum(1, t / 0.002)
x += 0.25 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR) * np.exp(-t * 60)
out = (x / np.abs(x).max() * 0.6 * 32767).astype("<i2")
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx2d", hashlib.sha1(f"{PROMPT}|{DUR}".encode()).hexdigest()[:12] + ".mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", dst], input=out.tobytes(), check=True)
print(dst)
