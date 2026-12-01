"""Generate face texture PNGs (transparent) for every expression, drawn once and cached."""
import os

from PIL import Image, ImageDraw

EXPRS = ["neutral", "happy", "sad", "shocked", "angry", "smirk", "talk", "blink", "laugh",
         "blink_happy", "blink_sad", "blink_angry", "blink_smirk"]
S = 512


def draw(expr):
    closed = expr.startswith("blink")
    if closed:  # a blink keeps the expression's brows and mouth, only the lids close
        expr = expr[6:] if expr.startswith("blink_") else "neutral"
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ink = (25, 22, 30, 255)
    white = (255, 255, 255, 255)
    ey = 200
    ex = 120
    # eyes
    for sx in (-1, 1):
        cx = S // 2 + sx * ex
        if closed:
            d.arc([cx - 40, ey - 40, cx + 40, ey + 20], 20, 160, fill=ink, width=14)
        elif expr == "laugh":
            d.arc([cx - 46, ey - 30, cx + 46, ey + 40], 200, 340, fill=ink, width=16)
        elif expr == "shocked":
            d.ellipse([cx - 52, ey - 60, cx + 52, ey + 60], fill=white, outline=ink, width=12)
            d.ellipse([cx - 22, ey - 22, cx + 22, ey + 22], fill=ink)
        else:
            h = 58 if expr != "sad" else 50
            d.rounded_rectangle([cx - 30, ey - h, cx + 30, ey + h], radius=30, fill=ink)
            d.ellipse([cx - 16, ey - h + 12, cx + 2, ey - h + 32], fill=white)  # highlight
    # brows
    if expr == "angry":
        for sx in (-1, 1):
            cx = S // 2 + sx * ex
            d.line([(cx - 55 * sx, ey - 60), (cx + 45 * sx, ey - 102)], fill=ink, width=18)
    elif expr == "sad":
        for sx in (-1, 1):
            cx = S // 2 + sx * ex
            d.line([(cx - 45 * sx, ey - 105), (cx + 50 * sx, ey - 75)], fill=ink, width=14)
    elif expr == "shocked":
        for sx in (-1, 1):
            cx = S // 2 + sx * ex
            d.arc([cx - 55, ey - 125, cx + 55, ey - 65], 200, 340, fill=ink, width=14)
    elif expr == "smirk":
        cx = S // 2 + ex
        d.line([(cx - 50, ey - 95), (cx + 50, ey - 80)], fill=ink, width=14)
    # mouth
    my = 365
    if expr == "happy":
        d.chord([S // 2 - 95, my - 70, S // 2 + 95, my + 70], 0, 180, fill=ink)
        d.chord([S // 2 - 55, my + 15, S // 2 + 55, my + 68], 0, 180, fill=(220, 80, 90, 255))
    elif expr == "laugh":
        d.chord([S // 2 - 110, my - 80, S // 2 + 110, my + 90], 0, 180, fill=ink)
        d.chord([S // 2 - 65, my + 20, S // 2 + 65, my + 88], 0, 180, fill=(220, 80, 90, 255))
    elif expr == "sad":
        d.arc([S // 2 - 80, my - 5, S // 2 + 80, my + 95], 200, 340, fill=ink, width=16)
        d.ellipse([S // 2 + ex - 14, ey + 75, S // 2 + ex + 14, ey + 120], fill=(110, 180, 255, 230))
    elif expr == "shocked":
        d.ellipse([S // 2 - 42, my - 40, S // 2 + 42, my + 60], fill=ink)
    elif expr == "angry":
        d.arc([S // 2 - 80, my, S // 2 + 80, my + 90], 200, 340, fill=ink, width=18)
    elif expr == "smirk":
        d.arc([S // 2 - 40, my - 70, S // 2 + 110, my + 30], 20, 140, fill=ink, width=16)
    elif expr == "talk":
        d.ellipse([S // 2 - 60, my - 35, S // 2 + 60, my + 55], fill=ink)
        d.chord([S // 2 - 38, my + 10, S // 2 + 38, my + 52], 0, 180, fill=(220, 80, 90, 255))
    else:  # neutral
        d.line([(S // 2 - 60, my + 10), (S // 2 + 60, my + 10)], fill=ink, width=16)
    return im


def ensure(dirpath):
    os.makedirs(dirpath, exist_ok=True)
    out = {}
    for e in EXPRS:
        p = os.path.join(dirpath, f"face_{e}.png")
        if not os.path.exists(p):
            draw(e).save(p)
        out[e] = p
    return out


if __name__ == "__main__":
    import sys
    ensure(sys.argv[1] if len(sys.argv) > 1 else "faces")
