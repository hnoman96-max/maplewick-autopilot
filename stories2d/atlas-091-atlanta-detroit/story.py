"""ATLANTA Is Further West Than Detroit. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Atlanta 84.39 W; Detroit 83.05 W; Cleveland 81.69 W; Miami 80.19 W; Pittsburgh 80.00 W (city coordinates).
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


ATL, DET, CLE, PIT = (-84.39, 33.75), (-83.05, 42.33), (-81.69, 41.5), (-80.0, 40.44)
S = [
 ("Atlanta is further west than Detroit.", {"flat": {"cam": (-81.5, 37, 2300)}, "dots": [(*ATL, O, 0.0), (*DET, B, 0.0)], "labels": [(-83.2, 32.4, "Atlanta", 0.1), (-81.8, 42.9, "Detroit", 0.1)], "lines": [lon(-84.39, 33.75, 45, 0.5, 1.4)]}),
 ("Atlanta feels like an East Coast city, and Detroit sounds like the Midwest.", {"flat": {"cam": (-81.5, 38, 1500)}, "dots": [(*ATL, O, 0.0), (*DET, B, 0.0)], "labels": [(-83.2, 32.2, "East Coast?", 0.6), (-81.8, 43.0, "Midwest?", 2.2)]}),
 ("But the coast leans. As you go south from New York, the shoreline swings hundreds of kilometers to the west.", {"flat": {"cam": (-78, 36, 1700)}, "lines": [([(-74.0, 40.5), (-75.5, 37.5), (-75.6, 35.3), (-78.0, 33.9), (-80.9, 32.0), (-81.4, 30.4)], Y, 12, 0.6, 2.8)], "text": [("pill", "THE COAST LEANS WEST", 2.4, Y)]}),
 ("Cleveland and Pittsburgh are further east than Atlanta too.", {"flat": {"cam": (-81.5, 37.4, 2500)}, "dots": [(*ATL, O, 0.0), (*CLE, B, 0.4), (*PIT, B, 1.0)], "labels": [(-83.0, 32.6, "Atlanta", 0.0), (-81.9, 41.7, "Cleveland", 0.5), (-79.0, 39.4, "Pittsburgh", 1.1)], "lines": [lon(-84.39, 33.75, 44, 0.0, 0.6)]}),
 ("Did you get that one right?", {"cam": [(-83, 38, 4.0), (-83, 35, 1.0)], "move": 2.2, "dots": [(*ATL, O, 0.0), (*DET, B, 0.0)], "text": [("title", "ATLANTA IS WEST", 0.1, Y)]}),
]
META = {'title': 'ATLANTA Is Further West Than Detroit', 'desc': 'Atlanta sits at 84.4 degrees west, Detroit at 83. The US East Coast leans to the west as you go south, so Atlanta is also further west than Cleveland and Pittsburgh.', 'sources': 'City coordinates.', 'tags': ['atlanta', 'detroit', 'cleveland', 'usa', 'longitude', 'map facts'], 'cover': {'line': 0, 'off': 1.5, 'text': ['ATLANTA IS WEST', 'OF DETROIT'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'ATLANTA está más al oeste que Detroit', 'desc': 'La costa este de EE. UU. se inclina hacia el oeste al bajar.', 'lines': ['Atlanta está más al oeste que Detroit.', 'Atlanta parece una ciudad de la costa este, y Detroit suena al Medio Oeste.', 'Pero la costa se inclina. Al bajar desde Nueva York, el litoral gira cientos de kilómetros hacia el oeste.', 'Cleveland y Pittsburgh también están más al este que Atlanta.', '¿Acertaste esta?']}, 'pt': {'title': 'ATLANTA fica mais a oeste que Detroit', 'desc': 'A costa leste dos EUA se inclina para oeste ao descer.', 'lines': ['Atlanta fica mais a oeste que Detroit.', 'Atlanta parece uma cidade da costa leste, e Detroit soa como Meio-Oeste.', 'Mas a costa se inclina. Descendo de Nova York, o litoral vira centenas de quilômetros para oeste.', 'Cleveland e Pittsburgh também ficam mais a leste que Atlanta.', 'Você acertou essa?']}, 'hi': {'title': 'अटलांटा डेट्रॉइट से ज़्यादा पश्चिम में है', 'desc': 'दक्षिण जाते हुए अमेरिका का पूर्वी तट पश्चिम की ओर झुकता है।', 'lines': ['अटलांटा डेट्रॉइट से ज़्यादा पश्चिम में है।', 'अटलांटा पूर्वी तट का शहर लगता है, और डेट्रॉइट मिडवेस्ट का।', 'लेकिन तट झुका हुआ है। न्यूयॉर्क से दक्षिण जाते हुए तटरेखा सैकड़ों किलोमीटर पश्चिम की ओर मुड़ती है।', 'क्लीवलैंड और पिट्सबर्ग भी अटलांटा से पूर्व में हैं।', 'क्या आपका जवाब सही था?']}, 'id': {'title': 'ATLANTA Lebih ke Barat daripada Detroit', 'desc': 'Pesisir timur AS condong ke barat makin ke selatan.', 'lines': ['Atlanta terletak lebih ke barat daripada Detroit.', 'Atlanta terasa seperti kota pesisir timur, dan Detroit terdengar seperti Midwest.', 'Tapi pesisirnya miring. Makin ke selatan dari New York, garis pantainya bergeser ratusan kilometer ke barat.', 'Cleveland dan Pittsburgh juga lebih timur daripada Atlanta.', 'Apakah tebakanmu benar?']}, 'fr': {'title': "ATLANTA est plus à l'ouest que Detroit", 'desc': "ATLANTA est plus à l'ouest que Detroit."}, 'de': {'title': 'ATLANTA liegt westlicher als Detroit', 'desc': 'ATLANTA liegt westlicher als Detroit.'}, 'ar': {'title': 'أتلانتا أبعد غربًا من ديترويت', 'desc': 'أتلانتا أبعد غربًا من ديترويت.'}, 'ja': {'title': 'アトランタはデトロイトより西にある', 'desc': 'アトランタはデトロイトより西にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-091-atlanta-detroit", title=META["title"], seed=291, music=[(0, "curious"), (2, "drive")], emphasis={"Atlanta", "west", "Detroit", "leans"})
