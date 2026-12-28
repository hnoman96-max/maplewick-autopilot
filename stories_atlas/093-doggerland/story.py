"""You Could Once WALK From Britain to the Netherlands. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Doggerland: land between Britain and continental Europe; sea level ~120 m lower at the Last Glacial Maximum; Britain cut off about 8,000 years ago (Live Science; Cambridge 'Antiquity' 2020). 1931: trawler Colinda netted a harpoon near the Leman and Ower Banks; mammoth bones trawled (Hakai Magazine; National Geographic). Shading = Natural Earth sea under 200 m, not an exact ancient coastline.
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
 ("Britain used to be attached to Europe.", {"flat": {"cam": (2.5, 54.6, 2300), "shallow": (200, DRY, 0.0, 0.8, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}}),
 ("In the last ice age, the sea was about a hundred and twenty meters lower, so you could walk to the Netherlands.", {"flat": {"cam": [(3, 55.5, 1700), (3, 55, 2000)], "shallow": (200, DRY, -2.0, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "text": [("pill", "SEA LESS THAN 200 M DEEP", 0.3, DRY), ("big", "-120 m", 2.4, Y)]}),
 ("This lost land is called Doggerland.", {"flat": {"cam": (3, 54.8, 2900), "shallow": (200, DRY, -2.0, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "labels": [(3.0, 54.6, "Doggerland", 0.7)]}),
 ("People hunted here. Fishing boats have pulled up their tools, and mammoth bones.", {"flat": {"cam": [(3, 54.5, 2900), (2.4, 53.6, 5200)], "move": 3.5, "shallow": (200, DRY, -2.0, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "dots": [(2.1, 53.15, R, 1.6)], "text": [("pill", "1931: A HARPOON", 1.8, R)]}),
 ("Then the sea rose, and about eight thousand years ago, Britain was cut off.", {"flat": {"cam": [(2.5, 54.4, 3000), (0, 55, 1900)], "move": 4.0, "shallow": (200, DRY, -2.0, 1.6, None, 1.2)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "text": [("pill", "8,000 YEARS AGO", 2.0, B)]}),
 ("Would you want that land back?", {"cam": [(3, 54, 3.0), (3, 45, 1.0)], "move": 2.0, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "text": [("title", "THE LOST LAND", 0.1, Y)]}),
]
META = {'title': 'You Could Once WALK From Britain to the Netherlands', 'desc': 'In the last ice age the North Sea was partly dry land. Doggerland joined Britain to the rest of Europe until the rising sea covered it about 8,000 years ago. The shading on the map shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': 'Live Science and Antiquity (2020) on Doggerland and the Storegga tsunami; Hakai Magazine and National Geographic on the 1931 harpoon and mammoth bones.', 'tags': ['doggerland', 'north sea', 'ice age', 'britain', 'lost land'], 'cover': {'line': 2, 'off': 1.7, 'text': ["BRITAIN WASN'T", 'AN ISLAND'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Antes podías CAMINAR de Gran Bretaña a los Países Bajos', 'desc': 'Doggerland unía Gran Bretaña con Europa hasta hace unos 8.000 años.', 'lines': ['Gran Bretaña estaba unida a Europa.', 'En la última glaciación, el mar estaba unos ciento veinte metros más bajo, así que podías caminar hasta los Países Bajos.', 'Esta tierra perdida se llama Doggerland.', 'Aquí cazaba gente. Los barcos de pesca han sacado sus herramientas y huesos de mamut.', 'Luego subió el mar, y hace unos ocho mil años, Gran Bretaña quedó aislada.', '¿Te gustaría recuperar esa tierra?']}, 'pt': {'title': 'Já deu para ANDAR da Grã-Bretanha até a Holanda', 'desc': 'A Doggerland ligava a Grã-Bretanha à Europa até cerca de 8.000 anos atrás.', 'lines': ['A Grã-Bretanha já foi ligada à Europa.', 'Na última era do gelo, o mar era cerca de cento e vinte metros mais baixo, então dava para andar até os Países Baixos.', 'Esta terra perdida se chama Doggerland.', 'Pessoas caçavam aqui. Barcos de pesca já puxaram suas ferramentas e ossos de mamute.', 'Depois o mar subiu, e há cerca de oito mil anos a Grã-Bretanha ficou isolada.', 'Você queria essa terra de volta?']}, 'hi': {'title': 'कभी ब्रिटेन से नीदरलैंड पैदल जाया जा सकता था', 'desc': 'डॉगरलैंड ने लगभग 8,000 साल पहले तक ब्रिटेन को यूरोप से जोड़ा हुआ था।', 'lines': ['ब्रिटेन कभी यूरोप से जुड़ा हुआ था।', 'पिछले हिमयुग में समुद्र लगभग एक सौ बीस मीटर नीचे था, इसलिए आप पैदल नीदरलैंड जा सकते थे।', 'इस खोई हुई ज़मीन को डॉगरलैंड कहते हैं।', 'यहाँ लोग शिकार करते थे। मछली पकड़ने वाली नावों ने उनके औज़ार और मैमथ की हड्डियाँ निकाली हैं।', 'फिर समुद्र बढ़ा, और लगभग आठ हज़ार साल पहले ब्रिटेन अलग हो गया।', 'क्या आप वह ज़मीन वापस चाहेंगे?']}, 'id': {'title': 'Dulu Orang Bisa BERJALAN KAKI dari Inggris ke Belanda', 'desc': 'Doggerland menghubungkan Britania dengan Eropa sampai sekitar 8.000 tahun lalu.', 'lines': ['Britania dulu menyatu dengan Eropa.', 'Pada zaman es terakhir, laut sekitar seratus dua puluh meter lebih rendah, jadi orang bisa berjalan kaki ke Belanda.', 'Daratan yang hilang ini disebut Doggerland.', 'Orang berburu di sini. Kapal nelayan pernah mengangkat perkakas mereka dan tulang mamut.', 'Lalu laut naik, dan sekitar delapan ribu tahun lalu Britania terpisah.', 'Mau daratan itu kembali?']}, 'fr': {'title': 'On pouvait autrefois MARCHER de la Grande-Bretagne aux Pays-Bas', 'desc': 'On pouvait autrefois MARCHER de la Grande-Bretagne aux Pays-Bas.'}, 'de': {'title': 'Früher konnte man von Großbritannien in die Niederlande LAUFEN', 'desc': 'Früher konnte man von Großbritannien in die Niederlande LAUFEN.'}, 'ar': {'title': 'كان بالإمكان السير من بريطانيا إلى هولندا', 'desc': 'كان بالإمكان السير من بريطانيا إلى هولندا.'}, 'ja': {'title': '昔はイギリスからオランダまで歩けた', 'desc': '昔はイギリスからオランダまで歩けた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-093-doggerland", title=META["title"], seed=293, music=[(0, "wonder"), (4, "somber")], emphasis={"walk", "Doggerland", "mammoth", "island"})
