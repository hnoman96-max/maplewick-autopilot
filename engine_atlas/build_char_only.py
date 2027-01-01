"""Detailed outlines used only for characters (assets/geo/char_only.json): England and tiny islands.
usage: python3 engine_atlas/build_char_only.py <ne_10m_admin_0_map_subunits.geojson> <ne_10m_admin_0_countries.geojson>"""
import json
import os
import sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "geo", "char_only.json")
o = {}
for path, key, want in ((sys.argv[1], "SU_A3", ["ENG"]), (sys.argv[2], "ADM0_A3", ["KNA", "MLT", "MCO", "NRU", "SMR", "LIE", "VAT", "SGP", "TUV"])):
    for f in json.load(open(path))["features"]:
        k = f["properties"][key]
        if k in want:
            g = f["geometry"]
            o[k] = [[[round(a, 5), round(b, 5)] for a, b in p[0]] for p in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]])]
            print(k, [len(r) for r in o[k]])
json.dump(o, open(OUT, "w"), separators=(",", ":"))
