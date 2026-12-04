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
dog:     "color", "face"; "act" [[t, "wag"|"dig"|"sit"|"bark"]] (default wag); trots while moving
owl:     "color"; "act" [[t, "perch"|"flap"|"peck"]]; "face"
eyes:    two glowing eyes in the dark ("color"), blinking; good in bushes, windows, under beds
door:    a free-standing door in its frame ("color", "face"); "open" [t0, t1] swings it open,
         "light" "#hex" spills light out from behind it once open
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
                 "burst": _burst, "dog": _dog, "owl": _owl, "eyes": _eyes, "door": _door}[kind]
        parts = maker(B, m, root, nframes, f0, rnd, i)
        for o in parts:
            _vis(o, nframes, f0, f1 + 12 if f1 is not None else None)
        z0 = m.get("z", 0.0)
        p0 = Vector((*m.get("pos", (0, 3)), z0))
        p1 = Vector((*m["to"], m.get("z_to", z0))) if "to" in m else p0
        mv0, mv1 = m.get("move", (0, 1))
        size = m.get("size", 1.0)
        face = m.get("face", 0)
        for f in range(nframes):
            t = f / max(1, nframes - 1)
            s = _interp(m.get("grow"), t, size)
            if f < f0:
                k = 0.0
            else:
                k = _pop((f - f0) / 12.0) if kind not in ("burst", "door", "eyes") else 1.0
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
                moving = p1 != p0 and mv0 < t < mv1
                if kind == "monster":
                    pos = pos + Vector((0, 0, abs(math.sin(f * (0.45 if moving else 0.12))) * (0.35 if moving else 0.08)))
                elif kind == "dog":
                    act = _act(m, t, "wag")
                    hop = 0.12 if moving else (0.25 if act == "bark" and (f // 6) % 2 == 0 else 0.0)
                    pos = pos + Vector((0, 0, abs(math.sin(f * 0.6)) * hop if moving else hop))
                elif kind == "owl":
                    pos = pos + Vector((0, 0, 0.15 * abs(math.sin(f * 0.5)) if _act(m, t, "perch") == "flap" else 0))
                elif kind in ("bubble",):
                    pos = pos + Vector((0, 0, 0.1 * math.sin(f * 0.12)))
            root.location = pos
            root.keyframe_insert("location", frame=f)
            sk = max(0.001, s * k)
            fx = -1 if (kind == "bubble" and host is not None and host.root.matrix_world.translation.x > 0.3) else 1
            root.scale = (sk * fx, sk, sk)
            root.keyframe_insert("scale", frame=f)
            if kind in ("monster", "dog", "owl", "door", "eyes"):
                if kind in ("monster", "dog") and p1 != p0 and mv0 <= t <= mv1 and "face" not in m:
                    d = p1 - p0
                    face = math.degrees(math.atan2(d.x, -d.y))
                wob = math.sin(f * 0.2) * 3 if kind == "monster" else 0
                if kind in ("dog",) and p1 != p0 and mv0 <= t <= mv1 and "face" not in m:
                    d = p1 - p0
                    face = math.degrees(math.atan2(d.x, -d.y))
                elif kind == "dog" and t > mv1 and "face_after" in m:
                    face = m["face_after"]
                root.rotation_euler = (0, 0, (face + wob) * D2R)
                root.keyframe_insert("rotation_euler", frame=f)
        if kind == "monster":
            _monster_faces(m, parts, nframes)
        if kind == "blocks":
            _blocks_count(m, parts, nframes, f0)
        if kind == "cloud" and m.get("rain"):
            _rain(parts, nframes)
        if kind == "dog":
            _dog_anim(m, parts, nframes)
        if kind == "owl":
            _owl_anim(m, parts, nframes)
        if kind == "eyes":
            _eyes_blink(parts, nframes, rnd)
        if kind == "door":
            _door_anim(m, parts, nframes)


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


# ---------------------------------------------------------------- helpers for acting props

def _act(m, t, default):
    a = default
    for t0, name in sorted(m.get("act") or [], key=lambda k: k[0]):
        if t >= t0:
            a = name
    return a


def _tag(o, **kw):
    for k, v in kw.items():
        o[k] = v
    return o


# ---------------------------------------------------------------- dog

def _dog(B, m, root, nframes, f0, rnd, i):
    col = m.get("color", "#c68642")
    fur = B.mat(f"dog{i}", col, 0.8)
    dark = B.mat(f"dogd{i}", m.get("ears", "#6b3e1f"), 0.8)
    ink = B.mat("dogink", "#141414", 0.3)
    white = B.mat("dogwhite", "#ffffff", 0.3)
    parts = [B.box(f"d{i}_body", (0.75, 1.5, 0.7), (0, 0.15, 0.85), fur, 0.18, root, segs=3)]
    head = B.empty(f"d{i}_headpivot", (0, -0.55, 1.15), root)
    parts.append(_tag(B.box(f"d{i}_head", (0.75, 0.7, 0.7), (0, -0.25, 0.25), fur, 0.18, head, segs=3)))
    parts.append(B.box(f"d{i}_snout", (0.42, 0.38, 0.3), (0, -0.7, 0.12), fur, 0.1, head))
    parts.append(B.box(f"d{i}_nose", (0.16, 0.08, 0.12), (0, -0.9, 0.22), ink, 0.04, head))
    for sx in (-1, 1):
        parts.append(B.box(f"d{i}_ear", (0.18, 0.2, 0.42), (sx * 0.38, -0.15, 0.3), dark, 0.06, head,
                           rot=(0, sx * 0.25, 0)))
        parts.append(B.box(f"d{i}_eye", (0.13, 0.05, 0.15), (sx * 0.17, -0.61, 0.38), white, 0.03, head))
        parts.append(B.box(f"d{i}_pup", (0.08, 0.04, 0.1), (sx * 0.17, -0.64, 0.37), ink, 0.02, head))
    legs = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            piv = B.empty(f"d{i}_legp", (sx * 0.24, 0.15 + sy * 0.52, 0.6), root)
            parts.append(B.box(f"d{i}_leg", (0.2, 0.2, 0.6), (0, 0, -0.3), fur, 0.06, piv))
            legs.append(_tag(piv, leg=sx * sy))
    tail = B.empty(f"d{i}_tailp", (0, 0.88, 1.05), root)
    parts.append(B.box(f"d{i}_tail", (0.12, 0.12, 0.55), (0, 0, 0.25), fur, 0.05, tail))
    m["_rig"] = (head, legs, tail)
    return parts


def _dog_anim(m, parts, nframes):
    head, legs, tail = m["_rig"]
    p0 = m.get("pos", (0, 3))
    p1 = m.get("to", p0)
    mv0, mv1 = m.get("move", (0, 1))
    for f in range(nframes):
        t = f / max(1, nframes - 1)
        act = _act(m, t, "wag")
        moving = tuple(p1) != tuple(p0) and mv0 < t < mv1
        wag = 1.0 if act in ("wag", "bark") or moving else 0.35
        tail.rotation_euler = (-0.5, math.sin(f * 1.1) * 0.6 * wag, 0)
        tail.keyframe_insert("rotation_euler", frame=f)
        hx = 0.0
        if act == "dig":
            hx = 0.55 + 0.15 * math.sin(f * 0.9)
        elif act == "sit":
            hx = -0.1
        elif act == "bark":
            hx = -0.25 if (f // 6) % 2 == 0 else 0.05
        head.rotation_euler = (hx, 0, math.sin(f * 0.07) * 0.15)
        head.keyframe_insert("rotation_euler", frame=f)
        for lg in legs:
            if moving:
                a = math.sin(f * 0.6) * 0.6 * lg["leg"]
            elif act == "dig" and lg.location.y < 0.15:
                a = 0.9 * math.sin(f * 0.9 + (lg.location.x > 0) * math.pi) - 0.4
            else:
                a = 0.0
            lg.rotation_euler = (a, 0, 0)
            lg.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- owl

def _owl(B, m, root, nframes, f0, rnd, i):
    col = m.get("color", "#8d6e53")
    fb = B.mat(f"owl{i}", col, 0.85)
    belly = B.mat(f"owlb{i}", m.get("belly", "#e9d8a6"), 0.85)
    eye = B.mat("owleye", "#ffd23f", 0.3, emit="#ffd23f", emit_strength=1.5)
    ink = B.mat("owlink", "#141414", 0.3)
    beak = B.mat("owlbeak", "#f4a261", 0.5)
    parts = [B.box(f"o{i}_body", (0.9, 0.75, 1.05), (0, 0, 0.6), fb, 0.3, root, segs=4),
             B.box(f"o{i}_belly", (0.6, 0.1, 0.65), (0, -0.37, 0.5), belly, 0.2, root, segs=3),
             B.box(f"o{i}_beak", (0.14, 0.14, 0.18), (0, -0.42, 0.78), beak, 0.04, root)]
    for sx in (-1, 1):
        parts.append(B.box(f"o{i}_eye", (0.28, 0.06, 0.28), (sx * 0.2, -0.39, 0.92), eye, 0.1, root, segs=3))
        parts.append(B.box(f"o{i}_pup", (0.12, 0.05, 0.14), (sx * 0.2, -0.43, 0.92), ink, 0.04, root))
        parts.append(B.box(f"o{i}_tuft", (0.14, 0.14, 0.3), (sx * 0.3, 0, 1.18), fb, 0.05, root, rot=(0, sx * -0.4, 0)))
        piv = B.empty(f"o{i}_wingp", (sx * 0.46, 0.05, 0.85), root)
        parts.append(B.box(f"o{i}_wing", (0.12, 0.55, 0.7), (0, 0, -0.32), fb, 0.06, piv))
        piv["wing"] = sx
        m.setdefault("_wings", []).append(piv)
    for sx in (-1, 1):
        parts.append(B.box(f"o{i}_foot", (0.18, 0.25, 0.08), (sx * 0.2, -0.1, 0.04), beak, 0.03, root))
    return parts


def _owl_anim(m, parts, nframes):
    for piv in m.get("_wings", []):
        for f in range(nframes):
            t = f / max(1, nframes - 1)
            a = _act(m, t, "perch")
            ang = (0.9 + 0.7 * math.sin(f * 0.9)) if a == "flap" else 0.05 * math.sin(f * 0.1)
            piv.rotation_euler = (0, piv["wing"] * -ang, 0)
            piv.keyframe_insert("rotation_euler", frame=f)
    body = next(o for o in parts if o.name.endswith("_body") or "_body" in o.name)
    root = body.parent
    for f in range(nframes):
        t = f / max(1, nframes - 1)
        a = _act(m, t, "perch")
        tilt = 0.35 * max(0, math.sin(f * 0.8)) if a == "peck" else 0.06 * math.sin(f * 0.05)
        root.rotation_euler.x = tilt
        root.keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- glowing eyes in the dark

def _eyes(B, m, root, nframes, f0, rnd, i):
    em = B.mat(f"glow{i}", m.get("color", "#ffe066"), 0.2, emit=m.get("color", "#ffe066"), emit_strength=9.0)
    parts = []
    for sx in (-1, 1):
        parts.append(B.box(f"ge{i}", (0.2, 0.05, 0.13), (sx * 0.22, 0, 0.5), em, 0.05, root, segs=3))
    return parts


def _eyes_blink(parts, nframes, rnd):
    for f in range(0, nframes, 2):
        closed = (f + 17) % 70 < 4
        for o in parts:
            o.scale = (1, 1, 0.1 if closed else 1)
            o.keyframe_insert("scale", frame=f)


# ---------------------------------------------------------------- door that creaks open

def _door(B, m, root, nframes, f0, rnd, i):
    wood = B.mat(f"door{i}", m.get("color", "#5d4037"), 0.7)
    frame = B.mat("doorframe", m.get("frame", "#3e2723"), 0.7)
    knob = B.mat("knob", "#d4af37", 0.25, 0.9)
    parts = [B.box(f"df{i}_l", (0.25, 0.4, 4.6), (-1.25, 0, 2.3), frame, 0.03, root),
             B.box(f"df{i}_r", (0.25, 0.4, 4.6), (1.25, 0, 2.3), frame, 0.03, root),
             B.box(f"df{i}_t", (2.75, 0.4, 0.25), (0, 0, 4.6), frame, 0.03, root),
             B.box(f"df{i}_back", (2.3, 0.1, 4.4), (0, 0.6, 2.2), B.mat("doordark", "#05060a", 1.0), 0.0, root)]
    hinge = B.empty(f"d{i}_hinge", (-1.12, -0.02, 0), root)
    parts.append(B.box(f"dd{i}", (2.24, 0.16, 4.35), (1.12, 0, 2.2), wood, 0.04, hinge))
    for z in (1.2, 3.1):
        parts.append(B.box(f"ddp{i}", (1.6, 0.05, 1.3), (1.12, -0.1, z), B.mat(f"doorp{i}", m.get("panel", "#6d4c41"), 0.7),
                           0.03, hinge))
    parts.append(B.box(f"ddk{i}", (0.14, 0.18, 0.14), (1.95, -0.16, 2.1), knob, 0.05, hinge, segs=3))
    m["_hinge"] = hinge
    if m.get("light"):
        import bpy
        bpy.ops.object.light_add(type="AREA", location=(0, 1.2, 2.2))
        L = bpy.context.object
        L.data.energy = 0.0
        L.data.size = 2.0
        L.data.color = B.hexrgb(m["light"])[:3]
        L.rotation_euler = (math.pi / 2, 0, 0)
        L.parent = root
        m["_light"] = L
        glow = B.box(f"dglow{i}", (2.2, 0.05, 4.3), (0, 0.55, 2.2),
                     B.mat(f"dglowm{i}", m["light"], 0.5, emit=m["light"], emit_strength=3.0), 0.0, root)
        m["_glow"] = glow
        parts.append(glow)
    return parts


def _door_anim(m, parts, nframes):
    hinge = m["_hinge"]
    t0, t1 = m.get("open", (2, 3))
    L = m.get("_light")
    glow = m.get("_glow")
    for f in range(nframes):
        t = f / max(1, nframes - 1)
        u = min(1, max(0, (t - t0) / max(1e-6, t1 - t0)))
        u = u * u * (3 - 2 * u)
        hinge.rotation_euler = (0, 0, -1.75 * u * m.get("swing", 1.0))
        hinge.keyframe_insert("rotation_euler", frame=f)
        if L is not None:
            L.data.energy = 1800 * u
            L.data.keyframe_insert("energy", frame=f)
    if glow is not None:
        glow.hide_render = True
        glow.keyframe_insert("hide_render", frame=0)
        glow.hide_render = False
        glow.keyframe_insert("hide_render", frame=max(1, int(t0 * nframes) + 2))
