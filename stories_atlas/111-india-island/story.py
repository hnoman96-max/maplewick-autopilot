"""INDIA Used to Be a Giant Island. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
USGS 'The Himalayas: Two continents collide': India was once a large island off Australia; about 80 Ma it was ~6,400 km south of Asia moving ~9 m a century; collision began 40-50 Ma; Himalayas still rise >1 cm a year. Path on the map is a simplified sketch.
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


SEA = {k: (PAL["ocean"], 255) for k in ("IND", "LKA")}
S = [
 ("India used to be a giant island.", {"hl": SEA, "flat": {"cam": [(76, -8, 620), (76, -6, 660)], "ghosts": [{"iso": "IND", "dlon": -8, "dlat": -48, "color": O, "at": -9, "dur": 1.0}]}}),
 ("About eighty million years ago, it was sixty-four hundred kilometers south of Asia.", {"hl": SEA, "flat": {"cam": (76, -4, 640), "ghosts": [{"iso": "IND", "dlon": -8, "dlat": -48, "color": O, "at": -9, "dur": 1.0}]}, "lines": [([(71, -14), (76, 30)], Y, 10, 1.6, 1.6)], "text": [("big", "6,400 km", 2.6, Y), ("sub", "from Asia", 2.8, W)]}),
 ("But it was drifting north, at around nine meters every century.", {"hl": SEA, "flat": {"cam": (76, 0, 660), "ghosts": [{"iso": "IND", "dlon": -8, "dlat": -48, "color": "#1f4a86", "at": -9, "dur": 1.0}, {"iso": "IND", "dlon": -3, "dlat": -20, "color": O, "at": -9, "dur": 1.0}]}, "lines": [([(70, -22), (72.5, -4)], W, 14, 0.4, 1.6)], "arrow": True, "text": [("pill", "9 M PER CENTURY", 1.4, W)]}),
 ("Then it crashed into Asia, and the ground crumpled up into the Himalayas.", {"flat": {"cam": [(78, 10, 900), (82, 24, 1900)], "move": 3.2}, "hl": {"IND": (O, 240)}, "lines": [([(74, 35), (77, 32.5), (80, 30.4), (84, 28.6), (88, 27.9), (92, 27.9), (95.5, 29.2)], R, 30, 1.4, 1.6)], "text": [("pill", "THE HIMALAYAS", 2.4, R)]}),
 ("And they're still rising today. Would you climb them now, or wait?", {"cam": [(82, 26, 4.0), (78, 15, 1.1)], "move": 3.4, "hl": {"IND": (O, 240)}, "text": [("title", "STILL RISING", 0.1, Y)]}),
]
META = {'title': 'INDIA Used to Be a Giant Island', 'desc': "India was once a huge island far south of Asia. It drifted north, hit Asia about 40 to 50 million years ago, and pushed up the Himalayas, which are still rising. The other coastlines on the map are today's, and India's path is simplified.", 'sources': "USGS ('The Himalayas: Two continents collide').", 'tags': ['india', 'himalayas', 'tectonic plates', 'island', 'asia'], 'cover': {'line': 1, 'off': 1.2, 'text': ['INDIA WAS', 'AN ISLAND'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'INDIA era una isla gigante', 'desc': 'India chocó con Asia y levantó el Himalaya.', 'lines': ['India era una isla gigante.', 'Hace unos ochenta millones de años, estaba a seis mil cuatrocientos kilómetros al sur de Asia.', 'Pero se movía hacia el norte, unos nueve metros cada siglo.', 'Luego chocó con Asia, y el suelo se arrugó hasta formar el Himalaya.', 'Y todavía sigue creciendo. ¿Lo escalarías ahora o esperarías?']}, 'pt': {'title': 'A ÍNDIA já foi uma ilha gigante', 'desc': 'A Índia bateu na Ásia e ergueu o Himalaia.', 'lines': ['A Índia já foi uma ilha gigante.', 'Há cerca de oitenta milhões de anos, ela ficava a seis mil e quatrocentos quilômetros ao sul da Ásia.', 'Mas ela ia para o norte, cerca de nove metros por século.', 'Então ela bateu na Ásia, e o chão se dobrou e formou o Himalaia.', 'E ele ainda está crescendo. Você escalaria agora ou esperaria?']}, 'hi': {'title': 'भारत कभी एक विशाल द्वीप था', 'desc': 'भारत एशिया से टकराया और हिमालय बना।', 'lines': ['भारत कभी एक विशाल द्वीप था।', 'लगभग आठ करोड़ साल पहले, यह एशिया से चौंसठ सौ किलोमीटर दक्षिण में था।', 'लेकिन यह उत्तर की ओर खिसक रहा था, हर सदी लगभग नौ मीटर।', 'फिर यह एशिया से टकराया, और ज़मीन मुड़कर हिमालय बन गई।', 'और वे आज भी ऊँचे हो रहे हैं। आप अभी चढ़ेंगे या इंतज़ार करेंगे?']}, 'id': {'title': 'INDIA dulu pulau raksasa', 'desc': 'India menabrak Asia dan mengangkat Himalaya.', 'lines': ['India dulu adalah pulau raksasa.', 'Sekitar delapan puluh juta tahun lalu, letaknya enam ribu empat ratus kilometer di selatan Asia.', 'Tapi India bergeser ke utara, sekitar sembilan meter setiap abad.', 'Lalu India menabrak Asia, dan tanahnya terlipat menjadi Himalaya.', 'Sampai sekarang masih terus naik. Kamu mau mendakinya sekarang, atau menunggu?']}, 'fr': {'title': "L'INDE était une île géante", 'desc': "L'INDE était une île géante."}, 'de': {'title': 'INDIEN war einmal eine riesige Insel', 'desc': 'INDIEN war einmal eine riesige Insel.'}, 'ar': {'title': 'كانت الهند جزيرة عملاقة', 'desc': 'كانت الهند جزيرة عملاقة.'}, 'ja': {'title': 'インドは昔、巨大な島だった', 'desc': 'インドは昔、巨大な島だった.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-111-india-island", title=META["title"], seed=311, music=[(0, "wonder"), (3, "drive")], emphasis={"India", "island", "crashed", "Himalayas"})
