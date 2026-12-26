"""This CANADIAN City Is Closer to Ireland Than to Vancouver. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
St. John's 47.56 N 52.71 W; Galway 53.27 N 9.05 W: 3,107 km; London 3,737 km; Vancouver 5,005 km (great-circle, calculated).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R, W = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b", "#ffffff"


def lat(y, a, b, at=0.3, dur=1.4, col=Y):
    """latitude line from longitude a to b"""
    return ([(a + (b - a) * i / 40, y) for i in range(41)], col, 7, at, dur)


def lon(x, a, b, at=0.3, dur=1.4, col=Y):
    """longitude line from latitude a to b"""
    return ([(x, a + (b - a) * i / 40) for i in range(41)], col, 7, at, dur)


def gc(a, b, n=80, long=False):
    import math
    (o1, p1), (o2, p2) = [tuple(map(math.radians, q)) for q in (a, b)]
    u, w = [(math.cos(p) * math.cos(o), math.cos(p) * math.sin(o), math.sin(p)) for o, p in ((o1, p1), (o2, p2))]
    d = math.acos(sum(x * y for x, y in zip(u, w)))
    e = [(y - x * math.cos(d)) / math.sin(d) for x, y in zip(u, w)]
    end = d - 2 * math.pi if long else d
    r = []
    for k in range(n + 1):
        t = end * k / n
        x, y, z = [i * math.cos(t) + j * math.sin(t) for i, j in zip(u, e)]
        r.append((math.degrees(math.atan2(y, x)), math.degrees(math.asin(z))))
    return r


SJ, GAL, VAN, LON = (-52.71, 47.56), (-9.05, 53.27), (-123.12, 49.28), (-0.13, 51.51)
S = [
 ("This Canadian city is closer to Ireland than it is to Vancouver.", {"cy": 0.52, "cam": (-60, 52, 1.0), "hl": {"CAN": (R, 240), "IRL": (G, 250)}, "lines": [(gc(SJ, GAL), G, 10, 0.4, 1.2), (gc(SJ, VAN), W, 10, 1.6, 1.4)], "dots": [(*SJ, Y, 0.0)]}),
 ("It's Saint John's, on the island of Newfoundland, right at the eastern edge of Canada.", {"cy": 0.52, "cam": [(-65, 50, 1.4), (-54.5, 48.2, 6.0)], "move": 3.0, "hl": {"CAN": (R, 240)}, "dots": [(*SJ, Y, 0.0)], "labels": [(-53.6, 47.9, "St. John's", 0.8)]}),
 ("Galway, on Ireland's west coast, is about thirty-one hundred kilometers away.", {"cy": 0.52, "cam": (-31, 52, 1.7), "hl": {"CAN": (R, 240), "IRL": (G, 250)}, "lines": [(gc(SJ, GAL), G, 10, 0.3, 1.8)], "dots": [(*SJ, Y, 0.0), (*GAL, G, 2.0)], "text": [("big", "3,100 km", 1.8, G), ("sub", "to Ireland", 2.0, W)]}),
 ("Vancouver is about five thousand kilometers away. Even London is closer than that.", {"cy": 0.52, "cam": [(-88, 52, 1.35), (-62, 52, 1.0)], "move": 4.0, "hl": {"CAN": (R, 240), "GBR": (B, 245)}, "lines": [(gc(SJ, VAN), W, 10, 0.2, 1.8), (gc(SJ, LON), B, 10, 3.0, 1.2)], "dots": [(*SJ, Y, 0.0), (*VAN, W, 1.9)], "text": [("big", "5,000 km", 1.4, W), ("sub", "to Vancouver", 1.6, W)]}),
 ("Did you know Canada was this wide?", {"cy": 0.52, "cam": [(-60, 50, 2.0), (-75, 52, 1.0)], "move": 2.0, "hl": {"CAN": (R, 240)}, "text": [("title", "CANADA IS WIDE", 0.1, Y)]}),
]
META = {'title': 'This CANADIAN City Is Closer to Ireland Than to Vancouver', 'desc': "St. John's, Newfoundland, is about 3,100 km from Galway in Ireland, but about 5,000 km from Vancouver. Even London is closer.", 'sources': 'Distances calculated from city coordinates.', 'tags': ['canada', 'st johns', 'ireland', 'newfoundland', 'vancouver'], 'cover': {'line': 0, 'off': 3.0, 'text': ['CLOSER TO IRELAND', 'THAN VANCOUVER'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Esta ciudad de CANADÁ está más cerca de Irlanda que de Vancouver', 'desc': 'San Juan de Terranova está a unos 3.100 km de Irlanda y a 5.000 km de Vancouver.', 'lines': ['Esta ciudad canadiense está más cerca de Irlanda que de Vancouver.', 'Es San Juan de Terranova, en la isla de Terranova, justo en el borde este de Canadá.', 'Galway, en la costa oeste de Irlanda, está a unos tres mil cien kilómetros.', 'Vancouver está a unos cinco mil kilómetros. Hasta Londres está más cerca.', '¿Sabías que Canadá era tan ancho?']}, 'pt': {'title': 'Esta cidade do CANADÁ fica mais perto da Irlanda que de Vancouver', 'desc': "St. John's fica a cerca de 3.100 km da Irlanda e a 5.000 km de Vancouver.", 'lines': ['Esta cidade canadense fica mais perto da Irlanda do que de Vancouver.', "É St. John's, na ilha de Terra Nova, bem na ponta leste do Canadá.", 'Galway, na costa oeste da Irlanda, fica a cerca de três mil e cem quilômetros.', 'Vancouver fica a cerca de cinco mil quilômetros. Até Londres fica mais perto.', 'Você sabia que o Canadá era tão largo?']}, 'hi': {'title': 'कनाडा का यह शहर वैंकूवर से ज़्यादा आयरलैंड के पास है', 'desc': 'सेंट जॉन्स आयरलैंड से लगभग 3,100 किमी और वैंकूवर से 5,000 किमी दूर है।', 'lines': ['कनाडा का यह शहर वैंकूवर से ज़्यादा आयरलैंड के पास है।', 'यह सेंट जॉन्स है, न्यूफ़ाउंडलैंड द्वीप पर, कनाडा के बिल्कुल पूर्वी छोर पर।', 'आयरलैंड के पश्चिमी तट पर बसा गॉलवे लगभग इकतीस सौ किलोमीटर दूर है।', 'वैंकूवर लगभग पाँच हज़ार किलोमीटर दूर है। लंदन भी उससे पास है।', 'क्या आप जानते थे कि कनाडा इतना चौड़ा है?']}, 'id': {'title': 'Kota KANADA Ini Lebih Dekat ke Irlandia daripada ke Vancouver', 'desc': "St. John's sekitar 3.100 km dari Irlandia dan 5.000 km dari Vancouver.", 'lines': ['Kota di Kanada ini lebih dekat ke Irlandia daripada ke Vancouver.', "Ini St. John's, di pulau Newfoundland, tepat di ujung timur Kanada.", 'Galway, di pantai barat Irlandia, jaraknya sekitar tiga ribu seratus kilometer.', 'Vancouver jaraknya sekitar lima ribu kilometer. Bahkan London lebih dekat dari itu.', 'Tahukah kamu Kanada selebar ini?']}, 'fr': {'title': "Cette ville du CANADA est plus proche de l'Irlande que de Vancouver", 'desc': "Cette ville du CANADA est plus proche de l'Irlande que de Vancouver."}, 'de': {'title': 'Diese Stadt in KANADA liegt näher an Irland als an Vancouver', 'desc': 'Diese Stadt in KANADA liegt näher an Irland als an Vancouver.'}, 'ar': {'title': 'هذه المدينة الكندية أقرب إلى أيرلندا من فانكوفر', 'desc': 'هذه المدينة الكندية أقرب إلى أيرلندا من فانكوفر.'}, 'ja': {'title': 'カナダのこの街はバンクーバーよりアイルランドに近い', 'desc': 'カナダのこの街はバンクーバーよりアイルランドに近い.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-104-st-johns-ireland", title=META["title"], seed=304, music=[(0, "curious"), (3, "wonder")], emphasis={"Ireland", "Vancouver", "closer", "London"})
