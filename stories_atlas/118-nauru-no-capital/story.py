"""The Country With NO Official Capital. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Nauru: no official capital, government in Yaren; ~21 km2, third smallest country after Vatican City and Monaco (EBSCO; WorldAtlas; Wikipedia). Denver International Airport 137.8 km2 (flydenver.com) = about 6.5 times Nauru.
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


NR = (166.93, -0.53)
S = [
 ("This country doesn't have an official capital city.", {"flat": {"cam": [(166.93, -0.53, 110000), (166.93, -0.53, 300000)], "move": 2.0}, "hl": {"NRU": (O, 255)}, "dots": []}),
 ("It's Nauru, an island in the Pacific. It's the third smallest country in the world.", {"cam": [(166.9, -0.5, 6.0), (166.9, -4, 1.3)], "move": 3.0, "dots": [(*NR, R, 0.0)], "labels": [(166.93, 3.0, "Nauru", 0.4)], "text": [("pill", "3RD SMALLEST COUNTRY", 2.6, Y)]}),
 ("The whole country is only about twenty-one square kilometers. Denver's airport is more than six times bigger.", {"flat": {"cam": (166.93, -0.53, 300000)}, "hl": {"NRU": (O, 255)}, "text": [("big", "21 km\u00b2", 1.6, Y), ("sub", "Denver airport: 138 km\u00b2", 3.8, W)]}),
 ("The government sits in a district called Yaren. But nobody ever made it the official capital.", {"flat": {"cam": (166.93, -0.532, 380000)}, "hl": {"NRU": (O, 255)}, "dots": [(166.921, -0.5475, R, 1.4)], "labels": [(166.921, -0.5475, "Yaren", 1.6)], "text": [("pill", "NOT OFFICIAL", 3.4, R)]}),
 ("Could you live in a country this small?", {"cam": [(166.9, -1, 3.0), (160, 0, 1.05)], "move": 2.2, "dots": [(*NR, R, 0.0)], "text": [("title", "COULD YOU?", 0.1, Y)]}),
]
META = {'title': 'The Country With NO Official Capital', 'desc': "Nauru is the third smallest country in the world, about 21 square kilometers. Its government sits in Yaren, but the country has no official capital. Denver's airport covers more than six times as much land.", 'sources': "EBSCO Research Starters ('Yaren, Nauru'); WorldAtlas; Denver International Airport.", 'tags': ['nauru', 'smallest country', 'pacific island', 'capital city', 'oceania'], 'cover': {'line': 3, 'off': 2.2, 'text': ['NO OFFICIAL', 'CAPITAL CITY'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El país SIN capital oficial', 'desc': 'Nauru mide unos 21 km² y no tiene capital oficial.', 'lines': ['Este país no tiene una capital oficial.', 'Es Nauru, una isla del Pacífico. Es el tercer país más pequeño del mundo.', 'Todo el país mide solo unos veintiún kilómetros cuadrados. El aeropuerto de Denver es más de seis veces mayor.', 'El gobierno está en un distrito llamado Yaren. Pero nadie lo convirtió nunca en la capital oficial.', '¿Podrías vivir en un país tan pequeño?']}, 'pt': {'title': 'O país SEM capital oficial', 'desc': 'Nauru tem cerca de 21 km² e nenhuma capital oficial.', 'lines': ['Este país não tem uma capital oficial.', 'É Nauru, uma ilha no Pacífico. É o terceiro menor país do mundo.', 'O país inteiro tem só cerca de vinte e um quilômetros quadrados. O aeroporto de Denver é mais de seis vezes maior.', 'O governo fica em um distrito chamado Yaren. Mas ninguém nunca fez dele a capital oficial.', 'Você conseguiria morar em um país tão pequeno?']}, 'hi': {'title': 'वह देश जिसकी कोई आधिकारिक राजधानी नहीं', 'desc': 'नाउरू लगभग 21 वर्ग किमी का है।', 'lines': ['इस देश की कोई आधिकारिक राजधानी नहीं है।', 'यह नाउरू है, प्रशांत महासागर का एक द्वीप। यह दुनिया का तीसरा सबसे छोटा देश है।', 'पूरा देश सिर्फ़ लगभग इक्कीस वर्ग किलोमीटर का है। डेनवर का हवाई अड्डा छह गुना से भी बड़ा है।', 'सरकार यारेन नाम के ज़िले में बैठती है। लेकिन इसे कभी आधिकारिक राजधानी नहीं बनाया गया।', 'क्या आप इतने छोटे देश में रह सकते हैं?']}, 'id': {'title': 'Negara TANPA ibu kota resmi', 'desc': 'Nauru luasnya sekitar 21 km² dan tanpa ibu kota resmi.', 'lines': ['Negara ini tidak punya ibu kota resmi.', 'Ini Nauru, pulau di Pasifik. Ini negara terkecil ketiga di dunia.', 'Seluruh negaranya hanya sekitar dua puluh satu kilometer persegi. Bandara Denver lebih dari enam kali lebih besar.', 'Pemerintahnya ada di distrik bernama Yaren. Tapi tidak ada yang pernah menjadikannya ibu kota resmi.', 'Bisakah kamu tinggal di negara sekecil ini?']}, 'fr': {'title': 'Le pays SANS capitale officielle', 'desc': 'Le pays SANS capitale officielle.'}, 'de': {'title': 'Das Land OHNE offizielle Hauptstadt', 'desc': 'Das Land OHNE offizielle Hauptstadt.'}, 'ar': {'title': 'البلد الذي ليس له عاصمة رسمية', 'desc': 'البلد الذي ليس له عاصمة رسمية.'}, 'ja': {'title': '公式の首都がない国', 'desc': '公式の首都がない国.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-118-nauru-no-capital", title=META["title"], seed=318, music=[(0, "mystery"), (2, "curious")], emphasis={"official", "Nauru", "third", "Denver"})
