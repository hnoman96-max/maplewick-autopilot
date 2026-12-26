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
 ("You could once walk from Britain to the Netherlands.", {"flat": {"cam": (2.5, 54.6, 2300), "shallow": (200, DRY, 0.5, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}}),
 ("The North Sea is shallow. And in the last ice age, sea level was about a hundred and twenty meters lower.", {"flat": {"cam": [(3, 55.5, 1700), (3, 55, 2000)], "shallow": (200, DRY, -2.0, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "text": [("pill", "SEA LESS THAN 200 M DEEP", 0.3, DRY), ("big", "-120 m", 3.0, Y)]}),
 ("So there was land here. Today, we call it Doggerland.", {"flat": {"cam": (3, 54.8, 2900), "shallow": (200, DRY, -2.0, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "labels": [(3.0, 54.6, "Doggerland", 1.4)]}),
 ("People hunted here. Fishing boats have pulled up their tools, and mammoth bones, from the seabed.", {"flat": {"cam": [(3, 54.5, 2900), (2.4, 53.6, 5200)], "move": 3.5, "shallow": (200, DRY, -2.0, 1.0, None)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "dots": [(2.1, 53.15, R, 1.6)], "text": [("pill", "1931: A HARPOON", 1.8, R)]}),
 ("Then the sea rose, and about eight thousand years ago, Britain became an island.", {"flat": {"cam": [(2.5, 54.4, 3000), (0, 55, 1900)], "move": 4.0, "shallow": (200, DRY, -2.0, 1.6, None, 1.2)}, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "text": [("pill", "8,000 YEARS AGO", 2.0, B)]}),
 ("Had you heard of Doggerland?", {"cam": [(3, 54, 3.0), (3, 45, 1.0)], "move": 2.0, "hl": {"GBR": (B, 240), "NLD": (O, 240)}, "text": [("title", "THE LOST LAND", 0.1, Y)]}),
]
META = {'title': 'You Could Once WALK From Britain to the Netherlands', 'desc': 'In the last ice age the North Sea was partly dry land. Doggerland joined Britain to the rest of Europe until the rising sea covered it about 8,000 years ago. The shading on the map shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': 'Live Science and Antiquity (2020) on Doggerland and the Storegga tsunami; Hakai Magazine and National Geographic on the 1931 harpoon and mammoth bones.', 'tags': ['doggerland', 'north sea', 'ice age', 'britain', 'lost land'], 'cover': {'line': 2, 'off': 3.0, 'text': ["BRITAIN WASN'T", 'AN ISLAND'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Antes podías CAMINAR de Gran Bretaña a los Países Bajos', 'desc': 'Doggerland unía Gran Bretaña con Europa hasta hace unos 8.000 años.', 'lines': ['Antes se podía caminar de Gran Bretaña a los Países Bajos.', 'El mar del Norte es poco profundo. Y en la última glaciación, el nivel del mar era unos ciento veinte metros más bajo.', 'Así que aquí había tierra. Hoy la llamamos Doggerland.', 'Aquí cazaba gente. Los barcos de pesca han sacado del fondo sus herramientas y huesos de mamut.', 'Luego subió el mar, y hace unos ocho mil años, Gran Bretaña se convirtió en una isla.', '¿Habías oído hablar de Doggerland?']}, 'pt': {'title': 'Já deu para ANDAR da Grã-Bretanha até a Holanda', 'desc': 'A Doggerland ligava a Grã-Bretanha à Europa até cerca de 8.000 anos atrás.', 'lines': ['Já foi possível andar da Grã-Bretanha até os Países Baixos.', 'O mar do Norte é raso. E na última era do gelo, o nível do mar era cerca de cento e vinte metros mais baixo.', 'Então havia terra aqui. Hoje a chamamos de Doggerland.', 'Pessoas caçavam aqui. Barcos de pesca já tiraram do fundo suas ferramentas e ossos de mamute.', 'Depois o mar subiu, e há cerca de oito mil anos a Grã-Bretanha virou uma ilha.', 'Você já tinha ouvido falar da Doggerland?']}, 'hi': {'title': 'कभी ब्रिटेन से नीदरलैंड पैदल जाया जा सकता था', 'desc': 'डॉगरलैंड ने लगभग 8,000 साल पहले तक ब्रिटेन को यूरोप से जोड़ा हुआ था।', 'lines': ['कभी आप ब्रिटेन से नीदरलैंड तक पैदल जा सकते थे।', 'उत्तरी सागर उथला है। और पिछले हिमयुग में समुद्र का स्तर लगभग एक सौ बीस मीटर नीचे था।', 'इसलिए यहाँ ज़मीन थी। आज हम इसे डॉगरलैंड कहते हैं।', 'यहाँ लोग शिकार करते थे। मछली पकड़ने वाली नावों ने समुद्र तल से उनके औज़ार और मैमथ की हड्डियाँ निकाली हैं।', 'फिर समुद्र बढ़ा, और लगभग आठ हज़ार साल पहले ब्रिटेन एक द्वीप बन गया।', 'क्या आपने डॉगरलैंड के बारे में सुना था?']}, 'id': {'title': 'Dulu Orang Bisa BERJALAN KAKI dari Inggris ke Belanda', 'desc': 'Doggerland menghubungkan Britania dengan Eropa sampai sekitar 8.000 tahun lalu.', 'lines': ['Dulu orang bisa berjalan kaki dari Britania ke Belanda.', 'Laut Utara itu dangkal. Dan pada zaman es terakhir, permukaan laut sekitar seratus dua puluh meter lebih rendah.', 'Jadi dulu di sini ada daratan. Sekarang kita menyebutnya Doggerland.', 'Orang berburu di sini. Kapal nelayan pernah mengangkat perkakas mereka dan tulang mamut dari dasar laut.', 'Lalu laut naik, dan sekitar delapan ribu tahun lalu Britania menjadi pulau.', 'Pernah dengar tentang Doggerland?']}, 'fr': {'title': 'On pouvait autrefois MARCHER de la Grande-Bretagne aux Pays-Bas', 'desc': 'On pouvait autrefois MARCHER de la Grande-Bretagne aux Pays-Bas.'}, 'de': {'title': 'Früher konnte man von Großbritannien in die Niederlande LAUFEN', 'desc': 'Früher konnte man von Großbritannien in die Niederlande LAUFEN.'}, 'ar': {'title': 'كان بالإمكان السير من بريطانيا إلى هولندا', 'desc': 'كان بالإمكان السير من بريطانيا إلى هولندا.'}, 'ja': {'title': '昔はイギリスからオランダまで歩けた', 'desc': '昔はイギリスからオランダまで歩けた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-093-doggerland", title=META["title"], seed=293, music=[(0, "wonder"), (4, "somber")], emphasis={"walk", "Doggerland", "mammoth", "island"})
