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
 ("The top of Brazil is closer to Canada than to the bottom of Brazil.", {"cy": 0.52, "cam": (-61, 5, 0.95), "hl": {"BRA": (G, 240), "CAN": (R, 230)}, "lines": [(gc(BN, CA), Y, 10, 0.5, 1.4), (gc(BN, BS), W, 10, 1.9, 1.2)], "dots": [(*BN, Y, 0.0)]}),
 ("From Brazil's northernmost point to Nova Scotia, in Canada, it's about four thousand two hundred and seventy kilometers.", {"cy": 0.52, "cam": [(-60, 6, 1.6), (-63, 26, 1.15)], "move": 3.0, "hl": {"BRA": (G, 240), "CAN": (R, 230)}, "lines": [(gc(BN, CA), Y, 10, 0.4, 2.4)], "dots": [(*BN, Y, 0.0), (*CA, R, 2.6)], "text": [("big", "4,270 km", 3.4, Y), ("sub", "to Canada", 3.7, W)]}),
 ("To Brazil's own southernmost point, it's about forty-four hundred.", {"cy": 0.52, "cam": [(-60, 4, 1.5), (-57, -15, 1.25)], "move": 2.4, "hl": {"BRA": (G, 240)}, "lines": [(gc(BN, BS), W, 10, 0.3, 1.8)], "dots": [(*BN, Y, 0.0), (*BS, R, 1.9)], "text": [("big", "4,400 km", 2.0, W), ("sub", "to southern Brazil", 2.2, W)]}),
 ("Brazil is the fifth largest country on Earth. It covers almost half of South America.", {"cy": 0.52, "cam": (-58, -18, 1.45), "hl": {"BRA": (G, 240)}, "text": [("pill", "~47% OF SOUTH AMERICA", 2.4, G)]}),
 ("Did you know Brazil was this long?", {"cy": 0.52, "cam": [(-58, -10, 1.5), (-61, 6, 0.95)], "move": 1.8, "hl": {"BRA": (G, 240), "CAN": (R, 230)}, "lines": [(gc(BN, CA), Y, 10, 0.0, 0.1), (gc(BN, BS), W, 10, 0.0, 0.1)], "text": [("title", "BRAZIL IS HUGE", 0.1, Y)]}),
]
META = {'title': 'The Top of BRAZIL Is Closer to Canada Than to Its Own South', 'desc': "Brazil's northernmost point, Monte Caburaí, is about 4,270 km from Nova Scotia in Canada, but about 4,400 km from Brazil's own southern tip.", 'sources': 'Distances calculated from coordinates (Monte Caburaí, Chuí, Cape Sable Island).', 'tags': ['brazil', 'canada', 'distance', 'south america', 'map facts'], 'cover': {'line': 4, 'off': 0.8, 'text': ['BRAZIL IS CLOSER', 'TO CANADA?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El norte de BRASIL está más cerca de Canadá que de su propio sur', 'desc': 'El extremo norte de Brasil está a unos 4.270 km de Canadá y a 4.400 km de su extremo sur.', 'lines': ['El extremo norte de Brasil está más cerca de Canadá que del extremo sur de Brasil.', 'Desde el punto más al norte de Brasil hasta Nueva Escocia, en Canadá, hay unos cuatro mil doscientos setenta kilómetros.', 'Hasta el punto más al sur del propio Brasil, hay unos cuatro mil cuatrocientos.', 'Brasil es el quinto país más grande de la Tierra. Ocupa casi la mitad de Sudamérica.', '¿Sabías que Brasil era tan largo?']}, 'pt': {'title': 'O norte do BRASIL fica mais perto do Canadá do que do próprio sul', 'desc': 'O ponto mais ao norte do Brasil fica a cerca de 4.270 km do Canadá e a 4.400 km do extremo sul.', 'lines': ['O extremo norte do Brasil fica mais perto do Canadá do que do extremo sul do Brasil.', 'Do ponto mais ao norte do Brasil até a Nova Escócia, no Canadá, são cerca de quatro mil duzentos e setenta quilômetros.', 'Até o ponto mais ao sul do próprio Brasil, são cerca de quatro mil e quatrocentos.', 'O Brasil é o quinto maior país da Terra. Ele ocupa quase metade da América do Sul.', 'Você sabia que o Brasil era tão comprido?']}, 'hi': {'title': 'ब्राज़ील का उत्तरी छोर अपने दक्षिण से ज़्यादा कनाडा के पास है', 'desc': 'ब्राज़ील का उत्तरी छोर कनाडा से लगभग 4,270 किमी और अपने दक्षिणी छोर से 4,400 किमी दूर है।', 'lines': ['ब्राज़ील का उत्तरी छोर, ब्राज़ील के दक्षिणी छोर से ज़्यादा कनाडा के पास है।', 'ब्राज़ील के सबसे उत्तरी बिंदु से कनाडा के नोवा स्कोशिया तक लगभग चार हज़ार दो सौ सत्तर किलोमीटर हैं।', 'ब्राज़ील के अपने सबसे दक्षिणी बिंदु तक लगभग चार हज़ार चार सौ।', 'ब्राज़ील पृथ्वी का पाँचवाँ सबसे बड़ा देश है। यह दक्षिण अमेरिका के लगभग आधे हिस्से में फैला है।', 'क्या आप जानते थे कि ब्राज़ील इतना लंबा है?']}, 'id': {'title': 'Ujung Utara BRASIL Lebih Dekat ke Kanada daripada ke Selatannya', 'desc': 'Ujung utara Brasil sekitar 4.270 km dari Kanada dan 4.400 km dari ujung selatannya.', 'lines': ['Ujung utara Brasil lebih dekat ke Kanada daripada ke ujung selatan Brasil.', 'Dari titik paling utara Brasil ke Nova Scotia di Kanada, jaraknya sekitar empat ribu dua ratus tujuh puluh kilometer.', 'Ke titik paling selatan Brasil sendiri, sekitar empat ribu empat ratus.', 'Brasil adalah negara terbesar kelima di Bumi. Luasnya hampir setengah Amerika Selatan.', 'Tahukah kamu Brasil sepanjang ini?']}, 'fr': {'title': 'Le nord du BRÉSIL est plus proche du Canada que de son propre sud', 'desc': 'Le nord du BRÉSIL est plus proche du Canada que de son propre sud.'}, 'de': {'title': 'BRASILIENS Norden liegt näher an Kanada als am eigenen Süden', 'desc': 'BRASILIENS Norden liegt näher an Kanada als am eigenen Süden.'}, 'ar': {'title': 'شمال البرازيل أقرب إلى كندا من جنوبها', 'desc': 'شمال البرازيل أقرب إلى كندا من جنوبها.'}, 'ja': {'title': 'ブラジルの北端は自国の南端よりカナダに近い', 'desc': 'ブラジルの北端は自国の南端よりカナダに近い.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-095-brazil-canada", title=META["title"], seed=295, music=[(0, "curious"), (3, "drive")], emphasis={"Brazil", "Canada", "closer", "half"})
