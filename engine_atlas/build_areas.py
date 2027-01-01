"""Region outlines for painted areas (assets/geo/areas.json). usage: python3 engine_atlas/build_areas.py <ne_10m_admin_1_states_provinces.geojson>
WA Western Australia, NL Newfoundland and Labrador, YUC the three Mexican states of the Yucatan peninsula (Natural Earth 1:10m);
DAM sketch of the dam near Gibraltar; QAT Qattara Depression (outline drawn by hand from its extent, 26.3-29.3 E, 28.6-30.4 N, about 19,600 km2)."""
import json
import os
import sys

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "geo", "areas.json")
WANT = {"WA": [("AUS", "Western Australia")], "NL": [("CAN", "Newfoundland and Labrador")], "YUC": [("MEX", "Yucatán"), ("MEX", "Campeche"), ("MEX", "Quintana Roo")]}


def thin(r, d):
    o = [r[0]]
    for p in r[1:]:
        if abs(p[0] - o[-1][0]) + abs(p[1] - o[-1][1]) > d:
            o.append(p)
    return [[round(a, 3), round(b, 3)] for a, b in o]


if __name__ == "__main__":
    F = json.load(open(sys.argv[1]))["features"]
    res = {"DAM": [[[-5.64, 36.05], [-5.54, 36.05], [-5.48, 35.95], [-5.50, 35.82], [-5.60, 35.82], [-5.58, 35.95]]], "QAT": [[[26.35, 29.55], [26.75, 29.75], [27.1, 30.05], [27.55, 30.3], [28.1, 30.45], [28.75, 30.4], [29.05, 30.2], [29.0, 29.85], [28.6, 29.5], [28.1, 29.2], [27.75, 28.95], [27.3, 28.8], [26.95, 29.0], [26.6, 29.2]]]}
    for k, names in WANT.items():
        rings = []
        for a3, n in names:
            for f in F:
                if f["properties"]["adm0_a3"] == a3 and f["properties"]["name"] == n:
                    g = f["geometry"]
                    for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
                        r = np.array(poly[0])
                        if np.ptp(r[:, 0]) * np.ptp(r[:, 1]) > 0.02:
                            rings.append(thin(poly[0], 0.06))
        assert rings, k
        res[k] = rings
    json.dump(res, open(OUT, "w"))
    print({k: (len(v), sum(map(len, v))) for k, v in res.items()})
