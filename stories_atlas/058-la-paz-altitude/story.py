"""THE HIGHEST SEAT OF GOVERNMENT. Atlas of Why (Short).

Facts: La Paz, Bolivia's seat of government, lies at about 3,640 m, the highest of any national seat of government
(Britannica); Sucre is the constitutional capital; neighboring El Alto sits at about 4,000 m+; the cable-car network
Mi Teleferico, opened from 2014, is the world's largest urban cable-car system; water boils at around 88 C at that
altitude (physics: ~3.6 km elevation).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
LP = (-68.15, -16.5)
SUCRE = (-65.26, -19.04)
S = [
    ("This city is so high that water boils at about eighty-eight degrees instead of a hundred.",
     {"cam": [(-60, -15, 1.2), (-68.1, -16.5, 8.0)], "move": 2.4, "hl": {"BOL": (Y, 255)}, "dots": [(*LP, O, 2.0)]}),
    ("It's La Paz, in Bolivia, about three thousand six hundred and forty meters above sea level.",
     {"cam": (-68.1, -16.5, 10.0), "hl": {"BOL": (Y, 255)}, "dots": [(*LP, O, 0.0)], "labels": [(-68.15, -15.9, "La Paz", 0.6)], "text": [("big", "3,640 m", 2.0, O)]}),
    ("It's the highest seat of government in the world. Bolivia's official capital is another city, Sucre.",
     {"cam": (-66.5, -17.8, 5.0), "hl": {"BOL": (Y, 255)}, "dots": [(*LP, O, 0.0), (*SUCRE, B, 2.6)], "labels": [(-65.26, -18.4, "Sucre", 2.8)], "text": [("pill", "HIGHEST GOVERNMENT", 0.8, O)]}),
    ("The city sits in a deep canyon. Above it is El Alto, even higher, at around four thousand meters.",
     {"cam": (-68.15, -16.5, 20.0), "hl": {"BOL": (Y, 255)}, "dots": [(*LP, O, 0.0), (-68.19, -16.50, R, 1.6)], "text": [("pill", "EL ALTO: ~4,000 m", 2.0, R)]}),
    ("So instead of a subway, hundreds of thousands of people ride cable cars every day, the biggest city cable-car network on Earth.",
     {"cam": (-68.15, -16.5, 20.0), "hl": {"BOL": (Y, 255)}, "lines": [([(-68.13, -16.50), (-68.17, -16.51), (-68.19, -16.50)], Y, 7, 1.0, 2.0)], "text": [("pill", "CABLE CARS", 1.6, Y)]}),
    ("Could you live this high up?",
     {"cam": [(-68.1, -16.5, 8.0), (-60, -15, 1.2)], "move": 2.0, "hl": {"BOL": (Y, 255)}, "text": [("title", "THE HIGHEST CAPITAL", 0.2, Y)]}),
]
META = {"title": "The Highest Seat of Government on Earth",
        "desc": "La Paz, Bolivia's seat of government, sits at about 3,640 meters, the highest in the world; Sucre is the constitutional capital. Water boils at about 88 C there, and the city's cable-car network is the largest urban one on Earth.",
        "sources": "Britannica ('La Paz', 'Sucre'); Mi Teleferico; Wikipedia ('La Paz', 'Mi Teleferico').",
        "tags": ["la paz", "bolivia", "highest capital", "el alto", "cable car", "altitude", "geography"],
        "cover": {"line": 1, "off": 2.6, "text": ["A CAPITAL", "3,640 M UP"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "La sede de gobierno más alta del mundo", "desc": "La Paz está a unos 3.640 metros de altura.",
        "lines": ["Esta ciudad está tan alta que el agua hierve a unos ochenta y ocho grados en lugar de cien.", "Es La Paz, en Bolivia, a unos tres mil seiscientos cuarenta metros sobre el nivel del mar.", "Es la sede de gobierno más alta del mundo. La capital oficial de Bolivia es otra ciudad, Sucre.", "La ciudad está en un cañón profundo. Encima está El Alto, aún más alto, a unos cuatro mil metros.", "Así que en lugar de metro, millones de personas usan teleféricos, la mayor red urbana de teleféricos del mundo.", "¿Podrías vivir tan alto?"]},
 "pt": {"title": "A sede de governo mais alta do mundo", "desc": "La Paz fica a cerca de 3.640 metros de altitude.",
        "lines": ["Esta cidade é tão alta que a água ferve a uns oitenta e oito graus, e não a cem.", "É La Paz, na Bolívia, a cerca de três mil seiscentos e quarenta metros acima do nível do mar.", "É a sede de governo mais alta do mundo. A capital oficial da Bolívia é outra cidade, Sucre.", "A cidade fica num cânion profundo. Acima dela está El Alto, ainda mais alta, a cerca de quatro mil metros.", "Por isso, em vez de metrô, milhões de pessoas andam de teleférico, a maior rede urbana de teleféricos da Terra.", "Você conseguiria morar tão alto?"]},
 "hi": {"title": "दुनिया में सबसे ऊँचाई पर बसी सरकार", "desc": "ला पाज़ लगभग 3,640 मीटर की ऊँचाई पर है।",
        "lines": ["यह शहर इतनी ऊँचाई पर है कि पानी सौ की जगह लगभग अठासी डिग्री पर उबलता है।", "यह है बोलीविया का ला पाज़, समुद्र तल से लगभग तीन हज़ार छह सौ चालीस मीटर ऊपर।", "यह दुनिया में सबसे ऊँचाई पर बसी सरकार की सीट है। बोलीविया की आधिकारिक राजधानी एक दूसरा शहर, सुक्रे है।", "यह शहर एक गहरी घाटी में बसा है। इसके ऊपर एल आल्तो है, और भी ऊँचा, लगभग चार हज़ार मीटर पर।", "इसलिए मेट्रो की जगह लाखों लोग केबल कार से चलते हैं, जो दुनिया का सबसे बड़ा शहरी केबल कार नेटवर्क है।", "क्या आप इतनी ऊँचाई पर रह पाएँगे?"]},
 "id": {"title": "Pusat Pemerintahan Tertinggi di Dunia", "desc": "La Paz berada di ketinggian sekitar 3.640 meter.",
        "lines": ["Kota ini begitu tinggi sampai air mendidih di sekitar delapan puluh delapan derajat, bukan seratus.", "Inilah La Paz, di Bolivia, sekitar tiga ribu enam ratus empat puluh meter di atas permukaan laut.", "Ini pusat pemerintahan tertinggi di dunia. Ibu kota resmi Bolivia adalah kota lain, Sucre.", "Kota ini berada di ngarai yang dalam. Di atasnya ada El Alto, lebih tinggi lagi, sekitar empat ribu meter.", "Jadi alih-alih kereta bawah tanah, jutaan orang naik kereta gantung, jaringan kereta gantung kota terbesar di Bumi.", "Sanggupkah kamu tinggal setinggi ini?"]},
 "fr": {"title": "Le siège de gouvernement le plus haut du monde", "desc": "La Paz se trouve à environ 3 640 mètres d'altitude."},
 "de": {"title": "Der höchste Regierungssitz der Welt", "desc": "La Paz liegt auf rund 3.640 Metern Höhe."},
 "ar": {"title": "أعلى مقر حكومي في العالم", "desc": "تقع لاباز على ارتفاع نحو 3640 مترًا."},
 "ja": {"title": "世界一高い所にある首都機能", "desc": "ラパスは標高約3640メートルにある。"}}
NARRATOR = "eric"  # voice A/B test
setup(globals(), slug="atlas-058-la-paz-altitude", title=META["title"], seed=258, music=[(0, "curious"), (3, "drive")], emphasis={"La Paz", "highest", "boils", "cable"})
