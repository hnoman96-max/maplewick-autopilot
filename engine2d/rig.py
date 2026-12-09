"""Maplewick 2D character rig (skia vector, cut-out style with ink lines and cel shading).

A character is a parametric design (proportions, palette, hair, outfit) drawn from a 2D skeleton.
Every body part is a separate shape on its own bone, so arms, legs, torso, head, eyes, brows,
lids and mouth animate independently. Characters are drawn in a 3/4 view facing right; `facing=-1`
mirrors them. Units: 1 head height = `H` px; feet at local (0, 0), y grows downward.
"""
import math
import skia

INK = 0xFF0E0B10


def col(hexstr, a=255):
    h = hexstr.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def shade(c, k):
    """darken (k<1) or lighten (k>1) an skia color int"""
    r, g, b, a = skia.ColorGetR(c), skia.ColorGetG(c), skia.ColorGetB(c), skia.ColorGetA(c)
    if k <= 1:
        r, g, b = r * k, g * k, b * k
    else:
        t = k - 1
        r, g, b = r + (255 - r) * t, g + (255 - g) * t, b + (255 - b) * t
    return skia.Color(int(r), int(g), int(b), a)


def mix(c1, c2, t):
    f = lambda a, b: int(a + (b - a) * t)
    return skia.Color(f(skia.ColorGetR(c1), skia.ColorGetR(c2)), f(skia.ColorGetG(c1), skia.ColorGetG(c2)),
                      f(skia.ColorGetB(c1), skia.ColorGetB(c2)), 255)


def rot(v, deg):
    a = math.radians(deg)
    return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def capsule(p1, p2, w1, w2):
    """tapered capsule path between two points (w = half-widths)"""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy) or 1e-3
    ang = math.degrees(math.atan2(dy, dx))
    p = skia.Path()
    p.addCircle(p1[0], p1[1], w1)
    p.addCircle(p2[0], p2[1], w2)
    nx, ny = -dy / L, dx / L
    q = skia.Path()
    q.moveTo(p1[0] + nx * w1, p1[1] + ny * w1)
    q.lineTo(p2[0] + nx * w2, p2[1] + ny * w2)
    q.lineTo(p2[0] - nx * w2, p2[1] - ny * w2)
    q.lineTo(p1[0] - nx * w1, p1[1] - ny * w1)
    q.close()
    return union(p, q)


def union(*paths):
    out = paths[0]
    for p in paths[1:]:
        r = skia.Op(out, p, skia.PathOp.kUnion_PathOp)
        out = r if r is not None else out
    return out


def diff(a, b):
    r = skia.Op(a, b, skia.PathOp.kDifference_PathOp)
    return r if r is not None else skia.Path()


def inter(a, b):
    r = skia.Op(a, b, skia.PathOp.kIntersect_PathOp)
    return r if r is not None else skia.Path()


def smooth_poly(pts, closed=True):
    """Catmull-Rom through points -> cubic path (organic shapes from a few control points)"""
    p = skia.Path()
    n = len(pts)
    p.moveTo(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if closed or i > 0 else pts[i]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed or i + 2 < n else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    if closed:
        p.close()
    return p


class Light:
    """direction the key light comes FROM (screen space unit vector) + rim colour"""
    def __init__(self, dx=-0.7, dy=-0.5, rim=None, rim_k=0.0, shadow=0.62):
        L = math.hypot(dx, dy) or 1
        self.d = (dx / L, dy / L)
        self.rim = rim
        self.rim_k = rim_k
        self.shadow = shadow


def fill_part(c, path, color, light, H, ink=True, inkw=None, shadow=True, facing=1):
    paint = skia.Paint(AntiAlias=True, Color=color)
    c.drawPath(path, paint)
    if shadow and light:
        dx, dy = light.d
        dx *= facing  # light is in screen space; parts are drawn in mirrored space
        off = skia.Path(path)
        off.offset(-dx * H * 0.16, -dy * H * 0.16)
        sh = diff(path, off)
        c.drawPath(sh, skia.Paint(AntiAlias=True, Color=shade(color, light.shadow)))
        if light.rim is not None and light.rim_k > 0:
            off2 = skia.Path(path)
            off2.offset(dx * H * 0.05, dy * H * 0.05)
            rim = diff(path, off2)
            c.drawPath(rim, skia.Paint(AntiAlias=True, Color=mix(color, light.rim, light.rim_k)))
    if ink:
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=inkw or max(2.2, min(7.0, H * 0.04)), StrokeJoin=skia.Paint.kRound_Join))


# ---------------------------------------------------------------- design

