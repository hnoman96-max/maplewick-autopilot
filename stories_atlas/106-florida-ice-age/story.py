"""FLORIDA Used to Be Twice This Size. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Sea level ~120 m lower at the Last Glacial Maximum and Florida about double its present size (Florida Atlantic University 'Sea Change' explainer); ancient beaches 50-100 miles west of today's west coast, and archaeologists searching the seabed (NOAA Ocean Exploration, Submerged New World). Shading = Natural Earth sea under 200 m, not an exact ancient coastline.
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
FLB = [(-87.6, 30.3), (-87.45, 31.0), (-85.0, 31.0), (-84.86, 30.7), (-82.21, 30.57), (-82.05, 30.36), (-82.0, 30.75), (-81.45, 30.71)]
S = [
 ("Florida used to be about twice this big.", {"flat": {"cam": (-83, 27.8, 3700), "shallow": (200, DRY, 0.7, 1.0, None)}, "hl": {"USA": (O, 240)}, "lines": [(FLB, W, 6, -9, 1)]}),
 ("In the last ice age, so much water was frozen that the sea was about a hundred and twenty meters lower.", {"flat": {"cam": [(-83, 27.5, 3000), (-83, 27.8, 3700)], "shallow": (200, DRY, 2.6, 1.4, None)}, "hl": {"USA": (O, 240)}, "lines": [(FLB, W, 6, -9, 1)], "text": [("big", "-120 m", 3.6, Y)]}),
 ("The shallow sea west of Florida was dry land. The beach was up to a hundred and sixty kilometers further out.", {"flat": {"cam": (-83.6, 28, 4600), "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"USA": (O, 240)}, "lines": [(FLB, W, 6, -9, 1), ([(-82.8, 28.0), (-84.45, 28.0)], Y, 12, 2.6, 1.4)], "text": [("pill", "SEA LESS THAN 200 M DEEP", 0.3, DRY), ("big", "160 km", 3.8, Y)]}),
 ("Archaeologists now search this seabed for traces of the people who lived there.", {"flat": {"cam": [(-83.6, 28, 4300), (-84, 29, 6500)], "move": 4.0, "shallow": (200, DRY, -3, 1.0, None)}, "hl": {"USA": (O, 240)}, "lines": [(FLB, W, 6, -9, 1)], "text": [("pill", "SEARCHING THE SEABED", 1.0, B)]}),
 ("Could you picture Florida this wide?", {"cam": [(-83, 28, 4.0), (-85, 30, 1.0)], "move": 2.0, "hl": {"USA": (O, 240)}, "text": [("title", "THE OTHER HALF", 0.1, Y)]}),
]
META = {'title': 'FLORIDA Used to Be Twice This Size', 'desc': 'In the last ice age, sea level was about 120 meters lower and Florida was about twice its present size. The shading shows sea that is less than 200 m deep today; it is a guide, not an exact ancient coastline.', 'sources': 'Florida Atlantic University (Sea Change explainer); NOAA Ocean Exploration (Exploring the Submerged New World).', 'tags': ['florida', 'ice age', 'sea level', 'gulf coast', 'lost land'], 'cover': {'line': 1, 'off': 5.0, 'text': ['FLORIDA WAS', 'TWICE THIS SIZE'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'FLORIDA era el doble de grande', 'desc': 'En la última glaciación, Florida tenía cerca del doble de su tamaño actual.', 'lines': ['Florida era más o menos el doble de grande.', 'En la última glaciación había tanta agua congelada que el mar estaba unos ciento veinte metros más bajo.', 'El mar poco profundo al oeste de Florida era tierra firme. La playa estaba hasta ciento sesenta kilómetros más lejos.', 'Hoy los arqueólogos buscan en este fondo marino rastros de la gente que vivía allí.', '¿Te imaginabas Florida tan ancha?']}, 'pt': {'title': 'A FLÓRIDA já teve o dobro do tamanho', 'desc': 'Na última era do gelo, a Flórida tinha cerca do dobro do tamanho atual.', 'lines': ['A Flórida já teve cerca do dobro deste tamanho.', 'Na última era do gelo, havia tanta água congelada que o mar estava cerca de cento e vinte metros mais baixo.', 'O mar raso a oeste da Flórida era terra firme. A praia ficava até cento e sessenta quilômetros mais longe.', 'Hoje arqueólogos procuram nesse fundo do mar sinais das pessoas que viviam ali.', 'Você imaginava a Flórida tão larga?']}, 'hi': {'title': 'फ़्लोरिडा कभी इससे दोगुना बड़ा था', 'desc': 'पिछले हिमयुग में फ़्लोरिडा आज से लगभग दोगुना था।', 'lines': ['फ़्लोरिडा कभी लगभग इससे दोगुना बड़ा था।', 'पिछले हिमयुग में इतना पानी जमा हुआ था कि समुद्र लगभग एक सौ बीस मीटर नीचे था।', 'फ़्लोरिडा के पश्चिम का उथला समुद्र सूखी ज़मीन था। समुद्र तट एक सौ साठ किलोमीटर तक आगे था।', 'अब पुरातत्वविद इस समुद्र तल में वहाँ रहने वाले लोगों के निशान खोजते हैं।', 'क्या आपने फ़्लोरिडा को इतना चौड़ा सोचा था?']}, 'id': {'title': 'FLORIDA Dulu Dua Kali Lebih Besar', 'desc': 'Pada zaman es terakhir, Florida sekitar dua kali ukurannya sekarang.', 'lines': ['Florida dulu kira-kira dua kali lebih besar dari ini.', 'Pada zaman es terakhir, begitu banyak air membeku sampai laut sekitar seratus dua puluh meter lebih rendah.', 'Laut dangkal di barat Florida adalah daratan kering. Pantainya sampai seratus enam puluh kilometer lebih jauh.', 'Kini para arkeolog mencari jejak orang yang pernah tinggal di sana di dasar laut ini.', 'Bisakah kamu membayangkan Florida selebar ini?']}, 'fr': {'title': 'La FLORIDE était deux fois plus grande', 'desc': 'La FLORIDE était deux fois plus grande.'}, 'de': {'title': 'FLORIDA war früher doppelt so groß', 'desc': 'FLORIDA war früher doppelt so groß.'}, 'ar': {'title': 'كانت فلوريدا ضعف هذا الحجم', 'desc': 'كانت فلوريدا ضعف هذا الحجم.'}, 'ja': {'title': 'フロリダは昔、今の2倍の大きさだった', 'desc': 'フロリダは昔、今の2倍の大きさだった.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-106-florida-ice-age", title=META["title"], seed=306, music=[(0, "wonder"), (3, "curious")], emphasis={"Florida", "twice", "dry", "seabed"})
