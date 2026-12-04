"""2D overlays drawn on rendered frames: animated subtitles, coin counters, banners."""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = ["/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
         "/usr/share/fonts/opentype/inter/Inter-Black.otf",
         "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf",
         "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
_FC = {}


def font(size):
    if size not in _FC:
        for p in FONTS:
            if os.path.exists(p):
                _FC[size] = ImageFont.truetype(p, size)
                break
        else:
            _FC[size] = ImageFont.load_default()
    return _FC[size]


def load_frame(path, W, H):
    im = Image.open(path).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    return im


def dip(img, k):
    black = Image.new("RGB", img.size, (0, 0, 0))
    return Image.blend(black, img, 0.35 + 0.65 * k)


def ease_out_back(t):
    t = max(0.0, min(1.0, t))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


class Overlay:
    def __init__(self, W, H):
        self.W, self.H = W, H

    # ---------------------------------------------------------- subtitles
    def groups(self, words):
        gs, cur = [], []
        for w in words:
            cur.append(w)
            end = w[0].endswith((".", "?", "!", ","))
            if len(cur) >= 3 or end:
                gs.append(cur)
                cur = []
        if cur:
            gs.append(cur)
        return gs

    def subtitle(self, img, words, t, speaker=None, y_frac=0.705):
        if not words:
            return
        gs = self.groups(words)
        g = None
        for grp in gs:
            if grp[0][1] - 0.05 <= t <= grp[-1][2] + 0.25:
                g = grp
        if g is None:
            return
        d = ImageDraw.Draw(img)
        size = 82
        f = font(size)
        space = d.textlength(" ", font=f) * 1.5 + 14
        items = [(w[0].upper().strip('"'), w[1], w[2]) for w in g]
        widths = [d.textlength(s, font=f) for s, _, _ in items]
        total = sum(widths) + space * (len(items) - 1)
        lines = [items]
        if total > self.W - 140:
            k = max(1, len(items) // 2)
            lines = [items[:k], items[k:]]
        y = int(self.H * y_frac) - (len(lines) - 1) * 50
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for line in lines:
            lw = sum(d.textlength(s, font=f) for s, _, _ in line) + space * (len(line) - 1)
            x = (self.W - lw) / 2
            for s, t0, t1 in line:
                if t < t0 - 0.04:
                    x += d.textlength(s, font=f) + space
                    continue
                pop = ease_out_back((t - t0 + 0.04) / 0.16)
                sz = max(10, int(size * (0.6 + 0.4 * pop)))
                fs = font(sz)
                active = t0 <= t < t1 or (s == items[-1][0] and t0 <= t)
                col = (255, 214, 10) if active else (255, 255, 255)
                if speaker and not active:
                    col = (255, 240, 200)
                ww = d.textlength(s, font=f)
                sw = d.textlength(s, font=fs)
                xx = x + (ww - sw) / 2
                yy = y + (size - sz) * 0.6
                ld.text((xx + 4, yy + 7), s, font=fs, fill=(0, 0, 0, 120))
                ld.text((xx, yy), s, font=fs, fill=col, stroke_width=9, stroke_fill=(12, 12, 18))
                x += ww + space
            y += 100
        img.paste(layer, (0, 0), layer)

    # ---------------------------------------------------------- counters
    def icon(self, ld, kind, cx, cy, r):
        if kind == "heart":
            c = (240, 70, 100, 255)
            ld.ellipse([cx - r, cy - r * 0.75, cx + 0.05 * r, cy + 0.25 * r], fill=c)
            ld.ellipse([cx - 0.05 * r, cy - r * 0.75, cx + r, cy + 0.25 * r], fill=c)
            ld.polygon([(cx - r * 0.97, cy - r * 0.15), (cx + r * 0.97, cy - r * 0.15), (cx, cy + r)], fill=c)
        elif kind == "clock":
            ld.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 244, 255, 255), outline=(60, 110, 230, 255), width=5)
            ld.line([(cx, cy), (cx, cy - r * 0.6)], fill=(30, 30, 40, 255), width=4)
            ld.line([(cx, cy), (cx + r * 0.45, cy)], fill=(30, 30, 40, 255), width=4)
        elif kind == "star":
            pts = []
            for k in range(10):
                a = -math.pi / 2 + k * math.pi / 5
                rr = r if k % 2 == 0 else r * 0.45
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
            ld.polygon(pts, fill=(255, 210, 40, 255), outline=(180, 120, 0, 255))
        elif kind == "people":
            c = (90, 200, 255, 255)
            ld.ellipse([cx - r * 0.35, cy - r, cx + r * 0.35, cy - r * 0.3], fill=c)
            ld.rounded_rectangle([cx - r * 0.75, cy - r * 0.2, cx + r * 0.75, cy + r], radius=r * 0.4, fill=c)
        else:
            ld.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 196, 0, 255), outline=(170, 110, 0, 255), width=4)
            ld.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], outline=(200, 140, 0, 255),
                       width=3)

    def counter(self, img, x, y, value, bump=0.0, icon="coin"):
        d = ImageDraw.Draw(img)
        s = 1.0 + 0.35 * bump
        f = font(int(46 * s))
        txt = f"{value:,}" if isinstance(value, (int, float)) else str(value)
        tw = d.textlength(txt, font=f)
        r = 24 * s
        pad = 16 * s
        w = r * 2 + 12 * s + tw + pad * 2
        h = 64 * s
        x0, y0 = x - w / 2, y - h - 18
        if y0 < 90 or x < 0 or x > self.W:
            return
        x0 = max(12, min(self.W - w - 12, x0))  # keep the badge fully on screen
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h / 2, fill=(15, 18, 28, 190),
                             outline=(255, 205, 60, 230), width=4)
        cx, cy = x0 + pad + r, y0 + h / 2
        self.icon(ld, icon, cx, cy, r)
        ld.text((cx + r + 12 * s, cy - f.size * 0.62), txt, font=f, fill=(255, 255, 255, 255))
        img.paste(layer, (0, 0), layer)

    # ---------------------------------------------------------- banners
    def banner(self, img, text, t):
        d = ImageDraw.Draw(img)
        size = 92
        f = font(size)
        words, lines, cur = text.split(), [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if d.textlength(test, font=f) <= self.W - 120:
                cur = test
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
        k = ease_out_back(t / 0.35)
        y = 190 - (1 - min(1, k)) * 60
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for line in lines:
            tw = d.textlength(line, font=f)
            x = (self.W - tw) / 2
            ld.text((x + 5, y + 9), line, font=f, fill=(0, 0, 0, 130))
            ld.text((x, y), line, font=f, fill=(255, 214, 10, 255), stroke_width=11, stroke_fill=(12, 12, 18, 255))
            y += 110
        a = min(1.0, t / 0.15)
        if a < 1:
            layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
        img.paste(layer, (0, 0), layer)

    # ---------------------------------------------------------- thriller style
    def subtitle_thriller(self, img, words, t, y_frac=0.72):
        """Quiet, cinematic captions: white, 2-3 words, the spoken word in red, a soft fade instead of a pop."""
        if not words:
            return
        gs = self.groups(words)
        g = None
        for grp in gs:
            if grp[0][1] - 0.05 <= t <= grp[-1][2] + 0.2:
                g = grp
        if g is None:
            return
        d = ImageDraw.Draw(img)
        size = 76
        f = font(size)
        space = d.textlength(" ", font=f) + 18
        items = [(w[0].upper().strip('"'), w[1], w[2]) for w in g]
        lines = [items]
        total = sum(d.textlength(s, font=f) for s, _, _ in items) + space * (len(items) - 1)
        if total > self.W - 160:
            k = max(1, len(items) // 2)
            lines = [items[:k], items[k:]]
        y = int(self.H * y_frac) - (len(lines) - 1) * 46
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for line in lines:
            lw = sum(d.textlength(s, font=f) for s, _, _ in line) + space * (len(line) - 1)
            x = (self.W - lw) / 2
            for s, t0, t1 in line:
                ww = d.textlength(s, font=f)
                if t < t0 - 0.04:
                    x += ww + space
                    continue
                a = int(255 * min(1.0, (t - t0 + 0.04) / 0.12))
                active = t0 <= t < t1 or (s == items[-1][0] and t0 <= t)
                col = (255, 64, 64, a) if active else (245, 245, 245, a)
                dy = (1 - a / 255) * 10
                ld.text((x + 3, y + 5 + dy), s, font=f, fill=(0, 0, 0, int(a * 0.55)))
                ld.text((x, y + dy), s, font=f, fill=col, stroke_width=6, stroke_fill=(8, 8, 12, a))
                x += ww + space
            y += 92
        img.paste(layer, (0, 0), layer)

    def card(self, img, text, sub, t, dur):
        """Time stamp card ("NIGHT 3 / 3:07 AM") typed on at the top of the frame, then faded away."""
        if t < 0 or t > dur:
            return
        a = min(1.0, t / 0.2, (dur - t) / 0.35)
        if a <= 0:
            return
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        n = max(0, min(len(text), int(t / 0.06)))
        shown = text[:n]
        f = font(96)
        spacing = 10
        tw = sum(ld.textlength(ch, font=f) + spacing for ch in shown) - spacing if shown else 0
        x = (self.W - tw) / 2
        y = 210
        for ch in shown:
            ld.text((x + 4, y + 6), ch, font=f, fill=(0, 0, 0, int(140 * a)))
            ld.text((x, y), ch, font=f, fill=(250, 250, 250, int(255 * a)), stroke_width=5, stroke_fill=(5, 5, 8, int(255 * a)))
            x += ld.textlength(ch, font=f) + spacing
        if n < len(text) or (int(t * 2.5) % 2 == 0):
            ld.rectangle([x + 6, y + 14, x + 18, y + 100], fill=(255, 64, 64, int(255 * a)))
        if sub and t > len(text) * 0.06 + 0.1:
            fs = font(56)
            sw = ld.textlength(sub, font=fs)
            sa = min(1.0, (t - len(text) * 0.06 - 0.1) / 0.25) * a
            ld.text(((self.W - sw) / 2, y + 120), sub, font=fs, fill=(255, 64, 64, int(255 * sa)),
                    stroke_width=4, stroke_fill=(5, 5, 8, int(255 * sa)))
        img.paste(layer, (0, 0), layer)