DEFAULT = {
    "skin": "#c98e6b", "hair": "#2a1d18", "hair_style": "short", "eyes": "#4a3326",
    "top": "#5a6470", "top_style": "hoodie", "bottom": "#2c3440", "shoes": "#1b1b1f",
    "build": 1.0, "height": 7.4, "female": False, "age": "adult", "beard": False, "lips": None,
}


class Character:
    def __init__(self, name, design):
        self.name = name
        self.d = dict(DEFAULT, **design)
        d = self.d
        self.skin = col(d["skin"])
        self.hair = col(d["hair"])
        self.top = col(d["top"])
        self.bottom = col(d["bottom"])
        self.shoes = col(d["shoes"])
        self.iris = col(d["eyes"])
        self.lips = col(d["lips"]) if d.get("lips") else shade(self.skin, 0.78)

    # ------------------------------------------------------------ skeleton
    def skeleton(self, pose, H):
        """forward kinematics -> dict of joint positions (local, feet at origin)"""
        d = self.d
        hh = d["height"]
        leg = hh * 0.475
        thigh, shin = leg * 0.52 * H, leg * 0.48 * H
        bob = pose.get("bob", 0.0) * H
        pelvis = (pose.get("hip_x", 0.0) * H, -(thigh + shin) * 0.985 + bob - H * 0.12)
        spine_len = hh * 0.35 * H
        lean = pose.get("lean", 0.0)
        chest = add(pelvis, rot((0, -spine_len), lean))
        neck_top = add(chest, rot((0, -H * 0.3), lean + pose.get("neck", 0.0)))
        head_ang = lean + pose.get("neck", 0.0) + pose.get("head", 0.0)
        head_c = add(neck_top, rot((H * 0.06, -H * 0.5), head_ang))
        bw = d["build"] * (0.88 if d["female"] else 1.0)
        sh_w = 0.86 * H * bw
        j = {"pelvis": pelvis, "chest": chest, "neck": neck_top, "head": head_c, "head_ang": head_ang}
        # 3/4 view: near side (+x) is wider apart than the far side
        for side, sx in (("near", 1.0), ("far", -0.55)):
            shoulder = add(chest, rot((sx * sh_w, H * 0.12), lean))
            ua = pose.get(f"{side}_shoulder", 9.0 if side == "near" else -6.0)
            el = pose.get(f"{side}_elbow", 12.0)
            elbow = add(shoulder, rot((0, 1.38 * H), ua))
            wrist = add(elbow, rot((0, 1.22 * H), ua + el))
            hand = add(wrist, rot((0, 0.42 * H), ua + el + pose.get(f"{side}_wrist", 0.0)))
            hip = add(pelvis, rot((sx * 0.38 * H * bw, 0), lean * 0.3))
            th = pose.get(f"{side}_hip", 0.0)
            kn = pose.get(f"{side}_knee", 0.0)
            knee = add(hip, rot((0, thigh), th))
            ankle = add(knee, rot((0, shin), th - kn))
            toe = add(ankle, rot((H * 0.62, H * 0.02), pose.get(f"{side}_foot", 0.0) + (th - kn) * 0.4))
            j[f"{side}_wr"] = pose.get(f"{side}_wrist", 0.0)
            j.update({f"{side}_shoulder": shoulder, f"{side}_elbow": elbow, f"{side}_wrist": wrist,
                      f"{side}_hand": hand, f"{side}_hip": hip, f"{side}_knee": knee,
                      f"{side}_ankle": ankle, f"{side}_toe": toe, f"{side}_ua": ua, f"{side}_el": el})
        return j

    # ------------------------------------------------------------ drawing
    def draw(self, c, x, y, H, pose=None, face=None, facing=1, light=None, props=None):
        """draw at screen (x, y) = feet position. pose/face are dicts (see poses.py)."""
        pose = pose or {}
        face = face or {}
        light = light or Light()
        j = self.skeleton(pose, H)
        self._pose = pose
        c.save()
        c.translate(x, y)
        if facing < 0:
            c.scale(-1, 1)
        self._shadow_blob(c, H)
        self._arm(c, j, "far", H, light, facing, dim=0.82)
        self._leg(c, j, "far", H, light, facing, dim=0.82)
        self._leg(c, j, "near", H, light, facing)
        self._torso(c, j, H, light, facing)
        self._head(c, j, H, light, face, facing)
        if props and props.get("phone"):
            self._phone(c, j, H, props["phone"])
        self._arm(c, j, "near", H, light, facing)
        if props and props.get("flashlight"):
            self._flashlight(c, j, H)
        c.restore()
        return j

    def _shadow_blob(self, c, H):
        p = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, 90),
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, H * 0.12))
        c.drawOval(skia.Rect(-H * 1.3, -H * 0.18, H * 1.5, H * 0.2), p)

    def _arm(self, c, j, side, H, light, facing, dim=1.0):
        bw = self.d["build"]
        s, e, w, h = j[f"{side}_shoulder"], j[f"{side}_elbow"], j[f"{side}_wrist"], j[f"{side}_hand"]
        sleeve = self.top if self.d["top_style"] != "tank" else self.skin
        upper = capsule(s, e, H * 0.25 * bw, H * 0.19 * bw)
        lower = capsule(e, w, H * 0.19 * bw, H * 0.15 * bw)
        arm = union(upper, lower)
        fill_part(c, arm, shade(sleeve, dim), light, H, facing=facing)
        bend = abs(j[f"{side}_el"])
        if bend > 15:
            fp = skia.Paint(AntiAlias=True, Color=shade(sleeve, 0.55 * dim), Style=skia.Paint.kStroke_Style,
                            StrokeWidth=max(1.2, H * 0.018), StrokeCap=skia.Paint.kRound_Cap)
            for k_ in (-1, 1):
                a0 = add(e, rot((H * 0.1 * k_, -H * 0.04), j[f"{side}_ua"]))
                a1 = add(e, rot((H * 0.02 * k_, H * 0.06), j[f"{side}_ua"]))
                c.drawLine(a0[0], a0[1], a1[0], a1[1], fp)
        # hand: palm + four jointed fingers + thumb. grip 0 = open/relaxed, 1 = fist / holding
        ang = j[f"{side}_ua"] + j[f"{side}_el"] + j.get(f"{side}_wr", 0.0)
        grip = self._pose.get(f"{side}_grip", 0.35)
        spread = self._pose.get(f"{side}_spread", 0.0)
        Hh = H * 1.55  # hand scale: about 3/4 of a head long
        palm = smooth_poly([add(w, rot((px * Hh, py * Hh), ang)) for px, py in
                            [(-0.13, -0.02), (0.13, -0.02), (0.15, 0.2), (0.0, 0.26), (-0.13, 0.2)]])
        parts = [palm]
        for k, fx in enumerate((-0.09, -0.03, 0.03, 0.09)):
            base = add(w, rot((fx * Hh, 0.2 * Hh), ang))
            fa = ang + (k - 1.5) * 6 * (1 + 3 * spread)
            L1 = H * (0.15 if k in (1, 2) else 0.13)
            mid = add(base, rot((0, L1), fa - 55 * grip))
            tip = add(mid, rot((0, L1 * 0.85), fa - 130 * grip))
            parts.append(union(capsule(base, mid, Hh * 0.034, Hh * 0.03), capsule(mid, tip, Hh * 0.03, Hh * 0.026)))
        tb = add(w, rot((0.12 * Hh, 0.06 * Hh), ang))
        tm = add(tb, rot((0, 0.12 * Hh), ang - 40 + 40 * grip))
        parts.append(union(capsule(tb, tm, Hh * 0.045, Hh * 0.036),
                           capsule(tm, add(tm, rot((0, 0.09 * Hh), ang - 20 + 50 * grip)), Hh * 0.036, Hh * 0.03)))
        handp = union(*parts)
        fill_part(c, handp, shade(self.skin, dim), light, H, facing=facing, inkw=max(1.6, min(4.5, H * 0.026)))
        cuff = capsule(add(w, rot((0, -0.06 * H), ang)), add(w, rot((0, -0.01 * H), ang)), H * 0.16, H * 0.16)
        if self.d["top_style"] in ("hoodie", "jacket", "uniform", "coat"):
            fill_part(c, cuff, shade(sleeve, dim * 0.85), light, H, shadow=False, facing=facing)

    def _leg(self, c, j, side, H, light, facing, dim=1.0):
        bw = self.d["build"]
        hp, kn, an, to = j[f"{side}_hip"], j[f"{side}_knee"], j[f"{side}_ankle"], j[f"{side}_toe"]
        thigh = capsule(hp, kn, H * 0.4 * bw, H * 0.27 * bw)
        shin = capsule(kn, an, H * 0.27 * bw, H * 0.17 * bw)
        fill_part(c, union(thigh, shin), shade(self.bottom, dim), light, H, facing=facing)
        heel = add(an, (-H * 0.12, H * 0.12))
        shoe = smooth_poly([add(an, (-H * 0.16, -H * 0.06)), add(an, (H * 0.1, -H * 0.08)),
                            add(to, (0, -H * 0.06)), add(to, (H * 0.06, H * 0.08)),
                            add(heel, (H * 0.1, H * 0.06)), heel])
        fill_part(c, shoe, shade(self.shoes, dim), light, H, facing=facing)

    def _torso(self, c, j, H, light, facing):
        d = self.d
        bw = d["build"] * (0.88 if d["female"] else 1.0)
        pe, ch, nk = j["pelvis"], j["chest"], j["neck"]
        lean = math.degrees(math.atan2(ch[0] - pe[0], -(ch[1] - pe[1])))
        R = lambda v: add(pe, rot((v[0] * H, v[1] * H), lean))
        sp = (ch[1] - pe[1]) / H  # negative
        top_y = sp - 0.05
        waist = 0.62 if d["female"] else 0.7
        hipw = 0.72 if d["female"] else 0.66
        pts = [(-0.62 * bw, top_y + 0.12), (-0.34 * bw, top_y - 0.04), (0.42 * bw, top_y - 0.06),
               (0.95 * bw, top_y + 0.14), (0.86 * bw, top_y + 0.75), (waist * bw, sp * 0.35),
               (hipw * bw, 0.22), (-0.48 * bw, 0.24), (-0.5 * bw, sp * 0.35), (-0.58 * bw, top_y + 0.8)]
        body = smooth_poly([R(p) for p in pts])
        # pants top (hips) under the shirt hem
        hips = smooth_poly([R(p) for p in [(-0.5 * bw, -0.1), (hipw * bw + 0.02, -0.12),
                                            (hipw * bw + 0.05, 0.36), (-0.52 * bw, 0.38)]])
        fill_part(c, hips, self.bottom, light, H, facing=facing)
        fill_part(c, body, self.top, light, H, facing=facing)
        ink = skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, H * 0.03),
                         StrokeCap=skia.Paint.kRound_Cap)
        st = d["top_style"]
        if st == "hoodie":
            # hood bunched behind the neck + pocket + drawstrings
            hood = smooth_poly([R((-0.55 * bw, top_y + 0.05)), R((-0.3 * bw, top_y - 0.32)),
                                R((0.25 * bw, top_y - 0.28)), R((0.45 * bw, top_y + 0.05)),
                                R((0.0, top_y + 0.22))])
            fill_part(c, hood, shade(self.top, 0.86), light, H, facing=facing)
            pocket = smooth_poly([R((-0.3 * bw, sp * 0.3)), R((0.62 * bw, sp * 0.3)), R((0.66 * bw, 0.06)),
                                  R((-0.32 * bw, 0.08))])
            c.drawPath(pocket, ink)
            for dx in (0.1, 0.3):
                p = skia.Path(); a = R((dx * bw, top_y + 0.12)); b = R((dx * bw + 0.02, top_y + 0.7))
                p.moveTo(*a); p.lineTo(*b); c.drawPath(p, ink)
        elif st in ("jacket", "coat", "uniform"):
            p = skia.Path(); a = R((0.22 * bw, top_y + 0.02)); b = R((0.26 * bw, 0.2))
            p.moveTo(*a); p.lineTo(*b); c.drawPath(p, ink)
            collar = smooth_poly([R((-0.2 * bw, top_y - 0.02)), R((0.22 * bw, top_y + 0.02)),
                                  R((0.05 * bw, top_y + 0.42)), R((-0.15 * bw, top_y + 0.12))])
            fill_part(c, collar, shade(self.top, 0.8), light, H, facing=facing)
            if st == "uniform":
                badge = skia.Path(); bc = R((0.55 * bw, top_y + 0.45))
                badge.addRect(skia.Rect(bc[0] - H * 0.12, bc[1] - H * 0.07, bc[0] + H * 0.12, bc[1] + H * 0.07))
                fill_part(c, badge, col("#d8d2c0"), None, H, inkw=max(1.0, H * 0.02), facing=facing)
        # neck
        neck = capsule(add(ch, (H * 0.05, -H * 0.05)), add(nk, (H * 0.05, H * 0.05)), H * 0.2, H * 0.18)
        neck = diff(neck, body)
        fill_part(c, neck, shade(self.skin, 0.9), light, H, facing=facing)

    # ------------------------------------------------------------ head + face
    def _head(self, c, j, H, light, face, facing):
        d = self.d
        hc, ang = j["head"], j["head_ang"]
        c.save()
        c.translate(*hc)
        c.rotate(ang)
        turn = face.get("turn", 0.0)  # -1 (looking back over shoulder) .. 0 (3/4) .. 1 (profile)
        fx = 0.12 + 0.1 * turn  # face centre shift towards facing side
        # back hair (behind the head)
        self._hair(c, H, light, facing, back=True)
        skull = smooth_poly([(x * H, y * H) for x, y in [
            (-0.46, -0.1), (-0.38, -0.46), (0.0, -0.6), (0.36, -0.5), (0.48, -0.18),
            (0.46 + 0.05 * turn, 0.12), (0.32 + 0.06 * turn, 0.38), (0.08 + 0.05 * turn, 0.5),
            (-0.2, 0.38), (-0.4, 0.18)]])
        ear = smooth_poly([(x * H, y * H) for x, y in [(-0.34, -0.06), (-0.47, -0.1), (-0.5, 0.06),
                                                       (-0.42, 0.2), (-0.32, 0.14)]])
        fill_part(c, ear, shade(self.skin, 0.92), light, H, facing=facing)
        fill_part(c, skull, self.skin, light, H, facing=facing)
        # cheek blush / under-eye darkness for tired night characters
        if face.get("tired"):
            for ex in (fx + 0.02, fx + 0.3):
                c.drawOval(skia.Rect((ex - 0.1) * H, 0.0, (ex + 0.08) * H, 0.07 * H),
                           skia.Paint(AntiAlias=True, Color=shade(self.skin, 0.8),
                                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, H * 0.02)))
        if d.get("beard"):
            beard = smooth_poly([(x * H, y * H) for x, y in [(-0.36, 0.1), (0.0, 0.18), (0.42, 0.12),
                                                             (0.3, 0.42), (0.06, 0.52), (-0.22, 0.38)]])
            beard = inter(beard, skull)
            c.drawPath(beard, skia.Paint(AntiAlias=True, Color=mix(self.skin, self.hair, 0.55)))
        c.save()
        c.clipPath(skull, doAntiAlias=True)
        blur = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, H * 0.05)
        c.drawOval(skia.Rect((fx + 0.32) * H, 0.08 * H, (fx + 0.56) * H, 0.24 * H),
                   skia.Paint(AntiAlias=True, Color=skia.Color(200, 90, 80, 38), MaskFilter=blur))
        c.drawOval(skia.Rect(-0.5 * H, 0.0, -0.05 * H, 0.6 * H),
                   skia.Paint(AntiAlias=True, Color=skia.Color(40, 20, 30, 40), MaskFilter=blur))
        c.drawOval(skia.Rect((fx + 0.12) * H, 0.1 * H, (fx + 0.3) * H, 0.19 * H),
                   skia.Paint(AntiAlias=True, Color=skia.Color(60, 30, 20, 50), MaskFilter=blur))
        c.restore()
        self._eyes(c, H, face, fx)
        self._brows(c, H, face, fx)
        # nose (3/4: a single ink stroke + nostril)
        p = skia.Path()
        nx = (fx + 0.2 + 0.08 * turn) * H
        p.moveTo(nx - 0.02 * H, -0.04 * H)
        p.quadTo(nx + 0.09 * H, 0.12 * H, nx + 0.02 * H, 0.16 * H)
        p.lineTo(nx - 0.06 * H, 0.15 * H)
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=shade(self.skin, 0.55), Style=skia.Paint.kStroke_Style,
                                 StrokeWidth=max(1.4, H * 0.028), StrokeCap=skia.Paint.kRound_Cap))
        self._mouth(c, H, face, fx)
        self._hair(c, H, light, facing, back=False)
        c.restore()

    def _eyes(self, c, H, face, fx):
        blink = max(0.0, min(1.0, face.get("blink", 0.0)))
        wide = face.get("wide", 0.0)  # fear widening 0..1
        gx, gy = face.get("gaze", (0.3, 0.0))
        squint = face.get("squint", 0.0)
        for i, (ex, sz) in enumerate(((fx - 0.02, 0.85), (fx + 0.3, 1.0))):  # far eye smaller
            ew, eh = 0.11 * H * sz, (0.075 + 0.03 * wide - 0.03 * squint) * H
            ey = -0.06 * H
            cx = ex * H
            white = skia.Path()
            white.addOval(skia.Rect(cx - ew, ey - eh, cx + ew, ey + eh))
            c.save()
            c.clipPath(white, doAntiAlias=True)
            c.drawPaint(skia.Paint(Color=0xFFEDE6DA))
            ir = (0.058 + 0.0 * wide) * H * sz
            ix, iy = cx + gx * ew * 0.55, ey + gy * eh * 0.5
            sh = skia.GradientShader.MakeRadial((ix, iy + ir * 0.2), ir, [shade(self.iris, 1.35), self.iris, shade(self.iris, 0.45)],
                                                [0.0, 0.6, 1.0])
            c.drawCircle(ix, iy, ir, skia.Paint(AntiAlias=True, Shader=sh))
            c.drawCircle(ix, iy, ir, skia.Paint(AntiAlias=True, Color=0xFF0A0806, Style=skia.Paint.kStroke_Style,
                                                StrokeWidth=max(1.0, ir * 0.14)))
            pr = ir * (0.12 if face.get("pinprick") else (0.42 if wide < 0.5 else 0.28))
            c.drawCircle(ix, iy, pr, skia.Paint(AntiAlias=True, Color=0xFF050406))
            c.drawCircle(ix - ir * 0.35, iy - ir * 0.38, ir * 0.24, skia.Paint(AntiAlias=True, Color=0xE6FFFFFF))
            c.drawCircle(ix + ir * 0.32, iy + ir * 0.3, ir * 0.1, skia.Paint(AntiAlias=True, Color=0x99FFFFFF))
            # soft shadow cast by the upper lid onto the eyeball
            c.drawRect(skia.Rect(cx - ew * 1.2, ey - eh * 1.2, cx + ew * 1.2, ey - eh * 0.45),
                       skia.Paint(Color=skia.Color(60, 30, 20, 45)))
            # upper lid shadow + blink lid
            lid_y = ey - eh + 2 * eh * blink
            c.drawRect(skia.Rect(cx - ew * 1.2, ey - eh * 1.2, cx + ew * 1.2, lid_y),
                       skia.Paint(Color=shade(self.skin, 0.88)))
            c.drawRect(skia.Rect(cx - ew * 1.2, lid_y, cx + ew * 1.2, lid_y + eh * 0.22),
                       skia.Paint(Color=skia.Color(0, 0, 0, 50)))
            c.restore()
            # lash line (upper lid ink)
            p = skia.Path()
            p.moveTo(cx - ew * 1.05, ey + (lid_y - ey) * 0.3)
            p.quadTo(cx, lid_y - eh * 0.25 * (1 - blink), cx + ew * 1.08, ey + (lid_y - ey) * 0.5)
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style,
                                     StrokeWidth=max(1.6, H * (0.032 if self.d["female"] else 0.026)),
                                     StrokeCap=skia.Paint.kRound_Cap))
            # lid crease above the eye
            cr = skia.Path()
            cr.moveTo(cx - ew * 0.85, ey - eh * 1.35 - 0.01 * H)
            cr.quadTo(cx, ey - eh * 1.9 - 0.012 * H, cx + ew * 0.95, ey - eh * 1.3 - 0.01 * H)
            c.drawPath(cr, skia.Paint(AntiAlias=True, Color=shade(self.skin, 0.66), Style=skia.Paint.kStroke_Style,
                                      StrokeWidth=max(1.0, H * 0.012), StrokeCap=skia.Paint.kRound_Cap))
            if self.d["female"] and blink < 0.8:
                for k_ in range(3):
                    lx = cx + ew * (0.45 + 0.28 * k_)
                    ly = ey + (lid_y - ey) * 0.45 - eh * 0.1 * (2 - k_)
                    c.drawLine(lx, ly, lx + ew * 0.22, ly - eh * 0.32, skia.Paint(AntiAlias=True, Color=INK, StrokeWidth=max(1.2, H * 0.016),
                                                                               StrokeCap=skia.Paint.kRound_Cap))
            if blink < 0.6:  # lower lid line
                q = skia.Path()
                q.moveTo(cx - ew * 0.7, ey + eh * 0.95)
                q.quadTo(cx, ey + eh * 1.25, cx + ew * 0.8, ey + eh * 0.85)
                c.drawPath(q, skia.Paint(AntiAlias=True, Color=shade(self.skin, 0.62), Style=skia.Paint.kStroke_Style,
                                         StrokeWidth=max(1.0, H * 0.014)))

    def _brows(self, c, H, face, fx):
        expr = face.get("brow", "neutral")
        raise_ = face.get("brow_raise", 0.0)
        shapes = {  # (inner dy, outer dy) per brow, + = down
            "neutral": (0.0, 0.0), "fear": (-0.07, 0.02), "worry": (-0.05, 0.03), "angry": (0.05, -0.04),
            "suspicious": (0.03, -0.02), "shock": (-0.08, -0.06), "sad": (-0.06, 0.04), "blank": (0.0, 0.0),
        }
        di, do = shapes.get(expr, (0, 0))
        for k, (ex, sz) in enumerate(((fx - 0.02, 0.85), (fx + 0.3, 1.0))):
            by = -0.2 * H - raise_ * 0.05 * H
            inner = (ex + (0.08 if k == 0 else -0.08)) * H
            outer = (ex + (-0.13 if k == 0 else 0.14)) * H
            p = skia.Path()
            p.moveTo(outer, by + do * H)
            p.quadTo((inner + outer) / 2, by - 0.03 * H + (di + do) * H * 0.5, inner, by + di * H)
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=shade(self.hair, 0.8), Style=skia.Paint.kStroke_Style,
                                     StrokeWidth=max(2.0, H * 0.045 * sz), StrokeCap=skia.Paint.kRound_Cap))

    # Rhubarb mouth shapes: A (MBP closed) B (teeth, slight) C (E, open) D (AA wide) E (O round)
    # F (UW pucker) G (F/V) H (L tongue) X (rest)
    MOUTHS = {"X": (0.16, 0.012, 0.0), "A": (0.15, 0.006, 0.0), "B": (0.17, 0.035, 0.0),
              "C": (0.18, 0.06, 0.0), "D": (0.19, 0.1, 0.0), "E": (0.12, 0.08, 0.5),
              "F": (0.08, 0.05, 0.9), "G": (0.16, 0.03, 0.0), "H": (0.16, 0.07, 0.0)}

    def _mouth(self, c, H, face, fx):
        grin = face.get("grin", 0.0)
        if grin > 0:  # uncanny too-wide smile with teeth
            mx, my = (fx + 0.12) * H, 0.27 * H
            w = (0.2 + 0.16 * grin) * H
            p = skia.Path()
            p.moveTo(mx - w / 2, my - 0.05 * H * grin)
            p.quadTo(mx, my + 0.13 * H * grin, mx + w / 2, my - 0.07 * H * grin)
            p.quadTo(mx, my + 0.02 * H, mx - w / 2, my - 0.05 * H * grin)
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFEFE8DA))
            c.save(); c.clipPath(p, doAntiAlias=True)
            for k in range(-4, 5):
                c.drawLine(mx + k * w * 0.1, my - 0.1 * H, mx + k * w * 0.1, my + 0.15 * H,
                           skia.Paint(AntiAlias=True, Color=0x66000000, StrokeWidth=max(1.0, H * 0.008)))
            c.restore()
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.6, H * 0.024)))
            return
        shape = face.get("mouth", "X")
        w, h, round_ = self.MOUTHS.get(shape, self.MOUTHS["X"])
        smile = face.get("smile", 0.0)  # -1 frown .. 1 smile
        gasp = face.get("gasp", 0.0)
        h = max(h, gasp * 0.11)
        w *= H
        h *= H
        mx, my = (fx + 0.14) * H, 0.28 * H
        if h < 0.015 * H:
            p = skia.Path()
            p.moveTo(mx - w / 2, my - smile * 0.03 * H)
            p.quadTo(mx, my + smile * 0.04 * H, mx + w / 2, my - smile * 0.035 * H)
            c.drawPath(p, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style,
                                     StrokeWidth=max(1.6, H * 0.028), StrokeCap=skia.Paint.kRound_Cap))
            return
        if round_ > 0:
            w = w * (1 - 0.3 * round_)
        p = smooth_poly([(mx - w / 2, my - smile * 0.02 * H), (mx, my - h * 0.45), (mx + w / 2, my - smile * 0.025 * H),
                         (mx + w * 0.1, my + h * 0.6), (mx - w * 0.15, my + h * 0.55)])
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFF2A0F12))
        c.save()
        c.clipPath(p, doAntiAlias=True)
        if shape in ("B", "C", "D", "G", "H"):
            c.drawRect(skia.Rect(mx - w, my - h * 0.6, mx + w, my - h * 0.2), skia.Paint(Color=0xFFE9E2D6))
        if shape in ("C", "D", "H"):
            c.drawOval(skia.Rect(mx - w * 0.3, my + h * 0.05, mx + w * 0.35, my + h * 0.8), skia.Paint(Color=0xFF9A3B40))
        c.restore()
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style,
                                 StrokeWidth=max(1.4, H * 0.024), StrokeJoin=skia.Paint.kRound_Join))
        if self.d["female"]:
            q = skia.Path()
            q.moveTo(mx - w * 0.35, my + h * 0.62 + 0.02 * H)
            q.quadTo(mx, my + h * 0.7 + 0.045 * H, mx + w * 0.3, my + h * 0.62 + 0.02 * H)
            c.drawPath(q, skia.Paint(AntiAlias=True, Color=self.lips, Style=skia.Paint.kStroke_Style,
                                     StrokeWidth=max(1.4, H * 0.03), StrokeCap=skia.Paint.kRound_Cap))

    def _hair(self, c, H, light, facing, back):
        st = self.d["hair_style"]
        P = lambda pts: smooth_poly([(x * H, y * H) for x, y in pts])
        if back:
            if st in ("long", "ponytail"):
                pts = [(-0.5, -0.3), (-0.2, -0.62), (0.3, -0.55), (0.2, 0.0), (-0.1, 0.9), (-0.55, 1.05), (-0.62, 0.3)] \
                    if st == "long" else [(-0.4, -0.45), (-0.62, -0.25), (-0.95, 0.35), (-0.78, 0.55), (-0.5, 0.0)]
                fill_part(c, P(pts), shade(self.hair, 0.8), light, H, facing=facing)
            return
        if st == "bald":
            return
        shapes = {
            "short": [(-0.5, -0.12), (-0.48, -0.5), (-0.1, -0.7), (0.35, -0.62), (0.52, -0.34), (0.4, -0.3),
                      (0.1, -0.42), (-0.2, -0.32), (-0.34, -0.1)],
            "buzz": [(-0.47, -0.16), (-0.42, -0.5), (0.0, -0.64), (0.38, -0.54), (0.48, -0.3), (0.1, -0.4),
                     (-0.3, -0.3)],
            "messy": [(-0.52, -0.05), (-0.58, -0.48), (-0.25, -0.78), (0.15, -0.74), (0.45, -0.62), (0.58, -0.3),
                      (0.42, -0.36), (0.3, -0.26), (0.12, -0.4), (-0.12, -0.3), (-0.3, -0.36), (-0.36, -0.02)],
            "long": [(-0.52, 0.3), (-0.56, -0.4), (-0.15, -0.72), (0.32, -0.64), (0.55, -0.3), (0.5, -0.05),
                     (0.3, -0.4), (0.0, -0.45), (-0.3, -0.25), (-0.36, 0.3)],
            "ponytail": [(-0.5, -0.1), (-0.5, -0.5), (-0.1, -0.7), (0.35, -0.62), (0.54, -0.3), (0.4, -0.34),
                         (0.05, -0.44), (-0.3, -0.3), (-0.36, -0.05)],
            "bun": [(-0.5, -0.1), (-0.5, -0.5), (-0.1, -0.68), (0.35, -0.6), (0.54, -0.3), (0.4, -0.34),
                    (0.05, -0.44), (-0.3, -0.3), (-0.36, -0.05)],
            "cap": [(-0.52, -0.22), (-0.44, -0.6), (0.05, -0.72), (0.42, -0.56), (0.5, -0.3), (0.95, -0.26),
                    (0.9, -0.2), (0.3, -0.22), (-0.2, -0.2)],
        }
        pts = shapes.get(st, shapes["short"])
        color = col(self.d["cap"]) if st == "cap" and self.d.get("cap") else self.hair
        fill_part(c, P(pts), color, light, H, facing=facing)
        if st == "bun":
            fill_part(c, P([(-0.35, -0.6), (-0.3, -0.85), (0.0, -0.92), (0.12, -0.72), (-0.05, -0.6)]),
                      self.hair, light, H, facing=facing)
        if st not in ("cap", "bald"):
            hp = P(pts)
            c.save(); c.clipPath(hp, doAntiAlias=True)
            band = skia.Path(); band.moveTo(-0.6 * H, -0.42 * H); band.quadTo(0.0, -0.66 * H, 0.6 * H, -0.5 * H)
            c.drawPath(band, skia.Paint(AntiAlias=True, Color=shade(color, 1.45), Style=skia.Paint.kStroke_Style,
                                        StrokeWidth=H * 0.05, StrokeCap=skia.Paint.kRound_Cap,
                                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, H * 0.015)))
            c.restore()
        # a couple of strand lines for hand-drawn texture
        if st not in ("buzz", "cap"):
            ink = skia.Paint(AntiAlias=True, Color=shade(self.hair, 0.55), Style=skia.Paint.kStroke_Style,
                             StrokeWidth=max(1.0, H * 0.018), StrokeCap=skia.Paint.kRound_Cap)
            for a, b, cc in (((-0.1, -0.62), (0.15, -0.5), (0.3, -0.42)), ((-0.32, -0.45), (-0.2, -0.35), (-0.1, -0.33))):
                p = skia.Path(); p.moveTo(a[0] * H, a[1] * H); p.quadTo(b[0] * H, b[1] * H, cc[0] * H, cc[1] * H)
                c.drawPath(p, ink)

    # ------------------------------------------------------------ props
    def _phone(self, c, j, H, mode):
        hand = j["near_hand"]
        w, h = H * 0.3, H * 0.55
        r = skia.RRect.MakeRectXY(skia.Rect(hand[0] - w * 0.2, hand[1] - h * 0.9, hand[0] + w * 0.8, hand[1] + h * 0.1),
                                  H * 0.05, H * 0.05)
        c.drawRRect(r, skia.Paint(AntiAlias=True, Color=0xFF141418))
        c.drawRRect(r, skia.Paint(AntiAlias=True, Color=INK, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, H * 0.03)))
        if mode == "lit":
            rr = skia.RRect.MakeRectXY(skia.Rect(hand[0] - w * 0.12, hand[1] - h * 0.84, hand[0] + w * 0.72, hand[1] + h * 0.04),
                                       H * 0.03, H * 0.03)
            c.drawRRect(rr, skia.Paint(AntiAlias=True, Color=0xFFBFD6FF))

    def _flashlight(self, c, j, H):
        w, hnd = j["near_wrist"], j["near_hand"]
        body = capsule(w, add(hnd, ((hnd[0] - w[0]) * 0.6, (hnd[1] - w[1]) * 0.6)), H * 0.08, H * 0.1)
        fill_part(c, body, 0xFF2B2B30, None, H)
