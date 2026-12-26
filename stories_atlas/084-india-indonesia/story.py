"""India Is Less Than 200 km From INDONESIA. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Great Nicobar (India) to the Indonesian islands off Sumatra ~145-180 km depending on the point (Wikipedia 'Indira Point' 145 km to Rondo; own check 181 km to Sumatra). Great Nicobar to mainland India ~1,590 km (own calculation from Natural Earth).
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


NIC, SUM, IND_E = (93.85, 6.8), (95.22, 5.89), (79.84, 10.32)
S = [
 ("India is less than two hundred kilometers from Indonesia.", {"flat": {"cam": (92, 9, 1150)}, "hl": {"IND": (O, 240), "IDN": (R, 230)}, "labels": [(79.5, 15, "India", 0.1), (102, -1.0, "Indonesia", 0.1)], "dots": [(*NIC, Y, 0.3)]}),
 ("Not from the mainland, but from here: Great Nicobar, India's southernmost island.", {"flat": {"cam": [(90, 10, 1300), (94.2, 7.0, 7000)], "move": 3.4}, "hl": {"IND": (O, 240), "IDN": (R, 230)}, "dots": [(*NIC, Y, 0.0)], "labels": [(93.8, 7.6, "Great Nicobar", 1.6)]}),
 ("Across the water is Sumatra, one of Indonesia's biggest islands.", {"flat": {"cam": (95.2, 5.9, 7500)}, "hl": {"IND": (O, 240), "IDN": (R, 230)}, "dots": [(*NIC, Y, 0.0), (*SUM, B, 1.4)], "labels": [(96.2, 4.6, "Sumatra", 0.6)], "lines": [([NIC, SUM], Y, 9, 0.4, 1.2)], "text": [("big", "< 200 km", 1.4, Y)]}),
 ("Mainland India is about eight times further away.", {"flat": {"cam": (88, 9, 1900)}, "hl": {"IND": (O, 240), "IDN": (R, 230)}, "dots": [(*NIC, Y, 0.0), (*IND_E, W, 1.4)], "lines": [([NIC, IND_E], W, 9, 0.2, 1.4), ([NIC, SUM], Y, 9, 0.0, 0.01)], "text": [("big", "~1,600 km", 1.2, W)]}),
 ("Did you know they were almost neighbors?", {"cam": [(92, 8, 4.0), (90, 10, 1.0)], "move": 2.2, "hl": {"IND": (O, 240), "IDN": (R, 230)}, "text": [("title", "SEA NEIGHBORS", 0.1, Y)]}),
]
META = {'title': 'India Is Less Than 200 km From INDONESIA', 'desc': "Great Nicobar, India's southernmost island, lies less than 200 km from Sumatra in Indonesia. Mainland India is about 1,600 km away.", 'sources': "Wikipedia ('Indira Point', 'Great Nicobar Island'); distances calculated from Natural Earth coastlines.", 'tags': ['india', 'indonesia', 'nicobar', 'sumatra', 'islands', 'map facts'], 'cover': {'line': 0, 'off': 2.4, 'text': ['INDIA IS NEXT TO', 'INDONESIA?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'India está a menos de 200 km de INDONESIA', 'desc': 'La isla Gran Nicobar está muy cerca de Sumatra.', 'lines': ['India está a menos de doscientos kilómetros de Indonesia.', 'No desde el continente, sino desde aquí: Gran Nicobar, la isla más al sur de India.', 'Al otro lado del agua está Sumatra, una de las islas más grandes de Indonesia.', 'La India continental está unas ocho veces más lejos.', '¿Sabías que eran casi vecinos?']}, 'pt': {'title': 'A Índia fica a menos de 200 km da INDONÉSIA', 'desc': 'A ilha Grande Nicobar fica bem perto de Sumatra.', 'lines': ['A Índia fica a menos de duzentos quilômetros da Indonésia.', 'Não do continente, mas daqui: Grande Nicobar, a ilha mais ao sul da Índia.', 'Do outro lado da água está Sumatra, uma das maiores ilhas da Indonésia.', 'A Índia continental fica cerca de oito vezes mais longe.', 'Você sabia que eles eram quase vizinhos?']}, 'hi': {'title': 'भारत इंडोनेशिया से 200 किमी से भी कम दूर है', 'desc': 'ग्रेट निकोबार द्वीप सुमात्रा के बहुत पास है।', 'lines': ['भारत इंडोनेशिया से दो सौ किलोमीटर से भी कम दूर है।', 'मुख्य भूमि से नहीं, बल्कि यहाँ से: ग्रेट निकोबार, भारत का सबसे दक्षिणी द्वीप।', 'पानी के उस पार सुमात्रा है, इंडोनेशिया के सबसे बड़े द्वीपों में से एक।', 'भारत की मुख्य भूमि इससे लगभग आठ गुना दूर है।', 'क्या आप जानते थे कि ये लगभग पड़ोसी हैं?']}, 'id': {'title': 'India Berjarak Kurang dari 200 km dari INDONESIA', 'desc': 'Pulau Nikobar Besar sangat dekat dengan Sumatra.', 'lines': ['India berjarak kurang dari dua ratus kilometer dari Indonesia.', 'Bukan dari daratan utamanya, tapi dari sini: Nikobar Besar, pulau paling selatan India.', 'Di seberang lautnya ada Sumatra, salah satu pulau terbesar Indonesia.', 'Daratan utama India letaknya sekitar delapan kali lebih jauh.', 'Tahukah kamu mereka hampir bertetangga?']}, 'fr': {'title': "L'Inde est à moins de 200 km de l'INDONÉSIE", 'desc': "L'Inde est à moins de 200 km de l'INDONÉSIE."}, 'de': {'title': 'Indien ist weniger als 200 km von INDONESIEN entfernt', 'desc': 'Indien ist weniger als 200 km von INDONESIEN entfernt.'}, 'ar': {'title': 'الهند تبعد أقل من 200 كم عن إندونيسيا', 'desc': 'الهند تبعد أقل من 200 كم عن إندونيسيا.'}, 'ja': {'title': 'インドはインドネシアから200km未満', 'desc': 'インドはインドネシアから200km未満.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-084-india-indonesia", title=META["title"], seed=284, music=[(0, "curious"), (3, "wonder")], emphasis={"India", "Indonesia", "Nicobar", "Sumatra"})
