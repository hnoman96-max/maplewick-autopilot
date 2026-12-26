"""Sail STRAIGHT From Pakistan to Russia Without Hitting Land. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Longest straight-line path over water: Sonmiani, Pakistan to Karaginsky District, Kamchatka, Russia, 32,090 km (Chabukswar & Mukherjee 2018, arXiv 1804.07389; own great-circle check 32,091 km). Passes between Africa and Madagascar and between Antarctica and Tierra del Fuego.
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


PAK, KAM = (66.67, 25.28), (162.23, 58.62)
RT = gc(PAK, KAM, 160, long=True)
S = [
 ("You could sail in a straight line from Pakistan to Russia without touching land.", {"flat": {"cam": (-45, 0, 172)}, "hl": {"PAK": (G, 240), "RUS": (R, 220)}, "dots": [(*PAK, Y, 0.0)], "lines": [(RT, Y, 9, 0.2, 3.6)]}),
 ("The path slips between Africa and Madagascar,", {"cam": (47, -8, 2.0), "hl": {"PAK": (G, 240), "MDG": (O, 235)}, "dots": [(*PAK, Y, 0.0)], "lines": [(RT[:45], Y, 10, 0.0, 2.2)], "labels": [(48, -19, "Madagascar", 0.8)]}),
 ("then between South America and Antarctica, and up across the whole Pacific.", {"cam": [(-45, -50, 1.8), (-120, -10, 1.3)], "move": 4.2, "hl": {"ATA": (W, 240), "ARG": (B, 220), "CHL": (B, 220)}, "lines": [(RT[56:128], Y, 10, 0.0, 3.6)]}),
 ("That's more than thirty-two thousand kilometers. It looks curved on a flat map, but on a globe, you'd never turn the wheel.", {"flat": {"cam": (-45, 0, 172)}, "hl": {"PAK": (G, 240), "RUS": (R, 220)}, "lines": [(RT, Y, 9, 0.0, 0.01)], "dots": [(*PAK, Y, 0.0), (*KAM, R, 0.0)], "text": [("big", "32,090 km", 1.0, Y), ("sub", "one straight line", 1.6, None)]}),
 ("Would you take that trip?", {"cam": [(-150, 20, 1.4), (-60, 0, 1.0)], "move": 2.4, "text": [("title", "NEVER TURN", 0.1, Y)]}),
]
META = {'title': 'Sail STRAIGHT From Pakistan to Russia Without Hitting Land', 'desc': 'The longest straight line you can sail on Earth runs about 32,090 km from Pakistan to Kamchatka in Russia. It passes between Africa and Madagascar, then between South America and Antarctica.', 'sources': "Chabukswar & Mukherjee (2018), 'Longest Straight Line Paths on Water or Land on the Earth'; great-circle distance recalculated.", 'tags': ['pakistan', 'russia', 'ocean', 'sailing', 'great circle', 'map facts'], 'cover': {'line': 0, 'off': 4.0, 'text': ['SAIL STRAIGHT:', 'PAKISTAN TO RUSSIA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Navega en LÍNEA RECTA de Pakistán a Rusia sin tocar tierra', 'desc': 'La línea recta más larga por mar: unos 32.090 km.', 'lines': ['Podrías navegar en línea recta desde Pakistán hasta Rusia sin tocar tierra.', 'La ruta pasa entre África y Madagascar,', 'luego entre Sudamérica y la Antártida, y sube por todo el Pacífico.', 'Son más de treinta y dos mil kilómetros. Parece curva en un mapa plano, pero en un globo nunca girarías el timón.', '¿Harías ese viaje?']}, 'pt': {'title': 'Navegue em LINHA RETA do Paquistão à Rússia sem tocar terra', 'desc': 'A linha reta mais longa por mar: cerca de 32.090 km.', 'lines': ['Você poderia navegar em linha reta do Paquistão até a Rússia sem tocar em terra.', 'A rota passa entre a África e Madagascar,', 'depois entre a América do Sul e a Antártida, e sobe por todo o Pacífico.', 'São mais de trinta e dois mil quilômetros. Parece curva num mapa plano, mas num globo você nunca viraria o leme.', 'Você faria essa viagem?']}, 'hi': {'title': 'पाकिस्तान से रूस तक सीधी रेखा में समुद्री सफ़र', 'desc': 'समुद्र पर सबसे लंबी सीधी रेखा: लगभग 32,090 किमी।', 'lines': ['आप पाकिस्तान से रूस तक एक सीधी रेखा में, ज़मीन छुए बिना, जहाज़ चला सकते हैं।', 'रास्ता अफ़्रीका और मेडागास्कर के बीच से निकलता है,', 'फिर दक्षिण अमेरिका और अंटार्कटिका के बीच से, और पूरे प्रशांत के पार ऊपर।', 'यह बत्तीस हज़ार किलोमीटर से ज़्यादा है। सपाट नक्शे पर यह मुड़ा दिखता है, लेकिन ग्लोब पर आपको कभी मुड़ना नहीं पड़ेगा।', 'क्या आप यह सफ़र करेंगे?']}, 'id': {'title': 'Berlayar LURUS dari Pakistan ke Rusia Tanpa Menyentuh Daratan', 'desc': 'Garis lurus terpanjang di laut: sekitar 32.090 km.', 'lines': ['Kamu bisa berlayar lurus dari Pakistan ke Rusia tanpa menyentuh daratan.', 'Jalurnya lewat di antara Afrika dan Madagaskar,', 'lalu di antara Amerika Selatan dan Antarktika, dan naik melintasi seluruh Pasifik.', 'Jaraknya lebih dari tiga puluh dua ribu kilometer. Di peta datar terlihat melengkung, tapi di globe kamu tak perlu berbelok.', 'Mau mencoba perjalanan itu?']}, 'fr': {'title': 'Naviguer TOUT DROIT du Pakistan à la Russie sans toucher terre', 'desc': 'Naviguer TOUT DROIT du Pakistan à la Russie sans toucher terre.'}, 'de': {'title': 'GERADEAUS von Pakistan nach Russland segeln, ohne Land zu berühren', 'desc': 'GERADEAUS von Pakistan nach Russland segeln, ohne Land zu berühren.'}, 'ar': {'title': 'أبحر في خط مستقيم من باكستان إلى روسيا دون لمس اليابسة', 'desc': 'أبحر في خط مستقيم من باكستان إلى روسيا دون لمس اليابسة.'}, 'ja': {'title': 'パキスタンからロシアまで一直線に航海できる', 'desc': 'パキスタンからロシアまで一直線に航海できる.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-083-longest-sail", title=META["title"], seed=283, music=[(0, "wonder"), (3, "drive")], emphasis={"straight", "Pakistan", "Russia", "globe"})
