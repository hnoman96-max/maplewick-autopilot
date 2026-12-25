"""Canada's Biggest City Is SOUTH of Minneapolis. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Toronto 43.7 N; Minneapolis 44.98 N; Portland, Oregon 45.5 N; Seattle 47.6 N; Milan 45.5 N. The Canada-US border runs along 49 N in the west and dips to ~41.7 N at Lake Erie.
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


TOR = (-79.42, 43.7)
US = [(-93.25, 44.98, "Minneapolis"), (-122.68, 45.52, "Portland"), (-122.34, 47.57, "Seattle")]
S = [
 ("Canada's biggest city is further south than Minneapolis.", {"flat": {"cam": (-87, 44, 1900)}, "hl": {"CAN": (R, 220)}, "dots": [(*TOR, Y, 0.0), (-93.25, 44.98, B, 0.0)], "labels": [(*TOR, "Toronto", 0.1), (-93.25, 44.98, "Minneapolis", 0.1)], "lines": [lat(43.7, -79.4, -96, 0.5)]}),
 ("Toronto is also south of Portland and Seattle, on the other side of the United States.", {"flat": {"cam": (-101, 44, 880)}, "hl": {"CAN": (R, 220)}, "dots": [(*TOR, Y, 0.0)] + [(a, b, B, 0.4 + 0.5 * i) for i, (a, b, n) in enumerate(US[1:])], "labels": [(*TOR, "Toronto", 0.1), (-119.5, 44.3, "Portland", 0.5), (-119.0, 47.8, "Seattle", 1.0)], "lines": [lat(43.7, -79.4, -126, 0.2, 1.8)]}),
 ("In the west, the border is a straight line. But at the Great Lakes, Canada dips down like a wedge between Michigan and New York.", {"flat": {"cam": [(-105, 48, 1300), (-80, 43.6, 3600)], "move": 4.5}, "hl": {"CAN": (R, 220)}, "dots": [(*TOR, Y, 2.0)], "text": [("pill", "CANADA DIPS SOUTH", 3.4, R)]}),
 ("That southern wedge is where a huge share of Canadians live.", {"flat": {"cam": (-80, 44, 2600)}, "hl": {"CAN": (R, 220)}, "dots": [(*TOR, Y, 0.0), (-79.87, 43.26, W, 0.4), (-81.25, 42.98, W, 0.6), (-83.0, 42.3, W, 0.8), (-75.7, 45.4, W, 1.0), (-80.5, 43.45, W, 1.2)], "text": [("pill", "SOUTHERN ONTARIO", 0.8, Y)]}),
 ("Did you picture Canada further north?", {"cam": [(-85, 44, 2.2), (-90, 45, 1.0)], "move": 2.0, "hl": {"CAN": (R, 220)}, "text": [("title", "TORONTO IS SOUTH", 0.1, Y)]}),
]
META = {'title': "Canada's Biggest City Is SOUTH of Minneapolis", 'desc': 'Toronto, at 43.7 degrees north, is further south than Minneapolis, Portland and Seattle. At the Great Lakes, Canada dips down between Michigan and New York, and that is where a large share of Canadians live.', 'sources': 'City coordinates; Statistics Canada (population of southern Ontario).', 'tags': ['toronto', 'canada', 'minneapolis', 'seattle', 'latitude', 'map facts'], 'cover': {'line': 0, 'off': 2.0, 'text': ['TORONTO IS SOUTH', 'OF MINNEAPOLIS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'La ciudad más grande de Canadá está al SUR de Mineápolis', 'desc': 'Toronto está más al sur que Mineápolis, Portland y Seattle.', 'lines': ['La ciudad más grande de Canadá está más al sur que Mineápolis.', 'Toronto también está al sur de Portland y Seattle, al otro lado de Estados Unidos.', 'En el oeste la frontera es una línea recta. Pero en los Grandes Lagos, Canadá baja como una cuña entre Míchigan y Nueva York.', 'En esa cuña del sur vive una enorme parte de los canadienses.', '¿Te imaginabas Canadá más al norte?']}, 'pt': {'title': 'A maior cidade do Canadá fica ao SUL de Minneapolis', 'desc': 'Toronto fica mais ao sul que Minneapolis, Portland e Seattle.', 'lines': ['A maior cidade do Canadá fica mais ao sul que Minneapolis.', 'Toronto também fica ao sul de Portland e Seattle, do outro lado dos Estados Unidos.', 'No oeste, a fronteira é uma linha reta. Mas nos Grandes Lagos, o Canadá desce como uma cunha entre Michigan e Nova York.', 'É nessa cunha do sul que vive uma enorme parte dos canadenses.', 'Você imaginava o Canadá mais ao norte?']}, 'hi': {'title': 'कनाडा का सबसे बड़ा शहर मिनियापोलिस के दक्षिण में है', 'desc': 'टोरंटो मिनियापोलिस, पोर्टलैंड और सिएटल से ज़्यादा दक्षिण में है।', 'lines': ['कनाडा का सबसे बड़ा शहर मिनियापोलिस से ज़्यादा दक्षिण में है।', 'टोरंटो अमेरिका के दूसरे छोर पर बसे पोर्टलैंड और सिएटल से भी दक्षिण में है।', 'पश्चिम में सीमा एक सीधी रेखा है। लेकिन ग्रेट लेक्स पर कनाडा मिशिगन और न्यूयॉर्क के बीच एक कील की तरह नीचे उतरता है।', 'इसी दक्षिणी हिस्से में कनाडा के बहुत सारे लोग रहते हैं।', 'क्या आपने कनाडा को और उत्तर में सोचा था?']}, 'id': {'title': 'Kota Terbesar Kanada Ada di SELATAN Minneapolis', 'desc': 'Toronto lebih selatan daripada Minneapolis, Portland, dan Seattle.', 'lines': ['Kota terbesar di Kanada terletak lebih ke selatan daripada Minneapolis.', 'Toronto juga lebih selatan daripada Portland dan Seattle, di sisi lain Amerika Serikat.', 'Di barat, perbatasannya garis lurus. Tapi di Danau-Danau Besar, Kanada menjorok ke bawah seperti baji di antara Michigan dan New York.', 'Di baji selatan itulah sebagian besar warga Kanada tinggal.', 'Apakah kamu membayangkan Kanada lebih ke utara?']}, 'fr': {'title': 'La plus grande ville du Canada est au SUD de Minneapolis', 'desc': 'La plus grande ville du Canada est au SUD de Minneapolis.'}, 'de': {'title': 'Kanadas größte Stadt liegt SÜDLICH von Minneapolis', 'desc': 'Kanadas größte Stadt liegt SÜDLICH von Minneapolis.'}, 'ar': {'title': 'أكبر مدينة في كندا تقع جنوب مينيابوليس', 'desc': 'أكبر مدينة في كندا تقع جنوب مينيابوليس.'}, 'ja': {'title': 'カナダ最大の都市はミネアポリスより南にある', 'desc': 'カナダ最大の都市はミネアポリスより南にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-072-toronto-minneapolis", title=META["title"], seed=272, music=[(0, "curious"), (2, "drive")], emphasis={"Toronto", "south", "Canada", "wedge"})
