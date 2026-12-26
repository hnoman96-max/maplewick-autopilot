"""You Could Once WALK From Russia to Alaska. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Bering Strait average depth 40-50 m; land bridge up to 1,000 km wide at its greatest; sea level ~120-130 m lower at the Last Glacial Maximum (Wikipedia 'Beringia'; INSTAAR, University of Colorado; UC Santa Cruz 2022). Shading = Natural Earth sea under 200 m, not an exact ancient coastline.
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
S = [
 ("You could once walk from Russia to Alaska.", {"flat": {"cam": (-170, 64.5, 1500), "shallow": (200, DRY, 0.5, 1.0, None)}, "hl": {"RUS": (R, 225), "USA": (B, 235)}}),
 ("Today, the Bering Strait separates them. But most of it is only around fifty meters deep.", {"flat": {"cam": [(-170, 65, 2200), (-169, 65.8, 4300)], "move": 3.0}, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "labels": [(-173.4, 66.6, "Russia", 0.6), (-164.4, 65.4, "Alaska", 0.6)], "text": [("big", "~50 m", 3.0, Y), ("sub", "deep", 3.2, W)]}),
 ("In the last ice age, the sea was more than a hundred meters lower. So the seabed became dry land.", {"flat": {"cam": (-170, 63.5, 1500), "shallow": (200, DRY, 2.6, 1.4, None)}, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "text": [("pill", "SEA LESS THAN 200 M DEEP", 3.0, DRY)]}),
 ("At its widest, that land was up to a thousand kilometers across, from north to south.", {"flat": {"cam": (-171, 65, 1750), "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "lines": [([(-171, 60.5), (-171, 69.4)], Y, 12, 0.6, 1.6)], "text": [("big", "1,000 km", 1.8, Y)]}),
 ("Would you have made the walk?", {"cam": [(-170, 64, 2.6), (-165, 50, 1.0)], "move": 2.0, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "text": [("title", "ASIA TO AMERICA", 0.1, Y)]}),
]
META = {'title': 'You Could Once WALK From Russia to Alaska', 'desc': 'In the last ice age, sea level was more than 100 meters lower, and the shallow Bering Strait became dry land up to 1,000 km wide. The shading shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': "Wikipedia ('Beringia', 'Bering Strait'); INSTAAR, University of Colorado; UC Santa Cruz (2022).", 'tags': ['bering strait', 'alaska', 'russia', 'ice age', 'beringia'], 'cover': {'line': 3, 'off': 0.3, 'text': ['WALK FROM RUSSIA', 'TO ALASKA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Antes podías CAMINAR de Rusia a Alaska', 'desc': 'En la última glaciación, el estrecho de Bering era tierra firme.', 'lines': ['Antes se podía caminar de Rusia a Alaska.', 'Hoy los separa el estrecho de Bering. Pero la mayor parte solo tiene unos cincuenta metros de profundidad.', 'En la última glaciación, el mar estaba más de cien metros más bajo. Así que el fondo marino se convirtió en tierra firme.', 'En su parte más ancha, esa tierra medía hasta mil kilómetros de norte a sur.', '¿Habrías hecho la caminata?']}, 'pt': {'title': 'Já deu para ANDAR da Rússia até o Alasca', 'desc': 'Na última era do gelo, o estreito de Bering era terra firme.', 'lines': ['Já foi possível andar da Rússia até o Alasca.', 'Hoje o estreito de Bering os separa. Mas a maior parte tem só uns cinquenta metros de profundidade.', 'Na última era do gelo, o mar estava mais de cem metros mais baixo. Então o fundo do mar virou terra firme.', 'Na parte mais larga, essa terra tinha até mil quilômetros de norte a sul.', 'Você teria feito essa caminhada?']}, 'hi': {'title': 'कभी रूस से अलास्का पैदल जाया जा सकता था', 'desc': 'पिछले हिमयुग में बेरिंग जलडमरूमध्य सूखी ज़मीन था।', 'lines': ['कभी आप रूस से अलास्का तक पैदल जा सकते थे।', 'आज बेरिंग जलडमरूमध्य इन्हें अलग करता है। लेकिन इसका ज़्यादातर हिस्सा सिर्फ़ लगभग पचास मीटर गहरा है।', 'पिछले हिमयुग में समुद्र सौ मीटर से भी ज़्यादा नीचे था। इसलिए समुद्र तल सूखी ज़मीन बन गया।', 'सबसे चौड़ी जगह पर वह ज़मीन उत्तर से दक्षिण तक एक हज़ार किलोमीटर तक फैली थी।', 'क्या आप वह सफ़र पैदल तय करते?']}, 'id': {'title': 'Dulu Orang Bisa BERJALAN KAKI dari Rusia ke Alaska', 'desc': 'Pada zaman es terakhir, Selat Bering adalah daratan kering.', 'lines': ['Dulu orang bisa berjalan kaki dari Rusia ke Alaska.', 'Sekarang keduanya dipisahkan Selat Bering. Tapi sebagian besar kedalamannya hanya sekitar lima puluh meter.', 'Pada zaman es terakhir, laut lebih dari seratus meter lebih rendah. Jadi dasar laut menjadi daratan kering.', 'Di bagian terlebar, daratan itu membentang sampai seribu kilometer dari utara ke selatan.', 'Maukah kamu menempuh perjalanan itu?']}, 'fr': {'title': "On pouvait autrefois MARCHER de la Russie à l'Alaska", 'desc': "On pouvait autrefois MARCHER de la Russie à l'Alaska."}, 'de': {'title': 'Früher konnte man von Russland nach Alaska LAUFEN', 'desc': 'Früher konnte man von Russland nach Alaska LAUFEN.'}, 'ar': {'title': 'كان بالإمكان السير من روسيا إلى ألاسكا', 'desc': 'كان بالإمكان السير من روسيا إلى ألاسكا.'}, 'ja': {'title': '昔はロシアからアラスカまで歩けた', 'desc': '昔はロシアからアラスカまで歩けた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-098-bering-land-bridge", title=META["title"], seed=298, music=[(0, "wonder"), (3, "drive")], emphasis={"walk", "Russia", "Alaska", "thousand"})
