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
 ("These two capital cities have no bridge between them.", {"cam": [(16, -3, 3.0), (15.3, -4.3, 10.0)], "move": 1.5, "hl": {"COD": (O, 245), "COG": (B, 245)}, "dots": [(*KIN, R, 0.3), (*BZV, W, 0.3)]}),
 ("Kinshasa and Brazzaville face each other across one river, in two different countries.", {"flat": {"cam": (15.3, -4.3, 26000)}, "lines": [(RIV, SEA, 34, -9, 1)], "hl": {"COD": (O, 245), "COG": (B, 245)}, "dots": [(*KIN, R, 0.2), (*BZV, R, 0.7)], "labels": [(15.45, -4.62, "Kinshasa", 0.3), (15.1, -4.06, "Brazzaville", 0.8)]}),
 ("And both countries are called Congo: the DR Congo, and the Republic of the Congo.", {"flat": {"cam": (20, -3, 1900)}, "hl": {"COD": (O, 245), "COG": (B, 245)}, "labels": [(23.5, -4.2, "DR Congo", 2.0), (14.6, 1.0, "Rep. of the Congo", 3.0)]}),
 ("More than fifteen million people live here, but most who cross still go by boat.", {"flat": {"cam": [(15.3, -4.3, 9000), (15.3, -4.3, 22000)], "move": 3.5}, "lines": [(RIV, SEA, 26, -9, 1)], "hl": {"COD": (O, 245), "COG": (B, 245)}, "dots": [(*KIN, R, 0.0), (*BZV, R, 0.0)], "text": [("big", "15 million+", 0.6, Y), ("pill", "NO BRIDGE", 2.8, R)]}),
 ("Should they finally build a bridge?", {"cam": [(18, -2, 2.2), (18, 2, 1.0)], "move": 2.0, "hl": {"COD": (O, 245), "COG": (B, 245)}, "text": [("title", "TWO CONGOS", 0.1, Y)]}),
]
META = {'title': 'Two CAPITAL Cities, One River, No Bridge', 'desc': 'Kinshasa and Brazzaville are the capitals of two different countries, and they face each other across the Congo River. Apart from Rome and Vatican City, no two capitals are closer, but there is still no bridge between them.', 'sources': "Wikipedia ('Kinshasa–Brazzaville', 'Brazzaville–Kinshasa Bridge'); Culture Trip.", 'tags': ['kinshasa', 'brazzaville', 'congo', 'capital cities', 'congo river'], 'cover': {'line': 1, 'off': 2.0, 'text': ['2 CAPITALS,', 'NO BRIDGE'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Dos CAPITALES, un río y ningún puente', 'desc': 'Kinsasa y Brazzaville están frente a frente en el río Congo.', 'lines': ['Entre estas dos capitales no hay ningún puente.', 'Kinsasa y Brazzaville están frente a frente en un mismo río, en dos países distintos.', 'Y los dos países se llaman Congo: la República Democrática del Congo y la República del Congo.', 'Aquí viven más de quince millones de personas, pero la mayoría de los que cruzan aún van en barco.', '¿Deberían construir por fin un puente?']}, 'pt': {'title': 'Duas CAPITAIS, um rio e nenhuma ponte', 'desc': 'Kinshasa e Brazzaville ficam frente a frente no rio Congo.', 'lines': ['Não há nenhuma ponte entre estas duas capitais.', 'Kinshasa e Brazzaville ficam frente a frente no mesmo rio, em dois países diferentes.', 'E os dois países se chamam Congo: a República Democrática do Congo e a República do Congo.', 'Mais de quinze milhões de pessoas vivem aqui, mas a maioria de quem atravessa ainda vai de barco.', 'Eles deveriam finalmente construir uma ponte?']}, 'hi': {'title': 'दो राजधानियाँ, एक नदी, और कोई पुल नहीं', 'desc': 'किंशासा और ब्राज़ाविल कांगो नदी के आर-पार आमने-सामने हैं।', 'lines': ['इन दो राजधानियों के बीच कोई पुल नहीं है।', 'किंशासा और ब्राज़ाविल एक ही नदी के आमने-सामने हैं, दो अलग देशों में।', 'और दोनों देशों का नाम कांगो है: कांगो लोकतांत्रिक गणराज्य, और कांगो गणराज्य।', 'यहाँ डेढ़ करोड़ से ज़्यादा लोग रहते हैं, लेकिन पार जाने वाले ज़्यादातर लोग अब भी नाव से जाते हैं।', 'क्या अब उन्हें पुल बना लेना चाहिए?']}, 'id': {'title': 'Dua IBU KOTA, Satu Sungai, Tanpa Jembatan', 'desc': 'Kinshasa dan Brazzaville saling berhadapan di Sungai Kongo.', 'lines': ['Tidak ada jembatan di antara dua ibu kota ini.', 'Kinshasa dan Brazzaville berhadapan di satu sungai, di dua negara berbeda.', 'Dan keduanya bernama Kongo: Republik Demokratik Kongo, dan Republik Kongo.', 'Lebih dari lima belas juta orang tinggal di sini, tapi kebanyakan yang menyeberang masih naik perahu.', 'Haruskah mereka akhirnya membangun jembatan?']}, 'fr': {'title': 'Deux CAPITALES, un fleuve, aucun pont', 'desc': 'Deux CAPITALES, un fleuve, aucun pont.'}, 'de': {'title': 'Zwei HAUPTSTÄDTE, ein Fluss, keine Brücke', 'desc': 'Zwei HAUPTSTÄDTE, ein Fluss, keine Brücke.'}, 'ar': {'title': 'عاصمتان ونهر واحد بلا جسر', 'desc': 'عاصمتان ونهر واحد بلا جسر.'}, 'ja': {'title': '2つの首都、1つの川、橋はなし', 'desc': '2つの首都、1つの川、橋はなし.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-102-two-congo-capitals", title=META["title"], seed=302, music=[(0, "curious"), (3, "drive")], emphasis={"Kinshasa", "Brazzaville", "bridge", "two"})
