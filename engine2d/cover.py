"""Shorts cover: a real frame from the finished video + 2-3 bold words (one in red)."""
import json
import os
import subprocess
import sys

import numpy as np
import skia

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(slug):
    meta = json.load(open(os.path.join(ROOT, "stories2d", slug, "meta.json")))
    cv = meta["cover"]
    if cv.get("clean"):
        os.environ["ATLAS_COVER_CLEAN"] = "1"
    # render the cover frame straight from the scene (no burned-in captions)
    sys.path.insert(0, os.path.join(ROOT, "engine2d"))
    from produce import load_story, render_frame, shot_spans, FPS
    story = load_story(os.path.join(ROOT, "stories2d", slug, "story.py"))
    tl = json.load(open(os.path.join(ROOT, "work2d", slug, "timeline.json")))
    t = tl["lines"][cv["line"]]["start"] + cv["off"] if "line" in cv else cv["t"]
    arr = render_frame(story, tl, shot_spans(story, tl, tl["total"]), int(t * FPS), with_captions=False).copy()
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)
    s = skia.Surface(1080, 1920)
    c = s.getCanvas()
    c.drawImage(img, 0, 0)
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, 760)], [0xE0000000, 0x00000000])
    c.drawRect(skia.Rect(0, 0, 1080, 760), skia.Paint(Shader=sh))
    tf = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf") or skia.Typeface("Inter")
    y = 250
    for i, line in enumerate(cv["text"]):
        f = skia.Font(tf, 138)
        w = f.measureText(line)
        if w > 980:
            f = skia.Font(tf, 138 * 980 / w); w = f.measureText(line)
        x = (1080 - w) / 2
        c.drawString(line, x, y, f, skia.Paint(AntiAlias=True, Color=0xFF000000, Style=skia.Paint.kStroke_Style, StrokeWidth=22,
                                               StrokeJoin=skia.Paint.kRound_Join))
        hc = cv.get("hl_color", "#ff3b3b").lstrip("#")
        hcol = skia.Color(int(hc[0:2], 16), int(hc[2:4], 16), int(hc[4:6], 16))
        c.drawString(line, x, y, f, skia.Paint(AntiAlias=True, Color=hcol if i == cv.get("red") else 0xFFFFFFFF))
        y += 150
    out = os.path.join(ROOT, "output", f"{slug}_thumb.png")
    s.makeImageSnapshot().save(out)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
