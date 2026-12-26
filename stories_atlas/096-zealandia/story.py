"""The Hidden 8TH CONTINENT Under the Pacific. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Zealandia: ~4.9 million km2, ~94% underwater (GSA Today 2017; GNS Science; NZ Herald). Australia 7.69 million km2, so about 64%. Shading = Natural Earth sea under 2,000 m around the published outline; approximate.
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


DRY = "#8fbf7f"  # sea shallower than the given depth
ZEA = [(155.5, -22), (157, -19.3), (163, -18.3), (168.6, -21), (170, -25), (169.6, -30), (172.5, -33.5), (177.8, -36.6), (179.4, -40), (181, -42.2), (187, -42.3), (187, -46.2), (180, -47.8), (181, -52), (176, -55.6), (165.5, -54), (163, -49), (164.5, -45), (166, -42), (163, -39), (158.5, -35), (156, -28)]
S = [
 ("There may be an eighth continent, and almost all of it is underwater.", {"flat": {"cam": (170, -37, 1150), "shallow": (2000, DRY, 0.6, 1.4, ZEA)}, "hl": {"NZL": (O, 250), "AUS": (B, 220)}}),
 ("It's called Zealandia, and about ninety-four percent of it lies under the Pacific Ocean.", {"flat": {"cam": (171, -38, 1350), "shallow": (2000, DRY, -3, 1.0, ZEA)}, "hl": {"NZL": (O, 250), "AUS": (B, 220)}, "text": [("big", "94%", 1.9, Y), ("sub", "UNDERWATER", 2.2, W)]}),
 ("New Zealand and New Caledonia are just the highest parts, sticking out of the sea.", {"flat": {"cam": [(171, -39, 1800), (169, -31, 1350)], "move": 3.0, "shallow": (2000, DRY, -3, 1.0, ZEA)}, "hl": {"NZL": (O, 250), "NCL": (O, 250), "AUS": (B, 220)}, "labels": [(161.3, -46.5, "New Zealand", 0.3), (165.5, -19.4, "New Caledonia", 1.6)], "text": [("pill", "SEA UNDER 2,000 M DEEP", 0.2, DRY)]}),
 ("It covers almost five million square kilometers. That's nearly two thirds of the size of Australia.", {"flat": {"cam": (156, -33, 880), "shallow": (2000, DRY, -3, 1.0, ZEA)}, "hl": {"NZL": (O, 250), "NCL": (O, 250), "AUS": (B, 240)}, "text": [("big", "4.9 million", 1.2, Y), ("sub", "square kilometers", 1.4, W)]}),
 ("So should we count eight continents?", {"cam": [(172, -40, 2.0), (165, -30, 1.0)], "move": 2.0, "hl": {"NZL": (O, 250), "AUS": (B, 240)}, "text": [("title", "7 OR 8?", 0.1, Y)]}),
]
META = {'title': 'The Hidden 8TH CONTINENT Under the Pacific', 'desc': 'Zealandia covers about 4.9 million square kilometers, and about 94% of it is underwater. New Zealand and New Caledonia are its highest parts. The shading is approximate: it shows sea less than 2,000 m deep.', 'sources': 'GSA Today (2017) and GNS Science on Zealandia; NZ Herald; National Geographic.', 'tags': ['zealandia', 'new zealand', 'continent', 'ocean', 'geology'], 'cover': {'line': 1, 'off': 1.2, 'text': ['THE HIDDEN', '8TH CONTINENT'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El OCTAVO CONTINENTE oculto bajo el Pacífico', 'desc': 'Zealandia mide unos 4,9 millones de km² y el 94% está bajo el agua.', 'lines': ['Puede que exista un octavo continente, y casi todo está bajo el agua.', 'Se llama Zealandia, y cerca del noventa y cuatro por ciento está bajo el océano Pacífico.', 'Nueva Zelanda y Nueva Caledonia son solo las partes más altas, que asoman del mar.', 'Mide casi cinco millones de kilómetros cuadrados. Son casi dos tercios del tamaño de Australia.', 'Entonces, ¿deberíamos contar ocho continentes?']}, 'pt': {'title': 'O OITAVO CONTINENTE escondido no Pacífico', 'desc': "A Zelândia tem cerca de 4,9 milhões de km², e 94% está debaixo d'água.", 'lines': ["Talvez exista um oitavo continente, e quase todo ele está debaixo d'água.", 'Ele se chama Zelândia, e cerca de noventa e quatro por cento dele fica sob o oceano Pacífico.', 'A Nova Zelândia e a Nova Caledônia são só as partes mais altas, que saem do mar.', 'Ele tem quase cinco milhões de quilômetros quadrados. É quase dois terços do tamanho da Austrália.', 'Então, devemos contar oito continentes?']}, 'hi': {'title': 'प्रशांत महासागर के नीचे छिपा आठवाँ महाद्वीप', 'desc': 'ज़ीलैंडिया लगभग 49 लाख वर्ग किमी का है और 94% पानी के नीचे है।', 'lines': ['शायद एक आठवाँ महाद्वीप भी है, और वह लगभग पूरा पानी के नीचे है।', 'इसका नाम ज़ीलैंडिया है, और इसका लगभग चौरानवे प्रतिशत हिस्सा प्रशांत महासागर के नीचे है।', 'न्यूज़ीलैंड और न्यू कैलेडोनिया सिर्फ़ इसके सबसे ऊँचे हिस्से हैं, जो समुद्र से बाहर निकले हैं।', 'यह लगभग पचास लाख वर्ग किलोमीटर में फैला है। यानी ऑस्ट्रेलिया का लगभग दो तिहाई।', 'तो क्या हमें आठ महाद्वीप गिनने चाहिए?']}, 'id': {'title': 'BENUA KEDELAPAN yang Tersembunyi di Bawah Pasifik', 'desc': 'Zealandia luasnya sekitar 4,9 juta km² dan 94% ada di bawah air.', 'lines': ['Mungkin ada benua kedelapan, dan hampir seluruhnya ada di bawah air.', 'Namanya Zealandia, dan sekitar sembilan puluh empat persennya berada di bawah Samudra Pasifik.', 'Selandia Baru dan Kaledonia Baru hanyalah bagian tertingginya yang muncul dari laut.', 'Luasnya hampir lima juta kilometer persegi. Itu hampir dua pertiga luas Australia.', 'Jadi, haruskah kita menghitung delapan benua?']}, 'fr': {'title': 'Le HUITIÈME CONTINENT caché sous le Pacifique', 'desc': 'Le HUITIÈME CONTINENT caché sous le Pacifique.'}, 'de': {'title': 'Der versteckte ACHTE KONTINENT unter dem Pazifik', 'desc': 'Der versteckte ACHTE KONTINENT unter dem Pazifik.'}, 'ar': {'title': 'القارة الثامنة المخفية تحت المحيط الهادئ', 'desc': 'القارة الثامنة المخفية تحت المحيط الهادئ.'}, 'ja': {'title': '太平洋に隠れた第8の大陸', 'desc': '太平洋に隠れた第8の大陸.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-096-zealandia", title=META["title"], seed=296, music=[(0, "wonder"), (3, "curious")], emphasis={"eighth", "Zealandia", "underwater", "Australia"})
