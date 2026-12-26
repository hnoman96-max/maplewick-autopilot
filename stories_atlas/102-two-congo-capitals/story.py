"""Two CAPITAL Cities, One River, No Bridge. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Kinshasa (4.32 S 15.31 E) and Brazzaville (4.26 S 15.28 E) face each other across the Congo River; the closest pair of capitals apart from Rome and Vatican City; no bridge, main crossing by ferry or speedboat; about 15 million people or more together (Wikipedia 'Kinshasa-Brazzaville', 'Brazzaville-Kinshasa Bridge'; Culture Trip). Dots spread slightly for readability.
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


from maps import Geo  # noqa: E402
KIN, BZV = (15.33, -4.36), (15.24, -4.22)
# the river itself, from the Natural Earth centre line
RIV = [(float(a), float(b)) for n, r in Geo.get().rivers if n == "Congo" for a, b in __import__("numpy").degrees(r) if 12.9 < a < 17.6 and b < -1.0]
SEA = PAL["ocean"]
S = [
 ("Two capital cities face each other across one river.", {"cam": [(18, -2, 1.6), (15.3, -4.3, 9.0)], "move": 2.8, "hl": {"COD": (O, 245), "COG": (B, 245)}, "dots": [(*KIN, R, 1.6), (*BZV, W, 1.6)]}),
 ("This is Kinshasa, and this is Brazzaville. Apart from Rome and Vatican City, no two capitals are closer.", {"flat": {"cam": (15.3, -4.3, 26000)}, "lines": [(RIV, SEA, 34, -9, 1)], "hl": {"COD": (O, 245), "COG": (B, 245)}, "dots": [(*KIN, R, 0.2), (*BZV, R, 1.2)], "labels": [(15.45, -4.62, "Kinshasa", 0.3), (15.1, -4.06, "Brazzaville", 1.3)]}),
 ("They belong to two different countries with almost the same name: the DR Congo, and the Republic of the Congo.", {"flat": {"cam": (20, -3, 1900)}, "hl": {"COD": (O, 245), "COG": (B, 245)}, "labels": [(23.5, -4.2, "DR Congo", 3.0), (14.6, 1.0, "Rep. of the Congo", 4.2)]}),
 ("More than fifteen million people live here. But there's still no bridge, so most people cross by boat.", {"flat": {"cam": [(15.3, -4.3, 9000), (15.3, -4.3, 22000)], "move": 3.5}, "lines": [(RIV, SEA, 26, -9, 1)], "hl": {"COD": (O, 245), "COG": (B, 245)}, "dots": [(*KIN, R, 0.0), (*BZV, R, 0.0)], "text": [("big", "15 million+", 0.6, Y), ("pill", "NO BRIDGE", 2.8, R)]}),
 ("Did you know there are two Congos?", {"cam": [(18, -2, 2.2), (18, 2, 1.0)], "move": 2.0, "hl": {"COD": (O, 245), "COG": (B, 245)}, "text": [("title", "TWO CONGOS", 0.1, Y)]}),
]
META = {'title': 'Two CAPITAL Cities, One River, No Bridge', 'desc': 'Kinshasa and Brazzaville are the capitals of two different countries, and they face each other across the Congo River. Apart from Rome and Vatican City, no two capitals are closer, but there is still no bridge between them.', 'sources': "Wikipedia ('Kinshasa–Brazzaville', 'Brazzaville–Kinshasa Bridge'); Culture Trip.", 'tags': ['kinshasa', 'brazzaville', 'congo', 'capital cities', 'congo river'], 'cover': {'line': 1, 'off': 2.0, 'text': ['2 CAPITALS,', '1 RIVER'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Dos CAPITALES, un río y ningún puente', 'desc': 'Kinsasa y Brazzaville están frente a frente en el río Congo.', 'lines': ['Dos capitales se miran de frente, separadas por un río.', 'Esta es Kinsasa, y esta es Brazzaville. Aparte de Roma y Ciudad del Vaticano, no hay dos capitales más cercanas.', 'Pertenecen a dos países distintos con casi el mismo nombre: la República Democrática del Congo y la República del Congo.', 'Aquí viven más de quince millones de personas. Pero aún no hay puente, así que la mayoría cruza en barco.', '¿Sabías que hay dos Congos?']}, 'pt': {'title': 'Duas CAPITAIS, um rio e nenhuma ponte', 'desc': 'Kinshasa e Brazzaville ficam frente a frente no rio Congo.', 'lines': ['Duas capitais ficam frente a frente, separadas por um rio.', 'Esta é Kinshasa, e esta é Brazzaville. Tirando Roma e a Cidade do Vaticano, não há duas capitais mais próximas.', 'Elas pertencem a dois países diferentes com quase o mesmo nome: a República Democrática do Congo e a República do Congo.', 'Mais de quinze milhões de pessoas moram aqui. Mas ainda não há ponte, então a maioria atravessa de barco.', 'Você sabia que existem dois Congos?']}, 'hi': {'title': 'दो राजधानियाँ, एक नदी, और कोई पुल नहीं', 'desc': 'किंशासा और ब्राज़ाविल कांगो नदी के आर-पार आमने-सामने हैं।', 'lines': ['दो राजधानियाँ एक ही नदी के आर-पार आमने-सामने हैं।', 'यह किंशासा है, और यह ब्राज़ाविल। रोम और वेटिकन सिटी को छोड़कर, कोई दो राजधानियाँ इससे ज़्यादा पास नहीं हैं।', 'ये लगभग एक जैसे नाम वाले दो अलग देशों की हैं: कांगो लोकतांत्रिक गणराज्य और कांगो गणराज्य।', 'यहाँ डेढ़ करोड़ से ज़्यादा लोग रहते हैं। लेकिन अभी भी कोई पुल नहीं है, इसलिए ज़्यादातर लोग नाव से पार करते हैं।', 'क्या आप जानते थे कि कांगो दो हैं?']}, 'id': {'title': 'Dua IBU KOTA, Satu Sungai, Tanpa Jembatan', 'desc': 'Kinshasa dan Brazzaville saling berhadapan di Sungai Kongo.', 'lines': ['Dua ibu kota saling berhadapan di seberang satu sungai.', 'Ini Kinshasa, dan ini Brazzaville. Selain Roma dan Kota Vatikan, tidak ada dua ibu kota yang lebih dekat.', 'Keduanya milik dua negara berbeda dengan nama hampir sama: Republik Demokratik Kongo dan Republik Kongo.', 'Lebih dari lima belas juta orang tinggal di sini. Tapi belum ada jembatan, jadi kebanyakan orang menyeberang dengan perahu.', 'Tahukah kamu ada dua Kongo?']}, 'fr': {'title': 'Deux CAPITALES, un fleuve, aucun pont', 'desc': 'Deux CAPITALES, un fleuve, aucun pont.'}, 'de': {'title': 'Zwei HAUPTSTÄDTE, ein Fluss, keine Brücke', 'desc': 'Zwei HAUPTSTÄDTE, ein Fluss, keine Brücke.'}, 'ar': {'title': 'عاصمتان ونهر واحد بلا جسر', 'desc': 'عاصمتان ونهر واحد بلا جسر.'}, 'ja': {'title': '2つの首都、1つの川、橋はなし', 'desc': '2つの首都、1つの川、橋はなし.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-102-two-congo-capitals", title=META["title"], seed=302, music=[(0, "curious"), (3, "drive")], emphasis={"Kinshasa", "Brazzaville", "bridge", "two"})
