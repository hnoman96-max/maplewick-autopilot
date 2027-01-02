"""Scores for the map-rule Shorts 169+ -> assets/geo/scores.json. usage: python3 engine_atlas/build_scores2.py <folder with the downloads>
banana, potato, coffee, cattle, cocoa: FAO 2024 via Our World in Data (cocoa-bean-production, <name>.csv: grapher/banana-production, potato-production, coffee-bean-production, cattle-livestock-count-heads)
lang: established living languages, Ethnologue 22nd edition (lang2.txt: raw wikitext of Wikipedia "List of countries by number of languages")
unesco: World Heritage sites per country (whl.xml: whc.unesco.org/en/list/xml, January 2027)
zones: time zones per country with its overseas territories (IANA time zone database, January 2027)"""
import csv
import json
import os
import re
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEO = os.path.join(ROOT, "assets", "geo")
AREA = json.load(open(os.path.join(GEO, "area_km2.json")))
LAND = sum(v for k, v in AREA.items() if k != "ATA")
FIX = {"SSD": "SDS"}   # code of South Sudan on this map
NAMES = {"Democratic Republic of the Congo": "COD", "Republic of the Congo": "COG", "Russia": "RUS", "Iran": "IRN", "Turkey": "TUR", "Czech Republic": "CZE", "East Timor": "TLS", "Ivory Coast": "CIV", "Côte d’Ivoire": "CIV",
         "Laos": "LAO", "Syria": "SYR", "South Korea": "KOR", "North Korea": "PRK", "Vatican": "VAT", "Micronesia": "FSM", "The Gambia": "GMB", "Kyrgyzstan": "KGZ", "Slovakia": "SVK", "Cape Verde": "CPV", "Brunei": "BRN",
         "Yemen": "YEM", "Venezuela": "VEN", "Egypt": "EGY", "Bahamas": "BHS", "The Bahamas": "BHS", "Palestine": "PSE", "Myanmar": "MMR", "Somalia": "SOM", "São Tomé and Príncipe": "STP", "Vietnam": "VNM", "Hong Kong": "HKG",
         "South Sudan": "SDS", "Saint Lucia": "LCA", "Saint Kitts and Nevis": "KNA", "Saint Vincent and the Grenadines": "VCT", "Gambia": "GMB", "Swaziland": "SWZ", "Eswatini": "SWZ", "Macedonia": "MKD", "North Macedonia": "MKD"}
OWNER = {c: k for k, v in {"FR": "GP MQ GF RE YT PM WF PF NC TF BL MF", "GB": "AI BM IO KY FK GI MS PN SH GS TC VG JE GG IM", "US": "AS GU MP PR VI UM", "DK": "GL FO", "NL": "AW CW SX BQ", "NO": "SJ BV", "NZ": "CK NU TK",
                            "AU": "NF CX CC HM", "CN": "HK MO", "FI": "AX"}.items() for c in v.split()}


def owid(path):
    last = {}
    for name, code, year, v in list(csv.reader(open(path, encoding="utf-8")))[1:]:
        if len(code) == 3 and v:
            NAMES.setdefault(name, FIX.get(code, code))
            if code not in last or int(year) > last[code][0]:
                last[code] = (int(year), float(v))
    return {FIX.get(k, k): v for k, (y, v) in last.items() if y >= 2021 and v > 0}


def languages(path):
    out, lost = {}, []
    for m in re.finditer(r"\{\{flag(?:country|list)?\|([^}|]+)[^}]*\}\}[^\n]*\n\|\s*([\d,]+)", open(path, encoding="utf-8").read()):
        c = NAMES.get(m[1].strip())
        (out.__setitem__(c, int(m[2].replace(",", ""))) if c else lost.append(m[1]))
    print("languages, names without a code:", lost)
    return out


