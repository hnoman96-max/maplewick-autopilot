"""Find label pills that would sit under the captions, behind the headline or off the edge. Run before rendering.

usage: python3 engine_atlas/label_check.py 088 089 ...   (exit code 1 if anything is found)
"""
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.join(HERE, ".."))
sys.path[:0] = ["engine2d", "engine_atlas"]
from flat import FlatCam, lerp_flat  # noqa: E402
from maps import W, font  # noqa: E402
from produce import load_story  # noqa: E402
from scenes import _cam, ease  # noqa: E402

bad = 0
for n in sys.argv[1:]:
    f = glob.glob(f"stories_atlas/{n}-*/story.py")[0]
    for i, (txt, sp) in enumerate(load_story(f).S):
        T = max(1.5, len(txt) / 15)
        top = 0
        for kind, _s, _at, _c in sp.get("text", []):
            top += {"big": 181, "sub": 102, "title": 137, "pill": 129}[kind]
        for lo, la, s, at, *_ in sp.get("labels", []):
            hw, hit = font(56, "Black").measureText(s) / 2 + 34, set()
            for k in range(8):
                t = at + (T - at) * k / 7
                if "flat" in sp:
                    fl = sp["flat"]
                    cs = fl["cam"] if isinstance(fl["cam"], list) else [fl["cam"]] * 2
                    a, b = (FlatCam(*c, proj=fl.get("proj", "merc")) for c in cs)
                    cam = lerp_flat(a, b, ease(min(1, t / max(0.01, fl.get("move", T)))))
                    cam.scale *= 1 + 0.015 * min(t, 12)
                else:
                    cam = _cam(sp, t, T)
                (x, y), _ = cam.point(lo, la)
                y -= 30  # pill baseline; it covers about y-59 .. y+24
                if y + 24 > 1490 and y - 59 < 1610:
                    hit.add("under captions")
                if top and y - 59 < 250 + top:
                    hit.add("behind headline")
                if x - hw < 0 or x + hw > W:
                    hit.add("off the edge")
            if hit:
                bad = 1
                print(n, "line", i, repr(s), sorted(hit))
print("labels clear" if not bad else "fix the labels above")
sys.exit(bad)
