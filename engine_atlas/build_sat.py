"""Build assets/geo/sat/: a Mercator satellite texture and two data fields for the "every country" Shorts.

usage: python3 engine_atlas/build_sat.py <work dir>
work dir needs bm16.jpg (NASA Blue Marble with shaded relief and bathymetry, from NASA GIBS, equirectangular 16384x8192),
elev_z6.npy (AWS Terrain Tiles 'terrarium', zoom 6 mosaic, metres), sea.npy (real sea only, 0.05 deg) and dist.npy (km to the sea).
  flood.png: metres the sea must rise to reach a place (connected to the sea), 255 = not within 200 m
  coast.png: distance to the sea in units of 0.8 km, 255 = 200 km or more
"""
import json
import os
import sys

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
S = sys.argv[1]
sys.path.append(S + "/py")
from scipy import ndimage as nd  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "geo", "sat")
YMAX = float(np.log(np.tan(np.pi / 4 + np.radians(82) / 2)))


def rows(w):
    h = int(round(w * 2 * YMAX / (2 * np.pi)))
    y = YMAX - (np.arange(h) + .5) * 2 * YMAX / h
    return h, np.degrees(2 * np.arctan(np.exp(y)) - np.pi / 2)


w = 10240
h, la = rows(w)
src = np.asarray(Image.open(S + "/bm16.jpg").resize((w, 8192), Image.LANCZOS))
r = np.clip((90 - la) / 180 * 8192 - .5, 0, 8190.99)
i = r.astype(int)
f = (r - i)[:, None, None].astype(np.float32)
out = np.zeros((h, w, 3), np.uint8)
lut = (np.clip((np.arange(256) / 255.0) ** 0.72 * 1.06, 0, 1) * 255).astype(np.uint8)
for a in range(0, h, 512):
    s = slice(a, a + 512)
    out[s] = lut[(src[i[s]] * (1 - f[s]) + src[i[s] + 1] * f[s]).astype(np.uint8)]
Image.fromarray(out).save(OUT + "/earth.jpg", quality=88)
del src, out

w = 8192
h, la = rows(w)
sea, dist = np.load(S + "/sea.npy"), np.load(S + "/dist.npy")
j = np.clip((90 - la) / .05, 0, 3599).astype(int)
k = ((np.arange(w) + .5) / w * 7200).astype(int)
sm = sea[j][:, k]
near = nd.binary_dilation(~sm, np.ones((3, 3)), iterations=2) & sm
M = np.load(S + "/elev_z6.npy", mmap_mode="r")
n = M.shape[0]
yy = ((1 - np.log(np.tan(np.pi / 4 + np.radians(la) / 2)) / np.pi) / 2 * n).astype(int)
E = (M[yy][:, ::2].astype(np.int32) + M[yy][:, 1::2]) // 2
F = np.full((h, w), 255, np.uint8)
for m in range(200, 0, -10):
    l, _ = nd.label((E <= m) | sm, np.ones((3, 3)))
    main = np.unique(l[sm])
    F[np.isin(l, main[main > 0])] = m
F[sm] = 255
F[near] = 1
photo = np.asarray(Image.open(OUT + "/earth.jpg").resize((w, h), Image.BILINEAR)).astype(np.int16)
F[sm & (photo[..., 0] > photo[..., 2] - 12) & (photo[..., 0] < 200) & (np.abs(la)[:, None] < 66)] = 1   # muddy river mouths look like dry land: tint them too
ids, isos = np.load(S + "/ids.npy")[j][:, k], json.load(open(S + "/isos.json"))   # country number per cell
F[np.isin(ids, [isos.index(x) + 1 for x in ("GRL", "ATA")])] = 255   # under thick ice: height above the sea says nothing
Image.fromarray(F).save(OUT + "/flood.png")
dj = nd.map_coordinates(dist, [np.repeat(((90 - la) / .05 - .5)[:, None], w, 1), np.repeat(((np.arange(w) + .5) / w * 7200 - .5)[None], h, 0)], order=1, mode="nearest")
K = np.clip(dj / .8, 1, 255).astype(np.uint8)
K[sm] = 255
K[near] = 1
Image.fromarray(K).save(OUT + "/coast.png")
