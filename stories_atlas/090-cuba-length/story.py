"""CUBA Is as Long as New York to Chicago. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Cuba ~1,200-1,250 km long (Wikipedia 'Geography of Cuba'; own end-to-end check 1,130 km); New York-Chicago 1,146 km great circle. Key West to Cuba ~150 km. Largest island in the Caribbean.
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


NYC, CHI, CW, CE = (-73.98, 40.75), (-87.63, 41.88), (-84.89, 21.86), (-74.14, 20.23)
S = [
 ("Cuba is about as long as the distance from New York to Chicago.", {"flat": {"cam": (-80, 36.5, 1500)}, "hl": {"CUB": (R, 240)}, "dots": [(*NYC, Y, 0.0), (*CHI, Y, 0.0)], "labels": [(-75, 37.6, "New York", 0.1), (-87.3, 38.6, "Chicago", 0.1), (-79, 23.6, "Cuba", 0.1)], "lines": [([NYC, CHI], Y, 10, 0.6, 1.6)]}),
 ("From tip to tip, it's more than eleven hundred kilometers.", {"flat": {"cam": (-79.6, 21.8, 4300)}, "hl": {"CUB": (R, 240)}, "dots": [(*CW, Y, 0.0), (*CE, Y, 1.6)], "lines": [([CW, CE], Y, 10, 0.2, 1.6)], "text": [("big", "1,100+ km", 1.2, Y)]}),
 ("That makes it by far the longest island in the Caribbean.", {"flat": {"cam": (-75, 19.5, 2300)}, "hl": {"CUB": (R, 240), "HTI": (B, 210), "DOM": (B, 210), "JAM": (G, 220), "PRI": (O, 220)}, "text": [("pill", "#1 IN THE CARIBBEAN", 0.8, Y)]}),
 ("And its coast is only about a hundred and fifty kilometers from Key West, in Florida.", {"flat": {"cam": (-81.6, 24.2, 7000)}, "hl": {"CUB": (R, 240), "USA": (B, 220)}, "dots": [(-81.78, 24.55, Y, 0.0), (-82.1, 23.19, Y, 1.4)], "labels": [(-81.6, 24.75, "Key West", 0.2)], "lines": [([(-81.78, 24.55), (-82.1, 23.19)], Y, 10, 0.4, 1.2)], "text": [("big", "~150 km", 1.6, Y)]}),
 ("Did you think Cuba was this long?", {"cam": [(-79, 22, 4.5), (-80, 25, 1.0)], "move": 2.2, "hl": {"CUB": (R, 240)}, "text": [("title", "CUBA IS LONG", 0.1, Y)]}),
]
META = {'title': 'CUBA Is as Long as New York to Chicago', 'desc': 'Cuba stretches more than 1,100 km from tip to tip, about the distance from New York to Chicago. It is the longest island in the Caribbean and lies about 150 km from Key West, Florida.', 'sources': "Wikipedia ('Geography of Cuba'); distances calculated from Natural Earth coastlines.", 'tags': ['cuba', 'new york', 'chicago', 'caribbean', 'florida', 'map facts'], 'cover': {'line': 0, 'off': 2.6, 'text': ['CUBA = NEW YORK', 'TO CHICAGO'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'CUBA es tan larga como de Nueva York a Chicago', 'desc': 'Mide más de 1.100 km de punta a punta.', 'lines': ['Cuba es casi tan larga como la distancia de Nueva York a Chicago.', 'De punta a punta, son más de mil cien kilómetros.', 'Eso la convierte, por mucho, en la isla más larga del Caribe.', 'Y su costa está a solo unos ciento cincuenta kilómetros de Cayo Hueso, en Florida.', '¿Pensabas que Cuba era tan larga?']}, 'pt': {'title': 'CUBA é tão comprida quanto de Nova York a Chicago', 'desc': 'São mais de 1.100 km de ponta a ponta.', 'lines': ['Cuba é quase tão comprida quanto a distância de Nova York a Chicago.', 'De ponta a ponta, são mais de mil e cem quilômetros.', 'Isso faz dela, de longe, a ilha mais comprida do Caribe.', 'E seu litoral fica a apenas uns cento e cinquenta quilômetros de Key West, na Flórida.', 'Você achava que Cuba era tão comprida?']}, 'hi': {'title': 'क्यूबा न्यूयॉर्क से शिकागो जितना लंबा है', 'desc': 'एक सिरे से दूसरे सिरे तक 1,100 किमी से ज़्यादा।', 'lines': ['क्यूबा लगभग उतना ही लंबा है जितनी न्यूयॉर्क से शिकागो की दूरी।', 'एक सिरे से दूसरे सिरे तक यह ग्यारह सौ किलोमीटर से ज़्यादा है।', 'यह इसे कैरिबियन का सबसे लंबा द्वीप बनाता है, काफ़ी अंतर से।', 'और इसका तट फ़्लोरिडा के की वेस्ट से सिर्फ़ लगभग डेढ़ सौ किलोमीटर दूर है।', 'क्या आपने सोचा था कि क्यूबा इतना लंबा है?']}, 'id': {'title': 'KUBA Sepanjang Jarak New York ke Chicago', 'desc': 'Lebih dari 1.100 km dari ujung ke ujung.', 'lines': ['Panjang Kuba kira-kira sama dengan jarak New York ke Chicago.', 'Dari ujung ke ujung, lebih dari seribu seratus kilometer.', 'Itu menjadikannya pulau terpanjang di Karibia, jauh di atas yang lain.', 'Dan pesisirnya hanya sekitar seratus lima puluh kilometer dari Key West, Florida.', 'Pernah mengira Kuba sepanjang ini?']}, 'fr': {'title': 'CUBA est aussi longue que New York-Chicago', 'desc': 'CUBA est aussi longue que New York-Chicago.'}, 'de': {'title': 'KUBA ist so lang wie New York bis Chicago', 'desc': 'KUBA ist so lang wie New York bis Chicago.'}, 'ar': {'title': 'كوبا بطول المسافة من نيويورك إلى شيكاغو', 'desc': 'كوبا بطول المسافة من نيويورك إلى شيكاغو.'}, 'ja': {'title': 'キューバの長さはニューヨークからシカゴまでと同じ', 'desc': 'キューバの長さはニューヨークからシカゴまでと同じ.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-090-cuba-length", title=META["title"], seed=290, music=[(0, "drive"), (3, "curious")], emphasis={"Cuba", "New", "Chicago", "Caribbean"})
