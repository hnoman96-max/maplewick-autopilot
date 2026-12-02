"""Animated "idea made real" props for a shot: shot["magic"] is a list of
  {"type": "monster"|"cloud"|"blocks"|"bubble"|"burst", ...}
Common keys:
  pos [x, y]      world position (ignored when "attach" is given)
  to [x, y]       optional end position (moves between "move" [t0, t1], default the whole shot)
  attach "id"     follow that actor (cloud and blocks sit over the head, bubble beside it)
  appear t        0-1 of the shot when it pops in (default 0 = already there)
  vanish t        0-1 of the shot when it shrinks away (optional)
  size s          overall scale (default 1); "grow" [[t, s], ...] animates it
  color "#hex"    main colour
monster: "face" degrees (same convention as actors), "mood" "grumpy"|"happy"|"scared" (or "mood_at" [[t, mood]])
cloud:   "rain" true for falling streaks, "dark" true for a storm cloud
blocks:  "count" [[t, n], ...] - n blocks stacked on the head at time t (max 8)
bubble:  "icon" "monster"|"cake"|"heart"|"star" - a thought bubble holding a small icon
burst:   a ring of sparkles at "appear"
"""
import math
import random

from mathutils import Vector

D2R = math.pi / 180


def _vis(o, nframes, f0, f1=None):
    """Hide o outside [f0, f1)."""
    if f0 > 0:
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=0)
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=max(0, f0))
    if f1 is not None and f1 < nframes:
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=f1)


def _pop(t):
    """0 -> 1 with a springy overshoot over t in [0, 1]."""
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    c1 = 1.70158
    u = t - 1
    return 1 + (c1 + 1) * u ** 3 + c1 * u ** 2  # ease-out-back


def _interp(keys, t, default):
    if not keys:
        return default
    keys = sorted(keys, key=lambda k: k[0])
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return keys[-1][1]


def build(B, shot, chars, nframes, sc):
    """B is the build module (box, cyl, mat, empty helpers); chars maps id -> (Char, actor)."""
    rnd = random.Random(11)
    for i, m in enumerate(shot.get("magic") or []):
        kind = m["type"]
        f0 = int(m.get("appear", 0) * nframes)
        f1 = int(m["vanish"] * nframes) if "vanish" in m else None
        root = B.empty(f"magic{i}")
        host = chars[m["attach"]][0] if m.get("attach") in chars else None
        maker = {"monster": _monster, "cloud": _cloud, "blocks": _blocks, "bubble": _bubble,
                 "burst": _burst}[kind]
        parts = maker(B, m, root, nframes, f0, rnd, i)
        for o in parts:
            _vis(o, nframes, f0, f1 + 12 if f1 is not None else None)
        p0 = Vector((*m.get("pos", (0, 3)), 0))
        p1 = Vector((*m["to"], 0)) if "to" in m else p0
        mv0, mv1 = m.get("move", (0, 1))
        size = m.get("size", 1.0)
        face = m.get("face", 0)
        for f in range(nframes):
            t = f / max(1, nframes - 1)
            s = _interp(m.get("grow"), t, size)
            if f < f0:
                k = 0.0
            else:
                k = _pop((f - f0) / 12.0) if kind != "burst" else 1.0
            if f1 is not None and f >= f1:
                k *= max(0.0, 1 - (f - f1) / 12.0)
            if host is not None:
                sc.frame_set(f)
                hw = host.head_world()
                if kind == "bubble":
                    flip = -1 if host.root.matrix_world.translation.x > 0.3 else 1
                    pos = hw + Vector((0.9 * flip, 0, 0.9))
                elif kind == "cloud":
                    pos = hw + Vector((0, 0, 1.0 + 0.5 * s + 0.08 * math.sin(f * 0.15)))
                else:
                    pos = hw + Vector((0, 0, -0.35))
            else:
                u = min(1, max(0, (t - mv0) / max(1e-6, mv1 - mv0)))
                u = u * u * (3 - 2 * u)
                pos = p0.lerp(p1, u)
                if kind == "monster":
                    moving = p1 != p0 and mv0 < t < mv1
                    pos = pos + Vector((0, 0, abs(math.sin(f * (0.45 if moving else 0.12))) * (0.35 if moving else 0.08)))
                elif kind in ("bubble",):
                    pos = pos + Vector((0, 0, 0.1 * math.sin(f * 0.12)))
            root.location = pos
            root.keyframe_insert("location", frame=f)
            sk = max(0.001, s * k)
            fx = -1 if (kind == "bubble" and host is not None and host.root.matrix_world.translation.x > 0.3) else 1
            root.scale = (sk * fx, sk, sk)
            root.keyframe_insert("scale", frame=f)
            if kind == "monster":
                if p1 != p0 and mv0 <= t <= mv1 and "face" not in m:
                    d = p1 - p0
                    face = math.degrees(math.atan2(d.x, -d.y))
                wob = math.sin(f * 0.2) * 3
                root.rotation_euler = (0, 0, (face + wob) * D2R)
                root.keyframe_insert("rotation_euler", frame=f)
        if kind == "monster":
            _monster_faces(m, parts, nframes)
        if kind == "blocks":
            _blocks_count(m, parts, nframes, f0)
        if kind == "cloud" and m.get("rain"):
            _rain(parts, nframes)


