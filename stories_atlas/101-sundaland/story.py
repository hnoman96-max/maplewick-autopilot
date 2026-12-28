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
 ("These islands used to be part of mainland Asia.", {"flat": {"cam": (107.5, 4.5, 1750), "shallow": (200, DRY, 0.0, 0.8, None)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}}),
 ("In the last ice age, the sea was about a hundred and twenty meters lower. You could walk from Thailand to Borneo.", {"flat": {"cam": [(107, 3, 1900), (109, 2, 1600)], "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}, "text": [("pill", "SEA LESS THAN 200 M DEEP", 0.3, DRY), ("big", "-120 m", 2.4, Y)]}),
 ("Borneo, Java and Sumatra were all joined, in one huge land called Sundaland.", {"flat": {"cam": (108, 0.5, 1850), "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}, "labels": [(114, 0.4, "Borneo", 0.1), (110.2, -8.0, "Java", 0.6), (101.6, -1.2, "Sumatra", 1.1), (107.6, 4.6, "Sundaland", 3.2)]}),
 ("Then the ice melted, the sea came back, and the higher ground became islands.", {"flat": {"cam": (108, 1.5, 1750), "shallow": (200, DRY, -3, 1.8, None, 0.8)}, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}}),
 ("Which island would you walk to first?", {"cam": [(108, 2, 2.6), (105, 10, 1.0)], "move": 2.0, "hl": {"THA": (O, 245), "IDN": (B, 235), "MYS": (Y, 225)}, "text": [("title", "BEFORE THE ISLANDS", 0.1, Y)]}),
]
META = {'title': 'You Could Once WALK From Thailand to Borneo', 'desc': 'In the last ice age, Borneo, Java and Sumatra were joined to mainland Asia in one land called Sundaland. The shading shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': "Wikipedia ('Sundaland', 'Sunda Shelf'); PMC3145692.", 'tags': ['sundaland', 'borneo', 'indonesia', 'thailand', 'ice age'], 'cover': {'line': 2, 'off': 3.6, 'text': ['WALK FROM', 'THAILAND TO BORNEO'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Antes podías CAMINAR de Tailandia a Borneo', 'desc': 'Borneo, Java y Sumatra estuvieron unidas a Asia.', 'lines': ['Estas islas eran parte del continente asiático.', 'En la última glaciación, el mar estaba unos ciento veinte metros más bajo. Podías caminar de Tailandia a Borneo.', 'Borneo, Java y Sumatra estaban unidas en una enorme tierra llamada Sundalandia.', 'Luego se derritió el hielo, volvió el mar, y las tierras más altas se convirtieron en islas.', '¿A qué isla irías caminando primero?']}, 'pt': {'title': 'Já deu para ANDAR da Tailândia até Bornéu', 'desc': 'Bornéu, Java e Sumatra já foram ligadas à Ásia.', 'lines': ['Estas ilhas já fizeram parte do continente asiático.', 'Na última era do gelo, o mar era cerca de cento e vinte metros mais baixo. Dava para andar da Tailândia até Bornéu.', 'Bornéu, Java e Sumatra eram ligadas em uma terra enorme chamada Sundalândia.', 'Depois o gelo derreteu, o mar voltou, e as terras mais altas viraram ilhas.', 'Para qual ilha você andaria primeiro?']}, 'hi': {'title': 'कभी थाईलैंड से बोर्नियो पैदल जाया जा सकता था', 'desc': 'बोर्नियो, जावा और सुमात्रा कभी एशिया से जुड़े थे।', 'lines': ['ये द्वीप कभी एशिया की मुख्य भूमि का हिस्सा थे।', 'पिछले हिमयुग में समुद्र लगभग एक सौ बीस मीटर नीचे था। आप थाईलैंड से बोर्नियो पैदल जा सकते थे।', 'बोर्नियो, जावा और सुमात्रा सब जुड़े हुए थे, सुंडालैंड नाम की एक विशाल ज़मीन में।', 'फिर बर्फ़ पिघली, समुद्र लौटा, और ऊँची ज़मीन द्वीप बन गई।', 'आप सबसे पहले किस द्वीप तक पैदल जाते?']}, 'id': {'title': 'Dulu Orang Bisa BERJALAN KAKI dari Thailand ke Kalimantan', 'desc': 'Kalimantan, Jawa, dan Sumatra pernah menyatu dengan Asia.', 'lines': ['Pulau-pulau ini dulu bagian dari daratan Asia.', 'Pada zaman es terakhir, laut sekitar seratus dua puluh meter lebih rendah. Orang bisa berjalan kaki dari Thailand ke Kalimantan.', 'Kalimantan, Jawa, dan Sumatra menyatu dalam satu daratan luas bernama Sundaland.', 'Lalu es mencair, laut kembali, dan tanah yang lebih tinggi menjadi pulau.', 'Pulau mana yang pertama kamu datangi dengan berjalan kaki?']}, 'fr': {'title': 'On pouvait autrefois MARCHER de la Thaïlande à Bornéo', 'desc': 'On pouvait autrefois MARCHER de la Thaïlande à Bornéo.'}, 'de': {'title': 'Früher konnte man von Thailand nach Borneo LAUFEN', 'desc': 'Früher konnte man von Thailand nach Borneo LAUFEN.'}, 'ar': {'title': 'كان بالإمكان السير من تايلاند إلى بورنيو', 'desc': 'كان بالإمكان السير من تايلاند إلى بورنيو.'}, 'ja': {'title': '昔はタイからボルネオまで歩けた', 'desc': '昔はタイからボルネオまで歩けた.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-101-sundaland", title=META["title"], seed=301, music=[(0, "wonder"), (3, "somber")], emphasis={"walk", "Thailand", "Borneo", "Sundaland"})
