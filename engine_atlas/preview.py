"""Contact sheet of a story before rendering. usage: python3 engine_atlas/preview.py <out.png> <id> ... (three frames per line: start, middle, end; HOOK line first)"""
import glob
import os
import sys
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path[:0] = ["engine2d", "engine_atlas"]
WD, HT = 240, 427


def frame(a):
    import skia
    from PIL import Image
    from produce import load_story
    from scenes import render_spec
    i, k, f = a
    txt, sp = load_story(glob.glob(f"stories_atlas/{i}-*/story.py")[0]).S[k]
    T = len(txt) / 15.5
    sf = skia.Surface(1080, 1920)
    render_spec(sf.getCanvas(), sp, T * f, T)
    return Image.fromarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((WD, HT))


if __name__ == "__main__":
    from PIL import Image
    from produce import load_story
    jobs, n = [], 9
    for i in sys.argv[2:]:
        m = len(load_story(glob.glob(f"stories_atlas/{i}-*/story.py")[0]).S)
        js = [(i, k, f) for k in range(m) for f in ((0.0, .5, .96) if k == 0 else (.12, .55, .96))]
        jobs += js + [None] * (-len(js) % n)
    with Pool(4) as p:
        r = p.map(frame, [j for j in jobs if j], chunksize=1)
    M = Image.new("RGB", (WD * n, HT * (len(jobs) // n)))
    it = iter(r)
    for q, j in enumerate(jobs):
        if j:
            M.paste(next(it), (q % n * WD, q // n * HT))
    M.save(sys.argv[1])