# ---------------------------------------------------------------- monster

def _monster(B, m, root, nframes, f0, rnd, i):
    col = m.get("color", "#7b2cbf")
    body = B.mat(f"mon{i}", col, 0.55)
    belly = B.mat(f"monb{i}", m.get("belly", "#e0aaff"), 0.6)
    white = B.mat("monwhite", "#ffffff", 0.3)
    ink = B.mat("monink", "#1a1a1a", 0.4)
    horn = B.mat("monhorn", m.get("horn", "#ffd166"), 0.4)
    parts = []
    parts.append(B.box(f"m{i}_body", (1.8, 1.4, 1.9), (0, 0, 1.25), body, 0.35, root, segs=4))
    parts.append(B.box(f"m{i}_belly", (1.1, 0.1, 1.1), (0, -0.68, 1.05), belly, 0.25, root, segs=4))
    for sx in (-1, 1):
        parts.append(B.box(f"m{i}_leg", (0.55, 0.6, 0.5), (sx * 0.5, 0, 0.25), body, 0.15, root))
        parts.append(B.box(f"m{i}_arm", (0.4, 0.45, 0.9), (sx * 1.05, 0, 1.3), body, 0.15, root,
                           rot=(0, sx * 0.35, 0)))
        parts.append(B.box(f"m{i}_horn", (0.22, 0.22, 0.55), (sx * 0.55, 0, 2.35), horn, 0.08, root,
                           rot=(0, sx * -0.35, 0)))
    # two big eyes (white + pupil) and a mouth per mood; moods swap by toggling visibility
    for sx in (-1, 1):
        parts.append(B.box(f"m{i}_eye", (0.5, 0.08, 0.55), (sx * 0.4, -0.71, 1.75), white, 0.15, root, segs=4))
        parts.append(B.box(f"m{i}_pupil", (0.2, 0.06, 0.24), (sx * 0.36, -0.76, 1.7), ink, 0.08, root))
    mouths = {
        "grumpy": B.box(f"m{i}_mouth_grumpy", (0.8, 0.06, 0.12), (0, -0.72, 1.3), ink, 0.04, root),
        "happy": B.box(f"m{i}_mouth_happy", (0.6, 0.06, 0.12), (0, -0.72, 1.22), ink, 0.04, root),
        "scared": B.box(f"m{i}_mouth_scared", (0.35, 0.06, 0.45), (0, -0.72, 1.25), ink, 0.15, root, segs=4),
    }
    brows = {}
    for sx in (-1, 1):
        brows.setdefault("grumpy", []).append(
            B.box(f"m{i}_brow_grumpy", (0.5, 0.08, 0.1), (sx * 0.4, -0.73, 2.1), ink, 0.03, root, rot=(0, sx * -0.4, 0)))
        brows.setdefault("scared", []).append(
            B.box(f"m{i}_brow_scared", (0.5, 0.08, 0.1), (sx * 0.4, -0.73, 2.12), ink, 0.03, root, rot=(0, sx * 0.4, 0)))
    for t in ("grumpy", "happy", "scared"):
        mouths[t]["mood"] = t
        parts.append(mouths[t])
    for sx in (-1, 1):  # smile corners
        brows.setdefault("happy", []).append(
            B.box(f"m{i}_smile", (0.3, 0.06, 0.12), (sx * 0.38, -0.72, 1.3), ink, 0.04, root, rot=(0, sx * -0.6, 0)))
    for t, bs in brows.items():
        for b in bs:
            b["mood"] = t
            parts.append(b)
    return parts


