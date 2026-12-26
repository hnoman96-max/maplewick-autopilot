"""MADAGASCAR Is More Than Twice the Size of the UK. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Madagascar 587,041 km2 vs United Kingdom ~243,600 km2 (2.4x); length ~1,560-1,600 km (own check 1,559); London-Rome 1,432 km. Fourth-largest island on Earth (Wikipedia; EBSCO; National Geographic Kids).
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


LON, ROM = (-0.12, 51.5), (12.48, 41.9)
S = [
 ("Madagascar is more than twice the size of the United Kingdom.", {"flat": {"cam": (24, 22, 430), "proj": "gall"}, "hl": {"MDG": (O, 240), "GBR": (B, 235)}, "labels": [(44, -32, "Madagascar", 0.1), (-12, 45, "UK", 0.1)]}),
 ("Next to Africa, it looks small. So let's move it to Europe, at its true size.", {"flat": {"cam": [(38, -10, 620), (14, 38, 620)], "move": 4.6, "ghosts": [{"iso": "MDG", "dlon": -42, "dlat": 67, "color": O, "at": 1.4, "dur": 3.0}]}}),
 ("It would stretch further than the distance from London to Rome.", {"flat": {"cam": (6, 48, 1050), "ghosts": [{"iso": "MDG", "dlon": -42, "dlat": 67, "color": O, "at": -9, "dur": 1.0}]}, "dots": [(*LON, Y, 0.3), (*ROM, Y, 1.2)], "labels": [(*LON, "London", 0.3), (*ROM, "Rome", 1.2)], "lines": [([LON, ROM], Y, 9, 0.4, 1.2)], "text": [("big", "~1,570 km", 1.8, O)]}),
 ("Only Greenland, New Guinea and Borneo are bigger islands.", {"flat": {"cam": (47, -19, 1700)}, "hl": {"MDG": (O, 240)}, "text": [("big", "#4", 0.5, Y), ("sub", "largest island on Earth", 0.9, None)]}),
 ("Did it look that big on your map?", {"cam": [(47, -19, 2.6), (40, -5, 1.0)], "move": 2.2, "hl": {"MDG": (O, 240)}, "text": [("title", "BIGGER THAN IT LOOKS", 0.1, Y)]}),
]
META = {'title': 'MADAGASCAR Is More Than Twice the Size of the UK', 'desc': 'Madagascar covers about 587,000 square kilometers, more than twice the area of the United Kingdom, and is about 1,570 km long, further than London to Rome. It is the fourth-largest island on Earth.', 'sources': "National Geographic Kids; EBSCO Research Starters; Wikipedia ('Madagascar'); length calculated from Natural Earth.", 'tags': ['madagascar', 'united kingdom', 'island', 'true size', 'africa', 'map facts'], 'cover': {'line': 2, 'off': 3.0, 'text': ['MADAGASCAR IS', '2X THE UK'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'MADAGASCAR mide más del doble que el Reino Unido', 'desc': 'Es la cuarta isla más grande de la Tierra.', 'lines': ['Madagascar mide más del doble que el Reino Unido.', 'Al lado de África parece pequeña. Llevémosla a Europa, en su tamaño real.', 'Se extendería más que la distancia de Londres a Roma.', 'Solo Groenlandia, Nueva Guinea y Borneo son islas más grandes.', '¿Se veía tan grande en tu mapa?']}, 'pt': {'title': 'MADAGASCAR tem mais que o dobro do Reino Unido', 'desc': 'É a quarta maior ilha da Terra.', 'lines': ['Madagascar tem mais que o dobro do tamanho do Reino Unido.', 'Ao lado da África, parece pequena. Então vamos levá-la para a Europa, no tamanho real.', 'Ela se estenderia por mais que a distância de Londres a Roma.', 'Só a Groenlândia, a Nova Guiné e Bornéu são ilhas maiores.', 'Parecia tão grande assim no seu mapa?']}, 'hi': {'title': 'मेडागास्कर ब्रिटेन से दोगुने से भी बड़ा है', 'desc': 'यह धरती का चौथा सबसे बड़ा द्वीप है।', 'lines': ['मेडागास्कर यूनाइटेड किंगडम से दोगुने से भी बड़ा है।', 'अफ़्रीका के बगल में यह छोटा दिखता है। तो इसे असली आकार में यूरोप ले चलते हैं।', 'यह लंदन से रोम की दूरी से भी लंबा होगा।', 'सिर्फ़ ग्रीनलैंड, न्यू गिनी और बोर्नियो इससे बड़े द्वीप हैं।', 'क्या आपके नक्शे पर यह इतना बड़ा दिखता था?']}, 'id': {'title': 'MADAGASKAR Lebih dari Dua Kali Luas Inggris Raya', 'desc': 'Ini pulau terbesar keempat di Bumi.', 'lines': ['Madagaskar lebih dari dua kali luas Inggris Raya.', 'Di samping Afrika, pulau ini tampak kecil. Jadi, mari kita pindahkan ke Eropa dengan ukuran aslinya.', 'Panjangnya melebihi jarak dari London ke Roma.', 'Hanya Greenland, Papua, dan Kalimantan yang lebih besar.', 'Apakah terlihat sebesar itu di petamu?']}, 'fr': {'title': 'MADAGASCAR fait plus de deux fois le Royaume-Uni', 'desc': 'MADAGASCAR fait plus de deux fois le Royaume-Uni.'}, 'de': {'title': 'MADAGASKAR ist mehr als doppelt so groß wie Großbritannien', 'desc': 'MADAGASKAR ist mehr als doppelt so groß wie Großbritannien.'}, 'ar': {'title': 'مدغشقر أكبر من ضعف مساحة المملكة المتحدة', 'desc': 'مدغشقر أكبر من ضعف مساحة المملكة المتحدة.'}, 'ja': {'title': 'マダガスカルはイギリスの2倍以上大きい', 'desc': 'マダガスカルはイギリスの2倍以上大きい.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-088-madagascar-size", title=META["title"], seed=288, music=[(0, "drive"), (2, "wonder")], emphasis={"Madagascar", "twice", "London", "Rome"})
