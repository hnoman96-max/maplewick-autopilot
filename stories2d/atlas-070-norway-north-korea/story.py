"""Only ONE Country Separates Norway and North Korea. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Russia borders both Norway (~196-198 km) and North Korea (~17 km); it is the only country between them (Brilliant Maps; Big Think; Wikipedia).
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


NK, NO = (130.6, 42.4), (30.2, 69.6)
S = [
 ("Only one country separates Norway from North Korea.", {"cam": (80, 62, 1.15), "hl": {"NOR": (B, 255), "PRK": (R, 255)}, "labels": [(15, 64, "Norway", 0.2), (127, 40, "North Korea", 0.5)]}),
 ("Russia. It's so wide that it touches both of them.", {"cam": (80, 62, 1.15), "hl": {"NOR": (B, 255), "PRK": (R, 255), "RUS": (Y, 220)}, "text": [("title", "RUSSIA", 0.3, Y)]}),
 ("In the Arctic, it shares a border of nearly two hundred kilometers with Norway.", {"cam": (29, 69.4, 9.0), "hl": {"NOR": (B, 255), "RUS": (Y, 220)}, "dots": [(*NO, O, 0.4)], "text": [("big", "~198 km", 1.4, B)]}),
 ("And on the Pacific side, it meets North Korea along just seventeen kilometers.", {"cam": (130.6, 42.4, 16.0), "hl": {"PRK": (R, 255), "RUS": (Y, 220), "CHN": ("#e9dcc0", 255)}, "dots": [(*NK, O, 0.4)], "labels": [(129.2, 41.7, "North Korea", 0.4), (132.2, 43.6, "Russia", 0.8)], "text": [("big", "~17 km", 1.6, R)]}),
 ("Would you make that road trip?", {"cam": [(110, 55, 1.3), (80, 62, 1.0)], "move": 2.0, "hl": {"NOR": (B, 255), "PRK": (R, 255), "RUS": (Y, 220)}, "text": [("title", "NEIGHBORS, ALMOST", 0.1, Y)]}),
]
META = {'title': 'Only ONE Country Separates Norway and North Korea', 'desc': 'Russia borders both Norway, along about 198 km in the Arctic, and North Korea, along about 17 km near the Pacific. It is the only country between them.', 'sources': "Brilliant Maps; Norwegian Police (border length); Wikipedia ('North Korea-Russia border').", 'tags': ['norway', 'north korea', 'russia', 'borders', 'neighbors', 'map facts'], 'cover': {'line': 1, 'off': 1.6, 'text': ['NORWAY TO N. KOREA', '1 COUNTRY APART'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Solo UN país separa Noruega de Corea del Norte', 'desc': 'Rusia limita con Noruega y con Corea del Norte.', 'lines': ['Solo un país separa a Noruega de Corea del Norte.', 'Rusia. Es tan ancha que toca a los dos.', 'En el Ártico comparte con Noruega una frontera de casi doscientos kilómetros.', 'Y del lado del Pacífico se encuentra con Corea del Norte a lo largo de solo diecisiete kilómetros.', '¿Harías ese viaje por carretera?']}, 'pt': {'title': 'Só UM país separa a Noruega da Coreia do Norte', 'desc': 'A Rússia faz fronteira com a Noruega e com a Coreia do Norte.', 'lines': ['Só um país separa a Noruega da Coreia do Norte.', 'A Rússia. Ela é tão larga que toca os dois.', 'No Ártico, ela divide com a Noruega uma fronteira de quase duzentos quilômetros.', 'E no lado do Pacífico, ela encontra a Coreia do Norte ao longo de apenas dezessete quilômetros.', 'Você faria essa viagem de carro?']}, 'hi': {'title': 'नॉर्वे और उत्तर कोरिया के बीच सिर्फ़ एक देश है', 'desc': 'रूस की सीमा नॉर्वे और उत्तर कोरिया दोनों से लगती है।', 'lines': ['नॉर्वे और उत्तर कोरिया के बीच सिर्फ़ एक ही देश है।', 'रूस। यह इतना चौड़ा है कि दोनों को छूता है।', 'आर्कटिक में इसकी नॉर्वे के साथ लगभग दो सौ किलोमीटर लंबी सीमा है।', 'और प्रशांत की तरफ़ यह सिर्फ़ सत्रह किलोमीटर तक उत्तर कोरिया से मिलता है।', 'क्या आप यह सड़क यात्रा करेंगे?']}, 'id': {'title': 'Hanya SATU Negara Memisahkan Norwegia dan Korea Utara', 'desc': 'Rusia berbatasan dengan Norwegia dan Korea Utara.', 'lines': ['Hanya satu negara yang memisahkan Norwegia dari Korea Utara.', 'Rusia. Negara ini begitu lebar hingga menyentuh keduanya.', 'Di Arktik, Rusia berbagi perbatasan hampir dua ratus kilometer dengan Norwegia.', 'Dan di sisi Pasifik, Rusia bertemu Korea Utara di sepanjang tujuh belas kilometer saja.', 'Maukah kamu melakukan perjalanan darat itu?']}, 'fr': {'title': 'Un SEUL pays sépare la Norvège de la Corée du Nord', 'desc': 'Un SEUL pays sépare la Norvège de la Corée du Nord.'}, 'de': {'title': 'Nur EIN Land trennt Norwegen von Nordkorea', 'desc': 'Nur EIN Land trennt Norwegen von Nordkorea.'}, 'ar': {'title': 'دولة واحدة فقط تفصل النرويج عن كوريا الشمالية', 'desc': 'دولة واحدة فقط تفصل النرويج عن كوريا الشمالية.'}, 'ja': {'title': 'ノルウェーと北朝鮮の間にある国は1つだけ', 'desc': 'ノルウェーと北朝鮮の間にある国は1つだけ.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-070-norway-north-korea", title=META["title"], seed=270, music=[(0, "drive"), (3, "curious")], emphasis={"Russia", "Norway", "Korea", "seventeen"})
