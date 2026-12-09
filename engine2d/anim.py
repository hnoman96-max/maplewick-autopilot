"""Procedural motion for the 2D rig: walk/run cycles, idle breathing, blinks, glances, lip-sync."""
import math
import random


def walk(t, speed=1.0, run=False):
    """pose dict for a walk (or run) cycle at time t seconds. ~1.05 s per stride at speed 1."""
    period = (0.62 if run else 1.05) / speed
    ph = (t / period) * 2 * math.pi
    s, c2 = math.sin(ph), math.cos(2 * ph)
    amp = 38 if run else 24
    knee = 70 if run else 38
    p = {
        "near_hip": amp * s, "far_hip": -amp * s,
        "near_knee": knee * max(0, -math.cos(ph - 0.6)) + 4, "far_knee": knee * max(0, math.cos(ph - 0.6)) + 4,
        "near_foot": -12 * s, "far_foot": 12 * s,
        "near_shoulder": -(30 if run else 18) * s + 6, "far_shoulder": (30 if run else 18) * s - 6,
        "near_elbow": (60 if run else 18) + 10 * max(0, s), "far_elbow": (60 if run else 18) + 10 * max(0, -s),
        "bob": -0.06 * abs(c2) if not run else -0.12 * abs(c2),
        "lean": 9 if run else 3, "head": -2 if run else 0,
    }
    return p


def breathe(t, rate=0.25, scared=0.0):
    r = rate * (1 + 1.6 * scared)
    b = math.sin(t * 2 * math.pi * r)
    return {"bob": 0.012 * b, "lean": 0.8 * b, "near_shoulder": 9 + 1.2 * b, "far_shoulder": -6 - 1.2 * b,
            "head": 1.0 * math.sin(t * 2 * math.pi * r * 0.5)}


def merge(*poses, w=None):
    out = {}
    for i, p in enumerate(poses):
        k = 1.0 if w is None else w[i]
        for key, v in p.items():
            out[key] = out.get(key, 0.0) + v * k
    return out


def lerp_pose(a, b, t):
    keys = set(a) | set(b)
    return {k: a.get(k, 0.0) + (b.get(k, 0.0) - a.get(k, 0.0)) * t for k in keys}


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


class Blinker:
    """natural blink timing: 2-6 s apart, 0.16 s long, occasional double blink"""
    def __init__(self, seed, scared=False):
        rng = random.Random(seed)
        self.times = []
        t = rng.uniform(0.3, 2.0)
        while t < 300:
            self.times.append(t)
            if rng.random() < 0.18:
                self.times.append(t + 0.28)
            t += rng.uniform(1.2, 3.0) if scared else rng.uniform(2.2, 5.5)

    def __call__(self, t):
        for bt in self.times:
            dt = t - bt
            if 0 <= dt < 0.16:
                return math.sin(dt / 0.16 * math.pi)
            if bt > t:
                break
        return 0.0


def saccade(t, seed, base=(0.4, 0.0), nerv=0.0):
    """small eye darts: gaze holds, then jumps"""
    rng = random.Random(seed + int(t / (0.9 - 0.5 * nerv)))
    return (base[0] + rng.uniform(-0.25, 0.25) * (0.5 + nerv), base[1] + rng.uniform(-0.15, 0.15) * (0.5 + nerv))


def mouth_at(cues, t):
    """Rhubarb cues: list of (start, shape)"""
    shape = "X"
    for st, sh in cues:
        if st <= t:
            shape = sh
        else:
            break
    return shape
