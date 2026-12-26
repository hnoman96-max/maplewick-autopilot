"""You Could Once WALK From Thailand to Borneo. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Sundaland: Malay Peninsula, Borneo, Java and Sumatra joined to mainland Asia when sea level was ~120 m lower; outline close to the 120 m isobath (Wikipedia 'Sundaland'; PMC3145692). Shading = Natural Earth sea under 200 m, not an exact ancient coastline.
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
 ("You could once walk from Thailand to Borneo.", {"flat": {"cam": (107.5, 4.5, 1750), "shallow": (200, DRY, 0.5, 1.0, None)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}}),
 ("The sea between them is shallow. In the last ice age, sea level was about a hundred and twenty meters lower.", {"flat": {"cam": [(107, 3, 1900), (109, 2, 1600)], "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}, "text": [("pill", "SEA LESS THAN 200 M DEEP", 0.3, DRY), ("big", "-120 m", 3.4, Y)]}),
 ("Borneo, Java and Sumatra were joined to Asia. This huge land is called Sundaland.", {"flat": {"cam": (108, 0.5, 1850), "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}, "labels": [(114, 0.4, "Borneo", 0.1), (110.2, -8.0, "Java", 0.6), (101.6, -1.2, "Sumatra", 1.1), (107.6, 4.6, "Sundaland", 3.2)]}),
 ("Then the ice melted, the sea came back, and the higher ground became islands.", {"flat": {"cam": (108, 1.5, 1750), "shallow": (200, DRY, -3, 1.8, None, 0.8)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}}),
 ("Which island would you have walked to?", {"cam": [(108, 2, 2.6), (105, 10, 1.0)], "move": 2.0, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}, "text": [("title", "BEFORE THE ISLANDS", 0.1, Y)]}),
]
META = {'title': 'You Could Once WALK From Thailand to Borneo', 'desc': 'In the last ice age, Borneo, Java and Sumatra were joined to mainland Asia in one land called Sundaland. The shading shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': "Wikipedia ('Sundaland', 'Sunda Shelf'); PMC3145692.", 'tags': ['sundaland', 'borneo', 'indonesia', 'thailand', 'ice age'], 'cover': {'line': 2, 'off': 3.6, 'text': ['WALK FROM', 'THAILAND TO BORNEO'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Antes podías CAMINAR de Tailandia a Borneo', 'desc': 'Borneo, Java y Sumatra estuvieron unidas a Asia.', 'lines': ['Antes se podía caminar de Tailandia a Borneo.', 'El mar entre ambos es poco profundo. En la última glaciación, el nivel del mar era unos ciento veinte metros más bajo.', 'Borneo, Java y Sumatra estaban unidas a Asia. Esta enorme tierra se llama Sundalandia.', 'Luego se derritió el hielo, volvió el mar, y las tierras más altas se convirtieron en islas.', '¿A qué isla habrías ido caminando?']}, 'pt': {'title': 'Já deu para ANDAR da Tailândia até Bornéu', 'desc': 'Bornéu, Java e Sumatra já foram ligadas à Ásia.', 'lines': ['Já foi possível andar da Tailândia até Bornéu.', 'O mar entre eles é raso. Na última era do gelo, o nível do mar era cerca de cento e vinte metros mais baixo.', 'Bornéu, Java e Sumatra eram ligadas à Ásia. Essa terra enorme se chama Sundaland.', 'Depois o gelo derreteu, o mar voltou, e as terras mais altas viraram ilhas.', 'Para qual ilha você teria andado?']}, 'hi': {'title': 'कभी थाईलैंड से बोर्नियो पैदल जाया जा सकता था', 'desc': 'बोर्नियो, जावा और सुमात्रा कभी एशिया से जुड़े थे।', 'lines': ['कभी आप थाईलैंड से बोर्नियो तक पैदल जा सकते थे।', 'इनके बीच का समुद्र उथला है। पिछले हिमयुग में समुद्र का स्तर लगभग एक सौ बीस मीटर नीचे था।', 'बोर्नियो, जावा और सुमात्रा एशिया से जुड़े हुए थे। इस विशाल ज़मीन को सुंडालैंड कहते हैं।', 'फिर बर्फ़ पिघली, समुद्र लौट आया, और ऊँची ज़मीन द्वीप बन गई।', 'आप किस द्वीप तक पैदल जाते?']}, 'id': {'title': 'Dulu Orang Bisa BERJALAN KAKI dari Thailand ke Kalimantan', 'desc': 'Kalimantan, Jawa, dan Sumatra pernah menyatu dengan Asia.', 'lines': ['Dulu orang bisa berjalan kaki dari Thailand ke Kalimantan.', 'Laut di antaranya dangkal. Pada zaman es terakhir, permukaan laut sekitar seratus dua puluh meter lebih rendah.', 'Kalimantan, Jawa, dan Sumatra menyatu dengan Asia. Daratan luas ini disebut Sundaland.', 'Lalu es mencair, laut kembali, dan tanah yang lebih tinggi menjadi pulau-pulau.', 'Pulau mana yang akan kamu datangi dengan berjalan kaki?']}, 'fr': {'title': 'On pouvait autrefois MARCHER de la Thaïlande à Bornéo', 'desc': 'On pouvait autrefois MARCHER de la Thaïlande à Bornéo.'}, 'de': {'title': 'Früher konnte man von Thailand nach Borneo LAUFEN', 'desc': 'Früher konnte man von Thailand nach Borneo LAUFEN.'}, 'ar': {'title': 'كان بالإمكان السير من تايلاند إلى بورنيو', 'desc': 'كان بالإمكان السير من تايلاند إلى بورنيو.'}, 'ja': {'title': '昔はタイからボルネオまで歩けた', 'desc': '昔はタイからボルネオまで歩けた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-101-sundaland", title=META["title"], seed=301, music=[(0, "wonder"), (3, "somber")], emphasis={"walk", "Thailand", "Borneo", "Sundaland"})
