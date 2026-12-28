"""The Top of BRAZIL Is Closer to Canada Than to Its Own South. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Monte Caburai 5.27 N 60.21 W; Chui 33.75 S 53.39 W; Cape Sable Island, Nova Scotia 43.39 N 65.62 W. Great-circle: Brazil north tip to Nova Scotia 4,272 km; to Brazil's south tip 4,398 km (calculated). Brazil is the 5th largest country, about 47% of South America.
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


BN, BS, CA = (-60.21, 5.27), (-53.39, -33.75), (-65.62, 43.39)
S = [
 ("Brazil's north tip is closer to Canada than to its own south tip.", {"cy": 0.52, "cam": [(-61, 5, 1.2), (-61, 5, 1.32)], "hl": {"BRA": (G, 240), "CAN": (R, 230)}, "lines": [(gc(BN, CA), Y, 10, 0.0, 1.1), (gc(BN, BS), W, 10, 1.3, 1.0)], "dots": [(*BN, Y, 0.0)]}),
 ("From there to Nova Scotia, it's about four thousand two hundred and seventy kilometers.", {"cy": 0.52, "cam": [(-60, 6, 1.6), (-63, 26, 1.15)], "move": 3.0, "hl": {"BRA": (G, 240), "CAN": (R, 230)}, "lines": [(gc(BN, CA), Y, 10, 0.4, 2.4)], "dots": [(*BN, Y, 0.0), (*CA, R, 2.6)], "text": [("big", "4,270 km", 2.4, Y), ("sub", "to Canada", 2.6, W)]}),
 ("To the bottom of Brazil? About forty-four hundred.", {"cy": 0.52, "cam": [(-60, 4, 1.5), (-57, -15, 1.25)], "move": 2.4, "hl": {"BRA": (G, 240)}, "lines": [(gc(BN, BS), W, 10, 0.3, 1.8)], "dots": [(*BN, Y, 0.0), (*BS, R, 1.9)], "text": [("big", "4,400 km", 2.0, W), ("sub", "to its south tip", 2.2, W)]}),
 ("That's because Brazil covers almost half of South America.", {"cy": 0.52, "cam": (-58, -18, 1.45), "hl": {"BRA": (G, 240)}, "text": [("pill", "~47% OF SOUTH AMERICA", 1.2, G)]}),
 ("Which country is bigger than you thought?", {"cy": 0.52, "cam": [(-58, -10, 1.5), (-61, 6, 0.95)], "move": 1.8, "hl": {"BRA": (G, 240), "CAN": (R, 230)}, "lines": [(gc(BN, CA), Y, 10, 0.0, 0.1), (gc(BN, BS), W, 10, 0.0, 0.1)], "text": [("title", "BRAZIL IS HUGE", 0.1, Y)]}),
]
META = {'title': 'The Top of BRAZIL Is Closer to Canada Than to Its Own South', 'desc': "Brazil's northernmost point, Monte Caburaí, is about 4,270 km from Nova Scotia in Canada, but about 4,400 km from Brazil's own southern tip.", 'sources': 'Distances calculated from coordinates (Monte Caburaí, Chuí, Cape Sable Island).', 'tags': ['brazil', 'canada', 'distance', 'south america', 'map facts'], 'cover': {'line': 4, 'off': 0.8, 'text': ['BRAZIL IS CLOSER', 'TO CANADA?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El norte de BRASIL está más cerca de Canadá que de su propio sur', 'desc': 'El extremo norte de Brasil está a unos 4.270 km de Canadá y a 4.400 km de su extremo sur.', 'lines': ['El extremo norte de Brasil está más cerca de Canadá que de su propio extremo sur.', 'De ahí a Nueva Escocia hay unos cuatro mil doscientos setenta kilómetros.', '¿Y hasta el sur de Brasil? Unos cuatro mil cuatrocientos.', 'Es que Brasil ocupa casi la mitad de Sudamérica.', '¿Qué país es más grande de lo que pensabas?']}, 'pt': {'title': 'O norte do BRASIL fica mais perto do Canadá do que do próprio sul', 'desc': 'O ponto mais ao norte do Brasil fica a cerca de 4.270 km do Canadá e a 4.400 km do extremo sul.', 'lines': ['A ponta norte do Brasil fica mais perto do Canadá do que da própria ponta sul.', 'Dali até a Nova Escócia são cerca de quatro mil duzentos e setenta quilômetros.', 'E até a ponta sul do Brasil? Cerca de quatro mil e quatrocentos.', 'É que o Brasil ocupa quase metade da América do Sul.', 'Qual país é maior do que você pensava?']}, 'hi': {'title': 'ब्राज़ील का उत्तरी छोर अपने दक्षिण से ज़्यादा कनाडा के पास है', 'desc': 'ब्राज़ील का उत्तरी छोर कनाडा से लगभग 4,270 किमी और अपने दक्षिणी छोर से 4,400 किमी दूर है।', 'lines': ['ब्राज़ील का उत्तरी छोर अपने ही दक्षिणी छोर से ज़्यादा कनाडा के करीब है।', 'वहाँ से नोवा स्कोशिया लगभग चार हज़ार दो सौ सत्तर किलोमीटर दूर है।', 'और ब्राज़ील का दक्षिणी छोर? लगभग चार हज़ार चार सौ।', 'क्योंकि ब्राज़ील दक्षिण अमेरिका के लगभग आधे हिस्से में फैला है।', 'कौन सा देश आपकी सोच से बड़ा निकला?']}, 'id': {'title': 'Ujung Utara BRASIL Lebih Dekat ke Kanada daripada ke Selatannya', 'desc': 'Ujung utara Brasil sekitar 4.270 km dari Kanada dan 4.400 km dari ujung selatannya.', 'lines': ['Ujung utara Brasil lebih dekat ke Kanada daripada ke ujung selatannya sendiri.', 'Dari sana ke Nova Scotia sekitar empat ribu dua ratus tujuh puluh kilometer.', 'Ke ujung selatan Brasil? Sekitar empat ribu empat ratus.', 'Itu karena Brasil mencakup hampir setengah Amerika Selatan.', 'Negara mana yang lebih besar dari dugaanmu?']}, 'fr': {'title': 'Le nord du BRÉSIL est plus proche du Canada que de son propre sud', 'desc': 'Le nord du BRÉSIL est plus proche du Canada que de son propre sud.'}, 'de': {'title': 'BRASILIENS Norden liegt näher an Kanada als am eigenen Süden', 'desc': 'BRASILIENS Norden liegt näher an Kanada als am eigenen Süden.'}, 'ar': {'title': 'شمال البرازيل أقرب إلى كندا من جنوبها', 'desc': 'شمال البرازيل أقرب إلى كندا من جنوبها.'}, 'ja': {'title': 'ブラジルの北端は自国の南端よりカナダに近い', 'desc': 'ブラジルの北端は自国の南端よりカナダに近い.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-095-brazil-canada", title=META["title"], seed=295, music=[(0, "curious"), (3, "drive")], emphasis={"Brazil", "Canada", "closer", "half"})
