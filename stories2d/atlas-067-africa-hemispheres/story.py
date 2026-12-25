"""The Only Continent in All FOUR Hemispheres. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Africa is the only continent with land in all four hemispheres: both the equator and the prime meridian cross it (Geography Realm; WorldAtlas). The two lines meet in the Gulf of Guinea at 0,0.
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


from flat import continent  # noqa: E402
AF = {k: (G, 230) for k in continent("Africa")}
S = [
 ("Only one continent touches all four hemispheres. Can you guess which?", {"cam": [(-60, 10, 1.0), (60, 10, 1.0)], "move": 4.0}),
 ("It's Africa. The equator runs straight through it.", {"flat": {"cam": (18, 2, 700)}, "hl": AF, "lines": [lat(0, -25, 58, 0.8, 1.6)], "text": [("pill", "NORTH", 1.8, B), ("pill", "SOUTH", 2.2, O)]}),
 ("And so does the prime meridian, the line that splits east from west. It crosses Algeria, Mali and Ghana.", {"flat": {"cam": (4, 18, 1000)}, "hl": dict(AF, DZA=(Y, 255), MLI=(O, 255), GHA=(R, 255)), "lines": [lon(0, 38, -8, 0.4, 2.0, B)], "text": [("pill", "WEST | EAST", 1.6, B)]}),
 ("So Africa is north and south, and east and west, all at once.", {"flat": {"cam": (12, 2, 640)}, "hl": AF, "lines": [lat(0, -25, 58, 0.0, 0.01), lon(0, 40, -40, 0.0, 0.01, B)], "text": [("big", "4", 0.8, Y), ("sub", "hemispheres", 1.1, None)]}),
 ("Did you guess it?", {"cam": [(12, 2, 1.8), (12, 2, 1.0)], "move": 2.0, "hl": AF, "text": [("title", "AFRICA", 0.1, Y)]}),
]
META = {'title': 'The Only Continent in All FOUR Hemispheres', 'desc': 'Africa is the only continent with land in the northern, southern, eastern and western hemispheres. The equator and the prime meridian both cross it.', 'sources': 'Geography Realm; WorldAtlas.', 'tags': ['africa', 'hemispheres', 'equator', 'prime meridian', 'continents', 'geography quiz'], 'cover': {'line': 3, 'off': 2.0, 'text': ['1 CONTINENT', '4 HEMISPHERES'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El único continente en los CUATRO hemisferios', 'desc': 'África tiene tierra en los cuatro hemisferios.', 'lines': ['Solo un continente toca los cuatro hemisferios. ¿Adivinas cuál?', 'Es África. El ecuador la atraviesa de lado a lado.', 'Y también el meridiano de Greenwich, la línea que separa el este del oeste. Cruza Argelia, Malí y Ghana.', 'Así que África está en el norte y el sur, y en el este y el oeste, todo a la vez.', '¿Lo adivinaste?']}, 'pt': {'title': 'O único continente nos QUATRO hemisférios', 'desc': 'A África tem terra nos quatro hemisférios.', 'lines': ['Só um continente toca os quatro hemisférios. Consegue adivinhar qual?', 'É a África. A linha do Equador passa bem no meio dela.', 'E o meridiano de Greenwich também, a linha que separa leste e oeste. Ele cruza a Argélia, o Mali e Gana.', 'Então a África está no norte e no sul, no leste e no oeste, tudo ao mesmo tempo.', 'Você acertou?']}, 'hi': {'title': 'चारों गोलार्धों में फैला इकलौता महाद्वीप', 'desc': 'अफ़्रीका की ज़मीन चारों गोलार्धों में है।', 'lines': ['सिर्फ़ एक महाद्वीप चारों गोलार्धों को छूता है। क्या आप बता सकते हैं कौन-सा?', 'वह है अफ़्रीका। भूमध्य रेखा इसके बीच से गुज़रती है।', 'और प्रधान मध्याह्न रेखा भी, जो पूर्व को पश्चिम से अलग करती है। यह अल्जीरिया, माली और घाना से गुज़रती है।', 'यानी अफ़्रीका उत्तर और दक्षिण, पूर्व और पश्चिम, सब में एक साथ है।', 'क्या आपका अनुमान सही था?']}, 'id': {'title': 'Satu-satunya Benua di EMPAT Belahan Bumi', 'desc': 'Afrika punya daratan di keempat belahan Bumi.', 'lines': ['Hanya satu benua yang menyentuh keempat belahan Bumi. Bisa menebaknya?', 'Jawabannya Afrika. Garis khatulistiwa melintas tepat di tengahnya.', 'Begitu juga meridian utama, garis yang memisahkan timur dan barat. Garis itu melintasi Aljazair, Mali, dan Ghana.', 'Jadi Afrika ada di utara dan selatan, timur dan barat, sekaligus.', 'Tebakanmu benar?']}, 'fr': {'title': 'Le seul continent dans les QUATRE hémisphères', 'desc': 'Le seul continent dans les QUATRE hémisphères.'}, 'de': {'title': 'Der einzige Kontinent auf allen VIER Halbkugeln', 'desc': 'Der einzige Kontinent auf allen VIER Halbkugeln.'}, 'ar': {'title': 'القارة الوحيدة في أنصاف الكرة الأربعة', 'desc': 'القارة الوحيدة في أنصاف الكرة الأربعة.'}, 'ja': {'title': '4つの半球すべてにまたがる唯一の大陸', 'desc': '4つの半球すべてにまたがる唯一の大陸.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-067-africa-hemispheres", title=META["title"], seed=267, music=[(0, "curious"), (3, "drive")], emphasis={"Africa", "four", "equator", "meridian"})
