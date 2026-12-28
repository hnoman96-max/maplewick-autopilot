"""AFRICA Is Slowly Splitting in Two. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
East African Rift: Somali and Nubian plates separate a few mm a year (4.7 mm Kenya-Ethiopia in Nature Communications via The Weather Network; 6-7 mm Wikipedia); a new ocean may take 5-10 million years (NBC News). Fingernails grow ~3.5 mm a month, ~40 mm a year (Yaemsiri 2010, PubMed 19744178). Red line is approximate.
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


RIFT = [(43.0, 11.8), (40.5, 9.6), (38.6, 7.6), (36.9, 5.0), (36.1, 2.8), (36.1, 0.0), (35.8, -3.0), (35.6, -6.0), (34.0, -9.0), (34.4, -12.0), (34.9, -15.0), (35.0, -18.5), (34.8, -20.2)]
EA = {k: (O, 235) for k in ("SOM", "SOL", "KEN", "TZA")}
S = [
 ("Africa is slowly splitting in two.", {"flat": {"cam": [(27, 0, 620), (33, -2, 1000)], "move": 2.0}, "lines": [(RIFT, R, 20, 0.0, 1.4)]}),
 ("This is the East African Rift. On one side, the land is pulling away from the rest of Africa.", {"flat": {"cam": (37, -3, 1250)}, "lines": [(RIFT, R, 22, -9, 1)], "labels": [(27.5, -1.0, "Africa", 1.0), (43.5, -7.5, "East side", 2.6)], "text": [("pill", "EAST AFRICAN RIFT", 0.2, R)]}),
 ("It only moves a few millimeters a year. That's slower than your fingernails grow.", {"flat": {"cam": [(37, 0, 1700), (39, 6, 2300)], "move": 4.0}, "lines": [(RIFT, R, 26, -9, 1)], "text": [("big", "~5 mm", 1.2, Y), ("sub", "a year", 1.4, W)]}),
 ("But in five to ten million years, scientists think a new ocean could open up here.", {"flat": {"cam": (36, -3, 1050)}, "lines": [(RIFT, B, 60, 1.8, 2.2)], "text": [("pill", "A NEW OCEAN?", 2.6, B)]}),
 ("What would you name the new continent?", {"cam": [(38, -4, 2.2), (25, 3, 1.05)], "move": 2.2, "lines": [(RIFT, B, 14, -9, 1)], "text": [("title", "NAME IT", 0.1, Y)]}),
]
META = {'title': 'AFRICA Is Slowly Splitting in Two', 'desc': 'Along the East African Rift, the eastern side of Africa is pulling away by a few millimeters a year. In roughly 5 to 10 million years, a new ocean could open there. The line on the map is approximate.', 'sources': "NBC News; The Weather Network on a Nature Communications study; Wikipedia ('East African Rift').", 'tags': ['africa', 'east african rift', 'tectonic plates', 'kenya', 'ethiopia'], 'cover': {'line': 0, 'off': 1.9, 'text': ['AFRICA IS', 'SPLITTING IN TWO'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'ÁFRICA se está partiendo en dos', 'desc': 'El este de África se separa unos milímetros al año.', 'lines': ['África se está partiendo lentamente en dos.', 'Este es el Rift de África Oriental. De un lado, la tierra se separa del resto de África.', 'Solo se mueve unos milímetros al año. Es más lento de lo que crecen tus uñas.', 'Pero en cinco a diez millones de años, los científicos creen que aquí podría abrirse un nuevo océano.', '¿Qué nombre le pondrías al nuevo continente?']}, 'pt': {'title': 'A ÁFRICA está se partindo em duas', 'desc': 'O leste da África se afasta alguns milímetros por ano.', 'lines': ['A África está lentamente se partindo em duas.', 'Este é o Rift da África Oriental. De um lado, a terra se afasta do resto da África.', 'Ela se move só alguns milímetros por ano. É mais devagar do que suas unhas crescem.', 'Mas em cinco a dez milhões de anos, os cientistas acham que um novo oceano pode se abrir aqui.', 'Que nome você daria ao novo continente?']}, 'hi': {'title': 'अफ़्रीका धीरे-धीरे दो हिस्सों में टूट रहा है', 'desc': 'पूर्वी अफ़्रीका हर साल कुछ मिलीमीटर दूर हो रहा है।', 'lines': ['अफ़्रीका धीरे-धीरे दो हिस्सों में टूट रहा है।', 'यह पूर्वी अफ़्रीकी रिफ़्ट है। एक तरफ़ की ज़मीन बाकी अफ़्रीका से दूर खिसक रही है।', 'यह साल में सिर्फ़ कुछ मिलीमीटर खिसकती है। यह आपके नाखून बढ़ने से भी धीमा है।', 'लेकिन वैज्ञानिक मानते हैं कि पचास लाख से एक करोड़ साल में यहाँ एक नया महासागर बन सकता है।', 'आप नए महाद्वीप का क्या नाम रखेंगे?']}, 'id': {'title': 'AFRIKA perlahan terbelah dua', 'desc': 'Afrika bagian timur menjauh beberapa milimeter per tahun.', 'lines': ['Afrika perlahan terbelah menjadi dua.', 'Ini Celah Afrika Timur. Di satu sisi, daratannya menjauh dari bagian Afrika lainnya.', 'Gerakannya hanya beberapa milimeter per tahun. Lebih lambat dari pertumbuhan kukumu.', 'Tapi dalam lima sampai sepuluh juta tahun, ilmuwan menduga samudra baru bisa terbuka di sini.', 'Apa nama yang akan kamu berikan untuk benua barunya?']}, 'fr': {'title': "L'AFRIQUE se coupe lentement en deux", 'desc': "L'AFRIQUE se coupe lentement en deux."}, 'de': {'title': 'AFRIKA bricht langsam in zwei Teile', 'desc': 'AFRIKA bricht langsam in zwei Teile.'}, 'ar': {'title': 'أفريقيا تنقسم ببطء إلى قسمين', 'desc': 'أفريقيا تنقسم ببطء إلى قسمين.'}, 'ja': {'title': 'アフリカはゆっくり二つに割れている', 'desc': 'アフリカはゆっくり二つに割れている.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-108-africa-splitting", title=META["title"], seed=308, music=[(0, "somber"), (3, "wonder")], emphasis={"splitting", "Rift", "millimeters", "ocean"})