def zones():
    z = {}
    for l in open("/usr/share/zoneinfo/zone.tab"):
        if l[0] != "#" and not l.startswith("AQ"):
            c, _, name = l.split("\t")[:3]
            z.setdefault(OWNER.get(c, c), set()).add(datetime(2027, 1, 2, tzinfo=timezone.utc).astimezone(ZoneInfo(name.strip())).utcoffset())
    n = {c: len(v) for c, v in z.items()}
    # Clipperton (-8) is not in the database; Baker and Howland Islands (-12); Akrotiri and Dhekelia (+2); Xinjiang time is not official; Ukraine's official time is one zone
    n.update(FR=12, US=11, GB=9, CN=1, UA=1)
    return to3(n)


def to3(n):
    a2 = {}
    for f in json.load(open(os.path.join(GEO, "ne_50m_admin_0_countries.geojson")))["features"]:
        q = f["properties"]
        for c in (q.get("ISO_A2_EH"), q.get("ISO_A2")):
            if c and c != "-99":
                a2.setdefault(c, q["ADM0_A3"])
    a2["TV"] = "TUV"
    print("no map code:", [c for c in n if c not in a2])
    return {a2[c]: v for c, v in n.items() if c in a2}


def heritage(path):
    """UNESCO's own list (whc.unesco.org/en/list/xml): every site counts for each country that shares it"""
    n = {}
    for m in re.finditer(r"<iso_code>([^<]*)</iso_code>", open(path, encoding="utf-8").read()):
        for c in set(m[1].upper().split(",")):
            if c:
                n[c] = n.get(c, 0) + 1
    return to3(n)


def volcanoes(path):
    """active in the last ~12,000 years (Smithsonian GVP); a shared volcano counts for each country; the Kuril volcanoes count for Russia, which administers them"""
    alias = {"United States": "USA", "Turkiye": "TUR", "DR Congo": "COD", "Union of the Comoros": "COM", "Cabo Verde": "CPV", "Burma (Myanmar)": "MMR", "Taiwan": "TWN", "Japan - administered by Russia": "RUS", "France - claimed by Vanuatu": "FRA"}
    n, lost = {}, set()
    for r in csv.DictReader(open(path, encoding="utf-8", errors="replace")):
        c = r["Country"]
        for x in ([c] if c in alias or c in NAMES else c.split("-")):
            k = alias.get(x) or NAMES.get(x)
            if k:
                n[k] = n.get(k, 0) + 1
            else:
                lost.add(x)
    print("volcanoes without a code:", lost)
    return n


def peaks(path):
    """highest point in metres (Wikipedia, List of elevation extremes by country); the Netherlands without the Caribbean"""
    h = {}
    for m in re.finditer(r"\n\|\s*(?:style=[^|]*\|)?\{\{([A-Z]{3})\}\}(.*?)(?=\n\|-)", open(path, encoding="utf-8").read(), re.S):
        q = re.search(r"epi/moft\|(-?[\d.,]+)", m[2])
        if q:
            h[FIX.get(m[1], m[1])] = float(q[1].replace(",", ""))
    if "MYA" in h:
        h["MMR"] = h.pop("MYA")
    h["NLD"] = 322.4
    own = json.load(open(os.path.join(GEO, "swaps.json")))["alpha"]
    print("peaks missing:", [k for k in own if k not in h])
    return {k: v for k, v in h.items() if k in own}


def rain(path):
    """average rain in mm a year, FAO via World Bank AG.LND.PRCP.MM"""
    out = {}
    for d in json.load(open(path))[1]:
        k = FIX.get(d["countryiso3code"], d["countryiso3code"])
        if d["value"] and k in AREA:
            out[k] = d["value"]
    return out


if __name__ == "__main__":
    d = sys.argv[1]
    p = os.path.join(GEO, "scores.json")
    S = json.load(open(p))
    for k in ("banana", "potato", "coffee", "cattle", "cocoa"):
        S[k] = owid(os.path.join(d, k + ".csv"))
    S["lang"] = languages(os.path.join(d, "lang2.txt"))
    S["zones"] = zones()
    S["unesco"] = heritage(os.path.join(d, "whl.xml"))
    S["volcano"] = volcanoes(os.path.join(d, "volc.csv"))
    S["peak"] = peaks(os.path.join(d, "high.txt"))
    S["rain"] = rain(os.path.join(d, "rain.json"))
    print({k: len(S[k]) for k in S})
    json.dump(S, open(p, "w"))
