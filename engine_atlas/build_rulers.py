"""Add a set of ruler capitals to assets/geo/sat/points.json and print who gets what.
usage: python3 engine_atlas/build_rulers.py <ids.npy> <isos.json> [set ...]   (ids.npy: country raster, 0.05 degree)"""
import json
import math
import os
import sys

import numpy as np

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from maps import GEO  # noqa: E402

SETS = {
    # countries with a king, queen, emperor, emir, sultan or reigning prince (Commonwealth realms: their king lives in London); not elected (Malaysia's king is elected from sultans, Vatican City and Andorra left out)
    "kings": "GBR NLD BEL LUX DNK SWE NOR ESP MCO LIE MAR JOR SAU BHR QAT ARE KWT OMN BTN THA KHM BRN JPN TON LSO SWZ MYS",
    # the nine states with nuclear weapons (SIPRI); Israel does not confirm it
    "nukes": "USA RUS GBR FRA CHN IND PAK ISR PRK",
    "landlocked": "AFG ARM AUT AZE BLR BTN BOL BWA BFA BDI CAF TCD CZE SWZ ETH HUN KAZ KGZ LAO LSO LIE LUX MWI MLI MDA MNG NPL NER PRY RWA SMR SRB SVK SDS CHE TJK MKD TKM UGA UZB VAT ZMB ZWE KOS",
    "islands": "ATG BHS BHR BRB BRN COM CPV CUB CYP DOM DMA FJI FSM GBR GRD HTI IDN IRL ISL JAM JPN KIR KNA LCA LKA MDG MDV MHL MLT MUS NRU NZL PHL PLW PNG SGP SLB STP SYC TLS TON TTO TUV TWN VCT VUT WSM AUS",
    "top3": "RUS CAN CHN",
}
PAL = ["#4fb3ff", "#ffd166", "#ff4d5e", "#3fbf6f", "#b57bff", "#ff8a3d", "#3fd9c9", "#f48fb1", "#a3d65c", "#c9a27e"]
ids, isos = np.load(sys.argv[1]), json.load(open(sys.argv[2]))
cap = {}
for f in json.load(open(os.path.join(GEO, "ne_10m_populated_places_simple.geojson")))["features"]:
    p = f["properties"]
    if p["featurecla"] == "Admin-0 capital":
        cap[p["adm0_a3"]] = [p["name"], p["adm0_a3"], round(p["longitude"], 4), round(p["latitude"], 4)]
cap.setdefault("SDS", ["Juba", "SDS", 31.5829, 4.8594])
cap.setdefault("NRU", ["Yaren", "NRU", 166.9211, -0.5477])
H, W = ids.shape
q = 4
la = np.radians(90 - (np.arange(H) + .5) / 20)[q // 2::q]
lo = np.radians((np.arange(W) + .5) / 20 - 180)[q // 2::q]
I = ids[q // 2::q, q // 2::q]
m = (I > 0) & (I != isos.index("ATA") + 1)
X = np.stack([np.cos(la)[:, None] * np.cos(lo), np.cos(la)[:, None] * np.sin(lo), np.sin(la)[:, None] * np.ones_like(lo)], -1)[m]
C = np.repeat(((6371.0 * math.pi / 900) ** 2 * np.cos(la))[:, None], len(lo), 1)[m]
I = I[m]
tot = np.bincount(I, C, len(isos) + 1)
f = os.path.join(GEO, "sat", "points.json")
D = json.load(open(f))
for s in sys.argv[3:] or SETS:
    miss = [k for k in SETS[s].split() if k not in cap]
    pts = [cap[k] for k in SETS[s].split() if k in cap]
    P = np.radians(np.array([p[2:] for p in pts]))
    n = (X @ np.stack([np.cos(P[:, 1]) * np.cos(P[:, 0]), np.cos(P[:, 1]) * np.sin(P[:, 0]), np.sin(P[:, 1])])).argmax(1)
    a = np.bincount(n, C, len(pts))
    print(f"\n## {s}  missing {miss}")
    for k in np.argsort(-a)[:14].tolist() + np.argsort(a)[:3].tolist():
        c = np.bincount(I[n == k], C[n == k], len(isos) + 1)
        print(f"{pts[k][0]:16s}{pts[k][1]} {a[k] / 1e6:6.2f}M {a[k] / a.sum() * 100:5.1f}%  " + ", ".join(f"{isos[j - 1]} {c[j] / tot[j] * 100:.0f}%" for j in np.argsort(-c)[:9] if j and c[j] > 0))
    # colours: zones that touch differ
    M = np.zeros(m.shape, int)
    full = np.stack([np.cos(la)[:, None] * np.cos(lo), np.cos(la)[:, None] * np.sin(lo), np.sin(la)[:, None] * np.ones_like(lo)], -1)
    M = (full @ np.stack([np.cos(P[:, 1]) * np.cos(P[:, 0]), np.cos(P[:, 1]) * np.sin(P[:, 0]), np.sin(P[:, 1])])).argmax(2)
    nb = {k: set() for k in range(len(pts))}
    for x, y in ((M[:, :-1], M[:, 1:]), (M[:-1], M[1:]), (M[:, -1:], M[:, :1])):
        for i, j in np.unique(np.stack([x[x != y], y[x != y]], 1), axis=0).tolist():
            nb[i].add(j)
            nb[j].add(i)
    col = [None] * len(pts)
    for r, k in enumerate(np.argsort(-a)):
        used = [col[j] for j in nb[k] if col[j]]
        free = [c for c in PAL if c not in used] or PAL
        col[k] = min(free, key=lambda c: (col.count(c), PAL.index(c)))
    D[s] = {"pts": pts, "col": col}
json.dump(D, open(f, "w"), ensure_ascii=False)
