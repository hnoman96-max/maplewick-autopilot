"""PARIS Is Further North Than All of Japan. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Northernmost Japan on the map 45.5 N; Paris 48.86 N; Sapporo 43.06 N, Marseille 43.30 N (Natural Earth, city coordinates). Sapporo snowfall ~5 m a year (1991-2020 average 479 cm: City of Sapporo snow page, The Weather Network; checked 2026-12-28); cold Siberian air crosses the Sea of Japan (NASA Earth Observatory).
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


PAR, SAP, MAR = (2.35, 48.86), (141.35, 43.06), (5.37, 43.30)
S = [
 ("Paris is further north than all of Japan.", {"flat": {"cam": [(79, 42, 375), (79, 42, 385)]}, "hl": {"FRA": (B, 245), "JPN": (R, 245)}, "lines": [lat(48.86, 2.35, 158, 0.0, 1.4)], "dots": [(*PAR, Y, 0.0)]}),
 ("Follow this line from Paris, and it passes above every Japanese island.", {"flat": {"cam": [(60, 42, 420), (138, 42, 1000)], "move": 3.2}, "hl": {"FRA": (B, 245), "JPN": (R, 245)}, "lines": [lat(48.86, 2.35, 175, -9, 1)], "text": [("pill", "LATITUDE OF PARIS", 1.4, Y)]}),
 ("Even snowy Sapporo is level with Marseille, on the Mediterranean.", {"flat": {"cam": (74, 38, 345)}, "hl": {"FRA": (B, 245), "JPN": (R, 245)}, "lines": [lat(43.2, 5.4, 141.3, 1.2, 1.6, W)], "dots": [(*SAP, R, 0.6), (*MAR, B, 2.4)], "labels": [(133, 47.5, "Sapporo", 0.7), (26, 33, "Marseille", 2.5)]}),
 ("But Sapporo gets almost five meters of snow a year, because icy wind from Siberia picks up moisture over the sea.", {"flat": {"cam": (137, 45, 1250)}, "hl": {"JPN": (R, 245), "RUS": (W, 90)}, "arrow": True, "lines": [([(124 + 1.6 * i, 52.5 - 0.95 * i) for i in range(11)], B, 18, 2.8, 1.8)], "dots": [(*SAP, Y, 0.0)], "text": [("big", "~5 m", 1.4, W), ("sub", "of snow a year", 1.6, W)]}),
 ("Is your city further north than Paris?", {"cam": [(60, 45, 1.6), (40, 40, 1.05)], "move": 2.2, "hl": {"FRA": (B, 245), "JPN": (R, 245)}, "text": [("title", "NORTH OR SOUTH?", 0.1, Y)]}),
]
META = {'title': 'PARIS Is Further North Than All of Japan', 'desc': 'Paris lies at almost 49° north, above every island of Japan. Snowy Sapporo is level with Marseille on the Mediterranean, but cold wind from Siberia brings it almost five meters of snow a year.', 'sources': "Coordinates from Natural Earth; NASA Earth Observatory ('Winter Grips Japan'); Japan Meteorological Agency.", 'tags': ['japan', 'paris', 'sapporo', 'latitude', 'snow'], 'cover': {'line': 0, 'off': 1.6, 'text': ['ALL OF JAPAN IS', 'SOUTH OF PARIS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'PARÍS está más al norte que todo Japón', 'desc': 'Sapporo está a la misma altura que Marsella.', 'lines': ['París está más al norte que todo Japón.', 'Sigue esta línea desde París, y pasa por encima de todas las islas japonesas.', 'Hasta la nevada Sapporo está a la altura de Marsella, en el Mediterráneo.', 'Pero en Sapporo caen casi cinco metros de nieve al año, porque el viento helado de Siberia recoge humedad sobre el mar.', '¿Tu ciudad está más al norte que París?']}, 'pt': {'title': 'PARIS fica mais ao norte que todo o Japão', 'desc': 'Sapporo fica na mesma altura que Marselha.', 'lines': ['Paris fica mais ao norte que todo o Japão.', 'Siga esta linha a partir de Paris, e ela passa acima de todas as ilhas japonesas.', 'Até a nevada Sapporo fica na altura de Marselha, no Mediterrâneo.', 'Mas Sapporo recebe quase cinco metros de neve por ano, porque o vento gelado da Sibéria pega umidade sobre o mar.', 'A sua cidade fica mais ao norte que Paris?']}, 'hi': {'title': 'पेरिस पूरे जापान से ज़्यादा उत्तर में है', 'desc': 'साप्पोरो मार्सेल के बराबर अक्षांश पर है।', 'lines': ['पेरिस पूरे जापान से ज़्यादा उत्तर में है।', 'पेरिस से इस रेखा पर चलिए, यह हर जापानी द्वीप के ऊपर से गुज़रती है।', 'बर्फ़ीला साप्पोरो भी भूमध्य सागर के मार्सेल के बराबर है।', 'लेकिन साप्पोरो में साल में लगभग पाँच मीटर बर्फ़ गिरती है, क्योंकि साइबेरिया की बर्फ़ीली हवा समुद्र से नमी लेती है।', 'क्या आपका शहर पेरिस से ज़्यादा उत्तर में है?']}, 'id': {'title': 'PARIS lebih utara dari seluruh Jepang', 'desc': 'Sapporo sejajar dengan Marseille.', 'lines': ['Paris lebih ke utara daripada seluruh Jepang.', 'Ikuti garis ini dari Paris, dan garisnya lewat di atas semua pulau Jepang.', 'Sapporo yang bersalju pun sejajar dengan Marseille, di Laut Tengah.', 'Tapi Sapporo mendapat hampir lima meter salju setahun, karena angin dingin Siberia membawa uap air dari laut.', 'Apakah kotamu lebih utara dari Paris?']}, 'fr': {'title': 'PARIS est plus au nord que tout le Japon', 'desc': 'PARIS est plus au nord que tout le Japon.'}, 'de': {'title': 'PARIS liegt nördlicher als ganz Japan', 'desc': 'PARIS liegt nördlicher als ganz Japan.'}, 'ar': {'title': 'باريس تقع شمال اليابان بأكملها', 'desc': 'باريس تقع شمال اليابان بأكملها.'}, 'ja': {'title': 'パリは日本のどこよりも北にある', 'desc': 'パリは日本のどこよりも北にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-117-japan-paris", title=META["title"], seed=317, music=[(0, "curious"), (3, "wonder")], emphasis={"Paris", "Japan", "Marseille", "Siberia"})
