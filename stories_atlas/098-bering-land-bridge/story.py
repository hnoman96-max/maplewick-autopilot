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
 ("Russia used to be joined to Alaska.", {"flat": {"cam": (-170, 64.5, 1500), "shallow": (200, DRY, 0.0, 0.8, None)}, "hl": {"RUS": (R, 225), "USA": (B, 235)}}),
 ("Today, the Bering Strait splits them. But most of it is only around fifty meters deep.", {"flat": {"cam": [(-170, 65, 2200), (-169, 65.8, 4300)], "move": 3.0}, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "labels": [(-173.4, 66.6, "Russia", 0.6), (-164.4, 65.4, "Alaska", 0.6)], "text": [("big", "~50 m", 2.8, Y), ("sub", "deep", 3.2, W)]}),
 ("In the last ice age, the sea was more than a hundred meters lower, so the seabed became dry land.", {"flat": {"cam": (-170, 63.5, 1500), "shallow": (200, DRY, 2.6, 1.4, None)}, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "text": [("pill", "SEA LESS THAN 200 M DEEP", 3.0, DRY)]}),
 ("And it wasn't a thin bridge. It was up to a thousand kilometers wide.", {"flat": {"cam": (-171, 65, 1750), "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "lines": [([(-171, 60.5), (-171, 69.4)], Y, 12, 0.6, 1.6)], "text": [("big", "1,000 km", 2.0, Y)]}),
 ("Would you have walked to America?", {"cam": [(-170, 64, 2.6), (-165, 50, 1.0)], "move": 2.0, "hl": {"RUS": (R, 225), "USA": (B, 235)}, "text": [("title", "ASIA TO AMERICA", 0.1, Y)]}),
]
META = {'title': 'You Could Once WALK From Russia to Alaska', 'desc': 'In the last ice age, sea level was more than 100 meters lower, and the shallow Bering Strait became dry land up to 1,000 km wide. The shading shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': "Wikipedia ('Beringia', 'Bering Strait'); INSTAAR, University of Colorado; UC Santa Cruz (2022).", 'tags': ['bering strait', 'alaska', 'russia', 'ice age', 'beringia'], 'cover': {'line': 3, 'off': 0.3, 'text': ['WALK FROM RUSSIA', 'TO ALASKA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Antes podías CAMINAR de Rusia a Alaska', 'desc': 'En la última glaciación, el estrecho de Bering era tierra firme.', 'lines': ['Rusia estaba unida a Alaska.', 'Hoy los separa el estrecho de Bering. Pero la mayor parte solo tiene unos cincuenta metros de profundidad.', 'En la última glaciación, el mar estaba más de cien metros más bajo, así que el fondo se convirtió en tierra firme.', 'Y no era un puente estrecho. Medía hasta mil kilómetros de ancho.', '¿Habrías ido caminando a América?']}, 'pt': {'title': 'Já deu para ANDAR da Rússia até o Alasca', 'desc': 'Na última era do gelo, o estreito de Bering era terra firme.', 'lines': ['A Rússia já foi ligada ao Alasca.', 'Hoje o estreito de Bering os separa. Mas a maior parte tem só uns cinquenta metros de profundidade.', 'Na última era do gelo, o mar era mais de cem metros mais baixo, então o fundo virou terra firme.', 'E não era uma ponte estreita. Tinha até mil quilômetros de largura.', 'Você teria ido andando para a América?']}, 'hi': {'title': 'कभी रूस से अलास्का पैदल जाया जा सकता था', 'desc': 'पिछले हिमयुग में बेरिंग जलडमरूमध्य सूखी ज़मीन था।', 'lines': ['रूस कभी अलास्का से जुड़ा हुआ था।', 'आज बेरिंग जलडमरूमध्य इन्हें अलग करता है। लेकिन इसका ज़्यादातर हिस्सा सिर्फ़ लगभग पचास मीटर गहरा है।', 'पिछले हिमयुग में समुद्र सौ मीटर से भी ज़्यादा नीचे था, इसलिए समुद्र तल सूखी ज़मीन बन गया।', 'और यह कोई पतला पुल नहीं था। यह एक हज़ार किलोमीटर तक चौड़ा था।', 'क्या आप पैदल अमेरिका जाते?']}, 'id': {'title': 'Dulu Orang Bisa BERJALAN KAKI dari Rusia ke Alaska', 'desc': 'Pada zaman es terakhir, Selat Bering adalah daratan kering.', 'lines': ['Rusia dulu menyatu dengan Alaska.', 'Sekarang Selat Bering memisahkannya. Tapi sebagian besar kedalamannya hanya sekitar lima puluh meter.', 'Pada zaman es terakhir, laut lebih dari seratus meter lebih rendah, jadi dasar laut menjadi daratan.', 'Dan itu bukan jembatan sempit. Lebarnya sampai seribu kilometer.', 'Kamu mau berjalan kaki ke Amerika?']}, 'fr': {'title': "On pouvait autrefois MARCHER de la Russie à l'Alaska", 'desc': "On pouvait autrefois MARCHER de la Russie à l'Alaska."}, 'de': {'title': 'Früher konnte man von Russland nach Alaska LAUFEN', 'desc': 'Früher konnte man von Russland nach Alaska LAUFEN.'}, 'ar': {'title': 'كان بالإمكان السير من روسيا إلى ألاسكا', 'desc': 'كان بالإمكان السير من روسيا إلى ألاسكا.'}, 'ja': {'title': '昔はロシアからアラスカまで歩けた', 'desc': '昔はロシアからアラスカまで歩けた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-098-bering-land-bridge", title=META["title"], seed=298, music=[(0, "wonder"), (3, "drive")], emphasis={"walk", "Russia", "Alaska", "thousand"})
