"""Build more data fields for the "every country" Shorts (assets/geo/sat/). Needs the work files of build_sat.py (env S) and caps/near from the capital calculation (env W).
usage: python3 engine_atlas/build_levels.py high|shelf|near
  high.png : sea level at which a place floods, in steps of 36 m (only water connected to the sea), 0 = sea today, up to 8,850 m
  shelf.png: depth of the sea in metres, 255 = land or deeper than 200 m
  near.png : number of the nearest capital (great circle; caps.json order + 1), 0 = sea
"""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image
from scipy import ndimage as nd

S, WK = os.environ["S"], os.environ.get("W", "")
Image.MAX_IMAGE_PIXELS = None
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "geo", "sat")
Y = float(np.log(np.tan(np.pi / 4 + np.radians(82) / 2)))


def grid(w):
    h = int(round(w * Y / np.pi))
    y = Y - (np.arange(h) + .5) * 2 * Y / h
    la = np.degrees(2 * np.arctan(np.exp(y)) - np.pi / 2)
    sea = np.load(S + "/sea.npy")[np.clip((90 - la) / .05, 0, 3599).astype(int)][:, ((np.arange(w) + .5) / w * 7200).astype(int)]
    M = np.load(S + "/elev_z6.npy", mmap_mode="r")
    n = M.shape[0]
    yy = ((1 - np.log(np.tan(np.pi / 4 + np.radians(la) / 2)) / np.pi) / 2 * n).astype(int)
    f = n // w
    return h, la, sea, M[yy][:, f // 2::f]


def level(v):
    m = (E <= v * 36) | sea
    lab, k = nd.label(m, np.ones((3, 3)))
    ok = np.zeros(k + 1, bool)
    ok[np.unique(lab[sea])] = True
    ok[0] = False
    return v, np.packbits(ok[lab])


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "high":
        h, la, sea, E = grid(2048)
        F = np.full(E.shape, 255, np.uint8)
        with Pool(4) as p:
            res = p.map(level, range(1, 247), chunksize=4)
        for v, b in sorted(res, key=lambda q: -q[0]):
            F[np.unpackbits(b)[:F.size].reshape(F.shape).astype(bool)] = v
        big = grid(8192)
        up = np.asarray(Image.fromarray(F).resize((8192, big[0]), Image.NEAREST))
        own = np.clip(np.ceil(big[3] / 36.0), 1, 246).astype(np.uint8)
        out = np.where(big[2], 0, np.maximum(own, np.where(up == 255, 0, np.where(up > own + 12, up, 0)))).astype(np.uint8)
        ph = np.asarray(Image.open(OUT + "/earth.jpg").resize(out.shape[::-1], Image.BILINEAR)).astype(np.int16)
        out[(out == 0) & (ph[..., 2] - ph[..., 0] < 38) & (ph.sum(2) < 560) & (ph.sum(2) > 90)] = 1   # muddy sea that looks like land
        Image.fromarray(out).save(OUT + "/high.png")
    elif what == "shelf":
        h, la, sea, E = grid(8192)
        d = np.where(sea & (E > -200) & (np.abs(la)[:, None] < 81), np.clip(-E, 1, 200), 255).astype(np.uint8)
        Image.fromarray(d).save(OUT + "/shelf.png")
    else:
        from scipy.spatial import cKDTree
        caps = json.load(open(WK + "/caps.json"))
        h, la, sea, E = grid(4096)
        ids = np.load(S + "/ids.npy")[np.clip((90 - la) / .05, 0, 3599).astype(int)][:, ((np.arange(4096) + .5) / 4096 * 7200).astype(int)]
        v = lambda lo, l: np.stack([np.cos(l) * np.cos(lo), np.cos(l) * np.sin(lo), np.sin(l)], -1)  # noqa: E731
        t = cKDTree(v(np.radians([c[2] for c in caps]), np.radians([c[3] for c in caps])))
        j, i = np.nonzero((ids > 0) & (la[:, None] > -60))
        d, q = t.query(v(np.radians((i + .5) / 4096 * 360 - 180), np.radians(la[j])), workers=3)
        N, D = np.zeros(ids.shape, np.uint8), np.full(ids.shape, 255, np.uint8)
        N[j, i], D[j, i] = q + 1, np.clip(2 * 6371 * np.arcsin(d / 2) / 20, 1, 254)
        Image.fromarray(N).save(OUT + "/near.png")
