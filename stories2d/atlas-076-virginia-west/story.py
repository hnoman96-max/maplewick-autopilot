"""Virginia Goes Further WEST Than Detroit. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Virginia's western tip in Lee County near Cumberland Gap, 83.68 W; Detroit 83.05 W; West Virginia's westernmost point ~82.64 W. All of Lee County lies west of all of West Virginia (Howder Family blog; Wikipedia 'Lee County, Virginia').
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


VA = [(-83.68, 36.6), (-81.68, 36.59), (-80.0, 36.54), (-75.87, 36.55), (-76.0, 37.0), (-76.3, 37.9), (-77.0, 38.3), (-77.1, 38.9), (-77.7, 39.3), (-78.35, 39.45), (-78.9, 38.8), (-79.65, 38.6), (-80.3, 37.5), (-81.2, 37.25), (-81.97, 37.54), (-82.7, 37.1), (-83.68, 36.6)]
TIP, DET = (-83.68, 36.6), (-83.05, 42.33)
S = [
 ("Virginia, on the Atlantic coast, stretches further west than Detroit.", {"flat": {"cam": (-81, 39, 2500)}, "hl": {"CAN": (W, 60)}, "dots": [(*TIP, Y, 0.0), (*DET, B, 0.0)], "labels": [(*DET, "Detroit", 0.1), (-78.6, 36.9, "Virginia", 0.1)], "lines": [(VA, O, 8, 0.0, 1.0), lon(-83.05, 42.3, 35.5, 1.2, 1.2, B)]}),
 ("The state narrows into a long, thin point in the Appalachian Mountains.", {"flat": {"cam": [(-79, 37.8, 3600), (-82.8, 36.8, 9000)], "move": 3.2}, "dots": [(*TIP, Y, 0.0)], "lines": [(VA, O, 8, 0.0, 0.01)], "text": [("pill", "THE APPALACHIANS", 1.2, G)]}),
 ("It's so far west that this county is west of every part of West Virginia.", {"flat": {"cam": (-81.2, 38.3, 4600)}, "dots": [(*TIP, Y, 0.0)], "lines": [(VA, O, 8, 0.0, 0.01), lon(-82.64, 41, 35.5, 0.6, 1.4, W)], "text": [("pill", "WEST OF WEST VIRGINIA", 1.6, Y)]}),
 ("The tip ends at the Cumberland Gap, a famous mountain pass that settlers used to cross into Kentucky.", {"flat": {"cam": (-83.4, 36.7, 12000)}, "dots": [(*TIP, Y, 0.0)], "labels": [(-83.4, 36.42, "Cumberland Gap", 0.4)], "lines": [(VA, O, 8, 0.0, 0.01), ([(-82.4, 36.5), (-83.1, 36.6), (-83.7, 36.6), (-84.2, 37.0)], Y, 9, 1.4, 2.0)]}),
 ("So which Virginia is really the western one?", {"cam": [(-81, 38, 5.0), (-85, 40, 1.1)], "move": 2.2, "lines": [(VA, O, 7, 0.0, 0.01)], "text": [("title", "THE REAL WEST VIRGINIA?", 0.1, Y)]}),
]
META = {'title': 'Virginia Goes Further WEST Than Detroit', 'desc': "Virginia's far southwestern tip, at the Cumberland Gap, lies at about 83.7 degrees west, further west than Detroit and west of every part of West Virginia.", 'sources': "Wikipedia ('Lee County, Virginia', 'Cumberland Gap'); Howder Family (Virginia, West of West Virginia).", 'tags': ['virginia', 'west virginia', 'detroit', 'cumberland gap', 'longitude', 'map facts'], 'cover': {'line': 0, 'off': 2.6, 'text': ['VIRGINIA IS WEST', 'OF DETROIT'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Virginia llega más al OESTE que Detroit', 'desc': 'La punta de Virginia está al oeste de Detroit y de toda Virginia Occidental.', 'lines': ['Virginia, en la costa atlántica, llega más al oeste que Detroit.', 'El estado se estrecha en una punta larga y fina en los montes Apalaches.', 'Está tan al oeste que este condado queda al oeste de toda Virginia Occidental.', 'La punta termina en el paso de Cumberland, un famoso paso de montaña que los colonos usaban para llegar a Kentucky.', 'Entonces, ¿cuál es de verdad la Virginia occidental?']}, 'pt': {'title': 'A Virgínia vai mais a OESTE que Detroit', 'desc': 'A ponta da Virgínia fica a oeste de Detroit e de toda a Virgínia Ocidental.', 'lines': ['A Virgínia, no litoral atlântico, vai mais a oeste que Detroit.', 'O estado se estreita numa ponta longa e fina nos montes Apalaches.', 'Ela fica tão a oeste que este condado está a oeste de toda a Virgínia Ocidental.', 'A ponta termina no Cumberland Gap, um famoso passo de montanha que os colonos usavam para chegar ao Kentucky.', 'Então qual é a verdadeira Virgínia ocidental?']}, 'hi': {'title': 'वर्जीनिया डेट्रॉइट से भी ज़्यादा पश्चिम तक जाता है', 'desc': 'वर्जीनिया का सिरा डेट्रॉइट और पूरे वेस्ट वर्जीनिया से पश्चिम में है।', 'lines': ['अटलांटिक तट पर बसा वर्जीनिया डेट्रॉइट से भी ज़्यादा पश्चिम तक फैला है।', 'यह राज्य एपलाचियन पहाड़ों में एक लंबी, पतली नोक में सिकुड़ जाता है।', 'यह इतना पश्चिम में है कि यह काउंटी पूरे वेस्ट वर्जीनिया से पश्चिम में है।', 'यह नोक कंबरलैंड गैप पर ख़त्म होती है, एक मशहूर पहाड़ी दर्रा जिससे बसने वाले लोग केंटकी जाते थे।', 'तो असली पश्चिमी वर्जीनिया कौन-सा है?']}, 'id': {'title': 'Virginia Membentang Lebih ke BARAT daripada Detroit', 'desc': 'Ujung Virginia ada di barat Detroit dan seluruh Virginia Barat.', 'lines': ['Virginia, di pesisir Atlantik, membentang lebih ke barat daripada Detroit.', 'Negara bagian ini menyempit menjadi ujung panjang dan tipis di Pegunungan Appalachia.', 'Letaknya begitu barat sampai county ini berada di barat seluruh Virginia Barat.', 'Ujungnya berakhir di Cumberland Gap, celah gunung terkenal yang dipakai para pemukim untuk menyeberang ke Kentucky.', 'Jadi, Virginia mana yang sebenarnya barat?']}, 'fr': {'title': "La Virginie va plus à l'OUEST que Detroit", 'desc': "La Virginie va plus à l'OUEST que Detroit."}, 'de': {'title': 'Virginia reicht weiter nach WESTEN als Detroit', 'desc': 'Virginia reicht weiter nach WESTEN als Detroit.'}, 'ar': {'title': 'فرجينيا تمتد غربًا أبعد من ديترويت', 'desc': 'فرجينيا تمتد غربًا أبعد من ديترويت.'}, 'ja': {'title': 'バージニア州はデトロイトより西まで伸びている', 'desc': 'バージニア州はデトロイトより西まで伸びている.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-076-virginia-west", title=META["title"], seed=276, music=[(0, "curious"), (3, "wonder")], emphasis={"Virginia", "west", "Detroit", "Cumberland"})