def _monster_faces(m, parts, nframes):
    keys = m.get("mood_at") or [[0, m.get("mood", "grumpy")]]
    keys = sorted(keys, key=lambda k: k[0])
    f0 = int(m.get("appear", 0) * nframes)
    for o in parts:
        mood = o.get("mood")
        if mood is None:
            continue
        o.animation_data_clear()
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=0)
        for j, (t, md) in enumerate(keys):
            f = max(f0, int(t * nframes))
            o.hide_render = md != mood
            o.keyframe_insert("hide_render", frame=f)
        if "vanish" in m:
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=int(m["vanish"] * nframes) + 12)


# ---------------------------------------------------------------- cloud

def _cloud(B, m, root, nframes, f0, rnd, i):
    col = m.get("color", "#5c677d" if m.get("dark") else "#dfe7ef")
    cm = B.mat(f"cloud{i}", col, 0.9)
    parts = []
    for (x, z, r) in ((-0.55, 0, 0.45), (0, 0.15, 0.6), (0.55, 0, 0.45), (0.25, -0.1, 0.4), (-0.25, -0.1, 0.4)):
        parts.append(B.box(f"cl{i}", (r * 2, r * 1.6, r * 1.6), (x, 0, z), cm, r * 0.7, root, segs=4))
    if m.get("rain"):
        rm = B.mat("raindrop", "#4ea8de", 0.2, emit="#4ea8de", emit_strength=0.6)
        for j in range(10):
            d = B.box(f"rain{i}_{j}", (0.05, 0.05, 0.2), (rnd.uniform(-0.8, 0.8), rnd.uniform(-0.3, 0.3), -0.6),
                      rm, 0.0, root)
            d["drop"] = rnd.uniform(0, 1)
            parts.append(d)
    return parts


def _rain(parts, nframes):
    for d in parts:
        if "drop" not in d:
            continue
        ph = d["drop"]
        x, y = d.location.x, d.location.y
        for f in range(nframes):
            u = (f / 14.0 + ph) % 1.0
            d.location = (x, y, -0.45 - u * 0.75)
            d.keyframe_insert("location", frame=f)


# ---------------------------------------------------------------- blocks on the head

BLOCK_COLS = ["#ef476f", "#ffd166", "#06d6a0", "#118ab2", "#f78c6b", "#9b5de5", "#00bbf9", "#fee440"]


def _blocks(B, m, root, nframes, f0, rnd, i):
    parts = []
    for j in range(8):
        b = B.box(f"blk{i}_{j}", (0.62, 0.62, 0.42), (rnd.uniform(-0.06, 0.06), rnd.uniform(-0.05, 0.05), 0.21 + j * 0.44),
                  B.mat(f"blk{j}", BLOCK_COLS[j], 0.45), 0.06, root, rot=(0, 0, rnd.uniform(-0.25, 0.25)))
        b["blk"] = j
        parts.append(b)
    return parts


def _blocks_count(m, parts, nframes, f0):
    keys = sorted(m.get("count") or [[0, 3]], key=lambda k: k[0])
    for o in parts:
        j = o["blk"]
        o.animation_data_clear()
        shown_at = None
        for t, n in keys:
            if n > j:
                shown_at = max(f0, int(t * nframes)) + j % 3 * 3 if shown_at is None else shown_at
        if shown_at is None:
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=0)
            continue
        if shown_at > 0:
            o.hide_render = True
            o.keyframe_insert("hide_render", frame=0)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=shown_at)
        z = o.location.z
        for f in range(shown_at, min(nframes, shown_at + 10)):  # drop in from above
            u = (f - shown_at) / 9
            o.location.z = z + (1 - u) ** 2 * 1.5
            o.keyframe_insert("location", frame=f)
        o.location.z = z


