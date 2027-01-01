"""assets/geo/sat/seaown.png and seadist.png: which country (overseas land counts for its state) is nearest to every piece of sea,
and how far its coast is (unit 30 km). Same Mercator grid as near.png. usage: python3 engine_atlas/build_sea.py <ne_10m_admin_0_countries.geojson>
The detailed outlines matter: tiny islands decide the ranking.
Also prints the area of sea each country gets."""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import cKDTree

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from maps import GEO  # noqa: E402

feats = json.load(open(sys.argv[1]))["features"]
names = sorted({f["properties"]["SOVEREIGNT"] for f in feats})
W, H = 7200, 3600
im = Image.new("I", (W, H), 0)
d = ImageDraw.Draw(im)
for f in feats:
    n, geo = names.index(f["properties"]["SOVEREIGNT"]) + 1, f["geometry"]
    for r in (geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]):
        d.polygon([((x + 180) * 20, (90 - y) * 20) for x, y in r[0]], fill=n, outline=n)
A = np.asarray(im)
land = A > 0
edge = land & ~nd.binary_erosion(land, np.ones((3, 3)))
la = np.radians(90 - (np.arange(H) + .5) / 20)
lo = np.radians((np.arange(W) + .5) / 20 - 180)


def xyz(a, o):
    return np.stack([np.cos(a) * np.cos(o), np.cos(a) * np.sin(o), np.sin(a)], -1)


j, i = np.nonzero(edge)
T = cKDTree(xyz(la[j], lo[i]))
lab = A[j, i]
q = 4   # areas on a 0.2 degree grid
L2, O2 = np.meshgrid(la[q // 2::q], lo[q // 2::q], indexing="ij")
m = ~land[q // 2::q, q // 2::q]
own = lab[T.query(xyz(L2[m], O2[m]), workers=-1)[1]]
b = np.bincount(own, (6371.0 * math.pi / 900) ** 2 * np.cos(L2[m]), len(names) + 1)
print("sea", round(b.sum() / 1e6, 1))
for k in np.argsort(-b)[:45]:
    print(names[k - 1], round(b[k] / 1e6, 2), f"{b[k] / b.sum() * 100:.1f}%")
w = 4096
Y = float(np.log(np.tan(np.pi / 4 + math.radians(82) / 2)))
h = int(round(w * 2 * Y / (2 * np.pi)))
lt = 2 * np.arctan(np.exp(Y - (np.arange(h) + .5) * 2 * Y / h)) - np.pi / 2
ln = (np.arange(w) + .5) / w * 2 * np.pi - np.pi
dd, ix = T.query(xyz(*np.meshgrid(lt, ln, indexing="ij")), workers=-1)
km = 2 * 6371 * np.arcsin(np.clip(dd / 2, 0, 1))
Image.fromarray(lab[ix].astype(np.uint8)).save(os.path.join(GEO, "sat", "seaown.png"))
Image.fromarray(np.clip(km / 30, 0, 255).astype(np.uint8)).save(os.path.join(GEO, "sat", "seadist.png"))
json.dump(names, open(os.path.join(GEO, "sat", "seaown.json"), "w"))
