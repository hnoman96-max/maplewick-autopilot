"""1280x720 thumbnail for a landscape (long-form) Atlas video, rendered from a scene frame without captions.

usage: ATLAS_LANDSCAPE=1 python3 engine_atlas/thumb_wide.py <slug>
meta.json "cover": {"line": i, "off": s, "text": [...], "red": k, "hl_color": "#ffd166", "clean": true}
Text sits on the left over a dark gradient; the map subject stays on the right (scenes put it at 0.62 W).
"""
import json
import os
import sys

os.environ.setdefault("ATLAS_LANDSCAPE", "1")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "engine2d"), os.path.join(ROOT, "engine_atlas")]
import skia  # noqa: E402


def main(slug):
    meta = json.load(open(os.path.join(ROOT, "stories2d", slug, "meta.json"), encoding="utf-8"))
    cv = meta["cover"]
    if cv.get("clean"):
        os.environ["ATLAS_COVER_CLEAN"] = "1"
    from produce import load_story, render_frame, shot_spans, FPS
    story = load_story(os.path.join(ROOT, "stories2d", slug, "story.py"))
    tl = json.load(open(os.path.join(ROOT, "work2d", slug, "timeline.json")))
    t = tl["lines"][cv["line"]]["start"] + cv["off"]
    arr = render_frame(story, tl, shot_spans(story, tl, tl["total"]), int(t * FPS), with_captions=False).copy()
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)
    s = skia.Surface(1280, 720)
    c = s.getCanvas()
    c.drawImageRect(img, skia.Rect(0, 0, 1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear))
    sh = skia.GradientShader.MakeLinear([(0, 0), (760, 0)], [0xF0000000, 0x00000000])
    c.drawRect(skia.Rect(0, 0, 760, 720), skia.Paint(Shader=sh))
    tf = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf") or skia.Typeface("Inter")
    lines = cv["text"]
    size = 112 if len(lines) <= 2 else 92
    y = 360 - (len(lines) * size * 1.08) / 2 + size * 0.85
    hc = cv.get("hl_color", "#ffd166").lstrip("#")
    hcol = skia.Color(int(hc[0:2], 16), int(hc[2:4], 16), int(hc[4:6], 16))
    for i, line in enumerate(lines):
        f = skia.Font(tf, size)
        w = f.measureText(line)
        if w > 640:
            f = skia.Font(tf, size * 640 / w)
        c.drawString(line, 56, y, f, skia.Paint(AntiAlias=True, Color=0xFF000000, Style=skia.Paint.kStroke_Style,
                                                StrokeWidth=16, StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(line, 56, y, f, skia.Paint(AntiAlias=True, Color=hcol if i == cv.get("red") else 0xFFFFFFFF))
        y += size * 1.08
    out = os.path.join(ROOT, "output", f"{slug}_thumb.png")
    s.makeImageSnapshot().save(out)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
