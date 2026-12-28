"""You Can Only Drive to This US Town Through CANADA. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Point Roberts, Washington: land access only via one Canadian crossing (Wikipedia); pupils after third grade cross the border four times a day (CTV/CNN 2025); border on the 49th parallel (1846). Outline: Natural Earth 10m.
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


PR = (-123.066, 48.984)
U, K = {"USA": (B, 255), "PTR": (B, 255)}, {"CAN": (R, 255), "CDP": (R, 255)}
S = [
 ("To drive to this American town, you have to go through Canada.", {"flat": {"cam": [(-122.98, 49.03, 60000), (-123.05, 49.0, 150000)], "move": 2.2}, "hl": {**U, **K}, "dots": [(*PR, Y, 0.0)]}),
 ("It's Point Roberts, in Washington State, on the tip of a peninsula that starts in Canada.", {"flat": {"cam": (-123.06, 49.005, 190000)}, "hl": {**U, **K}, "labels": [(-123.062, 48.966, "Point Roberts", 0.3), (-123.07, 49.035, "Canada", 2.4)]}),
 ("The border follows the forty-ninth parallel, and that line cut this little piece off.", {"flat": {"cam": [(-123.05, 49.0, 150000), (-122.98, 49.0, 80000)], "move": 3.5}, "hl": {**U, **K}, "lines": [lat(48.9925, -123.2, -122.6, 0.5, 2.0, Y)], "text": [("pill", "THE 49TH PARALLEL", 1.0, Y)]}),
 ("Older kids here cross the border four times a day, just to go to school and back.", {"flat": {"cam": (-122.95, 49.0, 95000)}, "hl": {**U, **K}, "lines": [([(-123.066, 48.984), (-123.065, 49.03), (-123.0, 49.07), (-122.9, 49.092), (-122.8, 49.07), (-122.757, 49.01), (-122.745, 48.99)], W, 12, 0.6, 2.6)], "text": [("big", "4 TIMES", 1.4, Y), ("sub", "a day", 1.6, W)]}),
 ("Should it stay American, or join Canada?", {"cam": [(-123, 49, 5.0), (-110, 45, 1.1)], "move": 2.2, "hl": {"USA": (B, 240), "CAN": (R, 225)}, "text": [("title", "USA OR CANADA?", 0.1, Y)]}),
]
META = {'title': 'You Can Only Drive to This US Town Through CANADA', 'desc': 'Point Roberts is part of Washington State, but it sits on the tip of a Canadian peninsula. The only road in goes through Canada, and older pupils cross the border four times a day to go to school. The school route on the map is a sketch.', 'sources': "Wikipedia ('Point Roberts–Boundary Bay Border Crossing'); CTV News (2025).", 'tags': ['point roberts', 'washington', 'canada', 'us border', 'exclave'], 'cover': {'line': 1, 'off': 2.0, 'text': ['THIS US TOWN', 'IS IN CANADA?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Solo se llega a este pueblo de EE. UU. pasando por CANADÁ', 'desc': 'Point Roberts está en la punta de una península canadiense.', 'lines': ['Para llegar en coche a este pueblo estadounidense, tienes que pasar por Canadá.', 'Es Point Roberts, en el estado de Washington, en la punta de una península que empieza en Canadá.', 'La frontera sigue el paralelo cuarenta y nueve, y esa línea dejó aislado este pedacito.', 'Los niños mayores cruzan la frontera cuatro veces al día, solo para ir a la escuela y volver.', '¿Debería seguir siendo estadounidense o unirse a Canadá?']}, 'pt': {'title': 'Só dá para chegar a esta cidade dos EUA pelo CANADÁ', 'desc': 'Point Roberts fica na ponta de uma península canadense.', 'lines': ['Para ir de carro a esta cidade americana, você precisa passar pelo Canadá.', 'É Point Roberts, no estado de Washington, na ponta de uma península que começa no Canadá.', 'A fronteira segue o paralelo quarenta e nove, e essa linha cortou este pedacinho.', 'As crianças mais velhas cruzam a fronteira quatro vezes por dia, só para ir à escola e voltar.', 'Ela deveria continuar americana ou se juntar ao Canadá?']}, 'hi': {'title': 'इस अमेरिकी कस्बे तक सड़क सिर्फ़ कनाडा से होकर जाती है', 'desc': 'पॉइंट रॉबर्ट्स एक कनाडाई प्रायद्वीप के सिरे पर है।', 'lines': ['इस अमेरिकी कस्बे तक गाड़ी से जाने के लिए आपको कनाडा से होकर जाना पड़ता है।', 'यह वॉशिंगटन राज्य का पॉइंट रॉबर्ट्स है, एक प्रायद्वीप के सिरे पर जो कनाडा से शुरू होता है।', 'सीमा उनचासवें अक्षांश पर चलती है, और उस रेखा ने इस छोटे टुकड़े को अलग कर दिया।', 'यहाँ के बड़े बच्चे सिर्फ़ स्कूल आने-जाने के लिए दिन में चार बार सीमा पार करते हैं।', 'इसे अमेरिकी रहना चाहिए या कनाडा में मिल जाना चाहिए?']}, 'id': {'title': 'Kota AS ini hanya bisa dicapai lewat KANADA', 'desc': 'Point Roberts ada di ujung semenanjung Kanada.', 'lines': ['Untuk menyetir ke kota Amerika ini, kamu harus lewat Kanada.', 'Ini Point Roberts, di negara bagian Washington, di ujung semenanjung yang berawal di Kanada.', 'Perbatasannya mengikuti garis lintang empat puluh sembilan, dan garis itu memisahkan potongan kecil ini.', 'Anak-anak yang lebih besar menyeberangi perbatasan empat kali sehari, hanya untuk pergi dan pulang sekolah.', 'Haruskah tetap milik Amerika, atau bergabung dengan Kanada?']}, 'fr': {'title': "Pour rouler jusqu'à cette ville des USA, il faut passer par le CANADA", 'desc': "Pour rouler jusqu'à cette ville des USA, il faut passer par le CANADA."}, 'de': {'title': 'In diese US-Stadt fährt man nur durch KANADA', 'desc': 'In diese US-Stadt fährt man nur durch KANADA.'}, 'ar': {'title': 'لا تصل إلى هذه البلدة الأمريكية بالسيارة إلا عبر كندا', 'desc': 'لا تصل إلى هذه البلدة الأمريكية بالسيارة إلا عبر كندا.'}, 'ja': {'title': 'カナダを通らないと行けないアメリカの町', 'desc': 'カナダを通らないと行けないアメリカの町.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-110-point-roberts", title=META["title"], seed=310, music=[(0, "curious"), (3, "drive")], emphasis={"American", "Canada", "four", "border"})
