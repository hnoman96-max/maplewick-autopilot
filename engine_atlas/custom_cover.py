"""Purpose-built 1080x1920 Short cover from a scene spec (not a video frame).

usage (from repo root): python3 engine_atlas/custom_cover.py <cover_spec.py>
The spec file defines SLUG, SPEC (scenes.render_spec dict), TEXT (lines), RED (index of highlighted line),
and optionally RING = (lon, lat, radius_px), DOTS = [(lon, lat, radius_px, color)] and BOLD = list of (lon, lat) polygon to fill bright with an outline.
"""
import importlib.util
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "engine_atlas"), os.path.join(ROOT, "engine2d")]
os.environ["ATLAS_COVER_CLEAN"] = "1"
import skia  # noqa: E402
from maps import C, draw_space  # noqa: E402
from scenes import _cam, render_spec  # noqa: E402


def main(path):
    sp = importlib.util.spec_from_file_location("cv", path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    s = skia.Surface(1080, 1920)
    c = s.getCanvas()
    draw_space(c, 0)
    render_spec(c, m.SPEC, 5.0, 5.0, 0)
    cam = _cam(m.SPEC, 5.0, 5.0)
    if getattr(m, "BOLD", None):
        p = skia.Path()
        for i, (lo, la) in enumerate(m.BOLD):
            (x, y), _ = cam.point(lo, la)
            (p.moveTo if i == 0 else p.lineTo)(x, y)
        p.close()
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=C("#ffd400")))
        c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color=C("#1a1a1a")))
    for (lo, la, r, col) in getattr(m, "DOTS", []):
        (x, y), _ = cam.point(lo, la)
        c.drawCircle(x, y, r + 6, skia.Paint(AntiAlias=True, Color=C("#ffffff")))
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(col)))
    if getattr(m, "RING", None):
        lo, la, r = m.RING
        (x, y), _ = cam.point(lo, la)
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14, Color=C("#ff3b3b")))
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, 760)], [0xE0000000, 0x00000000])
    c.drawRect(skia.Rect(0, 0, 1080, 760), skia.Paint(Shader=sh))
    tf = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf")
    y = 250
    for i, line in enumerate(m.TEXT):
        f = skia.Font(tf, 138)
        w = f.measureText(line)
        if w > 980:
            f = skia.Font(tf, 138 * 980 / w)
            w = f.measureText(line)
        x = (1080 - w) / 2
        c.drawString(line, x, y, f, skia.Paint(AntiAlias=True, Color=0xFF000000, Style=skia.Paint.kStroke_Style,
                                               StrokeWidth=22, StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(line, x, y, f, skia.Paint(AntiAlias=True, Color=C("#ffd166") if i == m.RED else 0xFFFFFFFF))
        y += 150
    out = os.path.join(ROOT, "output", f"{m.SLUG}_thumb.png")
    s.makeImageSnapshot().save(out)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