# ---------------------------------------------------------------- thought bubble

def _bubble(B, m, root, nframes, f0, rnd, i):
    wm = B.mat("bubble", "#ffffff", 0.4, emit="#ffffff", emit_strength=0.25)
    parts = [B.box(f"bub{i}", (1.6, 0.25, 1.2), (0.4, 0, 0.6), wm, 0.45, root, segs=5),
             B.box(f"bubs{i}", (0.3, 0.2, 0.3), (-0.35, 0, -0.15), wm, 0.12, root, segs=4),
             B.box(f"bubt{i}", (0.18, 0.15, 0.18), (-0.6, 0, -0.45), wm, 0.08, root, segs=4)]
    icon = m.get("icon", "star")
    if icon == "monster":
        pm = B.mat("bubmon", m.get("color", "#7b2cbf"), 0.5)
        parts.append(B.box(f"bico{i}", (0.6, 0.2, 0.6), (0.4, -0.15, 0.6), pm, 0.15, root, segs=4))
        for sx in (-1, 1):
            parts.append(B.box(f"bicoe{i}", (0.14, 0.05, 0.16), (0.4 + sx * 0.13, -0.27, 0.68),
                               B.mat("monwhite", "#ffffff", 0.3), 0.04, root))
            parts.append(B.box(f"bicoh{i}", (0.08, 0.08, 0.2), (0.4 + sx * 0.2, -0.15, 0.97),
                               B.mat("monhorn", "#ffd166", 0.4), 0.03, root))
    elif icon == "cake":
        parts.append(B.box(f"bico{i}", (0.7, 0.2, 0.4), (0.4, -0.15, 0.5), B.mat("cake", "#f4a261", 0.6), 0.05, root))
        parts.append(B.box(f"bicot{i}", (0.72, 0.21, 0.12), (0.4, -0.15, 0.74), B.mat("icing", "#ffafcc", 0.5), 0.05, root))
        parts.append(B.box(f"bicoc{i}", (0.06, 0.06, 0.2), (0.4, -0.15, 0.9), B.mat("candle", "#e63946", 0.5), 0.0, root))
    elif icon == "heart":
        hm = B.mat("heart", "#ef233c", 0.4)
        for sx in (-1, 1):
            parts.append(B.box(f"bico{i}", (0.32, 0.18, 0.32), (0.4 + sx * 0.13, -0.15, 0.72), hm, 0.14, root, segs=4))
        parts.append(B.box(f"bicob{i}", (0.36, 0.18, 0.36), (0.4, -0.15, 0.52), hm, 0.05, root, rot=(0, 0.785, 0)))
    else:
        sm = B.mat("star", "#ffd60a", 0.3, emit="#ffd60a", emit_strength=0.4)
        parts.append(B.box(f"bico{i}", (0.5, 0.15, 0.5), (0.4, -0.15, 0.6), sm, 0.05, root, rot=(0, 0.785, 0)))
        parts.append(B.box(f"bico2{i}", (0.5, 0.15, 0.5), (0.4, -0.15, 0.6), sm, 0.05, root))
    return parts


# ---------------------------------------------------------------- sparkle burst

def _burst(B, m, root, nframes, f0, rnd, i):
    sm = B.mat("spark", m.get("color", "#ffd60a"), 0.3, emit=m.get("color", "#ffd60a"), emit_strength=2.0)
    parts = []
    for j in range(14):
        a = j / 14 * math.pi * 2
        o = B.box(f"spk{i}_{j}", (0.16, 0.16, 0.16), (0, 0, 1.2), sm, 0.02, root, rot=(0.6, 0.6, 0))
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=0)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=max(0, f0))
        for f in range(max(0, f0), min(nframes, f0 + 20)):
            u = (f - f0) / 19
            r = 0.3 + 2.2 * (1 - (1 - u) ** 2)
            o.location = (math.cos(a) * r, -0.2, 1.2 + math.sin(a) * r)
            o.keyframe_insert("location", frame=f)
            s = 1 - u
            o.scale = (s, s, s)
            o.keyframe_insert("scale", frame=f)
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=min(nframes, f0 + 20))
    return []
