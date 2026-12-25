"""Part of AFRICA Is Further North Than Part of Europe. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-25; sources looked up the same day):
Africa's northernmost mainland point, Ras Angela / Cape Angela, Tunisia, 37.35 N. Tunis 36.8 N. Malta 35.9 N, Crete ~35.2 N, southern tip of Spain (Tarifa) 36.0 N, Gavdos (Greece) 34.8 N.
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


TUN, MAL, CRE, TAR = (10.18, 36.8), (14.51, 35.9), (24.8, 35.2), (-5.6, 36.0)
S = [
 ("Part of Africa is further north than part of Europe.", {"flat": {"cam": (11, 37, 1500)}, "hl": {"TUN": (O, 240), "GRC": (B, 230), "MLT": (B, 255), "ESP": (B, 230), "ITA": (B, 150)}, "lines": [lat(37.35, -9, 30, 0.6, 1.6)]}),
 ("This is Tunis, in North Africa. It's further north than the whole country of Malta.", {"flat": {"cam": (12.4, 36.3, 6000)}, "hl": {"TUN": (O, 240), "MLT": (B, 255), "ITA": (B, 150)}, "dots": [(*TUN, Y, 0.0), (*MAL, B, 1.6)], "labels": [(*TUN, "Tunis", 0.1), (*MAL, "Malta", 1.7)], "lines": [lat(36.8, 9, 17, 0.8, 1.4)]}),
 ("It's also north of the Greek island of Crete, and of the southern tip of Spain.", {"flat": {"cam": (10, 37, 1500)}, "hl": {"TUN": (O, 240), "GRC": (B, 230), "ESP": (B, 230)}, "dots": [(*TUN, Y, 0.0), (*CRE, B, 0.8), (*TAR, B, 2.4)], "labels": [(*TUN, "Tunis", 0.0), (*CRE, "Crete", 0.9), (-3.8, 33.9, "Tarifa", 2.5)], "lines": [lat(36.8, -9, 30, 0.0, 0.6)]}),
 ("And from Tunisia's coast to Sicily is only about a hundred and fifty kilometers.", {"flat": {"cam": (11.6, 37.3, 7000)}, "hl": {"TUN": (O, 240), "ITA": (B, 230)}, "lines": [([(11.05, 37.05), (12.45, 37.6)], Y, 9, 0.6, 1.4)], "text": [("big", "~150 km", 1.6, Y)]}),
 ("Where did you think Africa began?", {"cam": [(12, 37, 3.0), (15, 25, 1.0)], "move": 2.2, "hl": {"TUN": (O, 240)}, "text": [("title", "AFRICA GOES NORTH", 0.1, Y)]}),
]
META = {'title': 'Part of AFRICA Is Further North Than Part of Europe', 'desc': "Tunis, in North Africa, is further north than Malta, the Greek island of Crete and the southern tip of Spain. Africa's northernmost point is in Tunisia, at about 37.3 degrees north.", 'sources': "City and coastline coordinates (Natural Earth); Britannica ('Tunisia').", 'tags': ['africa', 'europe', 'tunisia', 'malta', 'crete', 'map facts'], 'cover': {'line': 2, 'off': 3.0, 'text': ['AFRICA IS NORTH', 'OF EUROPE?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Parte de ÁFRICA está más al norte que parte de Europa', 'desc': 'Túnez está más al norte que Malta, Creta y el extremo sur de España.', 'lines': ['Parte de África está más al norte que parte de Europa.', 'Esta es la ciudad de Túnez, en el norte de África. Está más al norte que todo Malta.', 'También está al norte de la isla griega de Creta, y del extremo sur de España.', 'Y desde la costa de Túnez hasta Sicilia hay solo unos ciento cincuenta kilómetros.', '¿Dónde creías que empezaba África?']}, 'pt': {'title': 'Parte da ÁFRICA fica mais ao norte que parte da Europa', 'desc': 'Túnis fica mais ao norte que Malta, Creta e a ponta sul da Espanha.', 'lines': ['Parte da África fica mais ao norte que parte da Europa.', 'Esta é Túnis, no norte da África. Ela fica mais ao norte que Malta inteira.', 'Ela também fica ao norte da ilha grega de Creta, e da ponta sul da Espanha.', 'E do litoral da Tunísia até a Sicília são só uns cento e cinquenta quilômetros.', 'Onde você achava que a África começava?']}, 'hi': {'title': 'अफ़्रीका का एक हिस्सा यूरोप के एक हिस्से से ज़्यादा उत्तर में है', 'desc': 'ट्यूनिस माल्टा, क्रीट और स्पेन के दक्षिणी सिरे से ज़्यादा उत्तर में है।', 'lines': ['अफ़्रीका का एक हिस्सा यूरोप के एक हिस्से से ज़्यादा उत्तर में है।', 'यह है उत्तरी अफ़्रीका का ट्यूनिस। यह पूरे माल्टा देश से ज़्यादा उत्तर में है।', 'यह यूनान के क्रीट द्वीप और स्पेन के दक्षिणी सिरे से भी उत्तर में है।', 'और ट्यूनीशिया के तट से सिसिली सिर्फ़ लगभग डेढ़ सौ किलोमीटर दूर है।', 'आपके हिसाब से अफ़्रीका कहाँ से शुरू होता था?']}, 'id': {'title': 'Sebagian AFRIKA Lebih ke Utara daripada Sebagian Eropa', 'desc': 'Tunis lebih utara daripada Malta, Kreta, dan ujung selatan Spanyol.', 'lines': ['Sebagian Afrika terletak lebih ke utara daripada sebagian Eropa.', 'Ini Tunis, di Afrika Utara. Letaknya lebih utara daripada seluruh negara Malta.', 'Tunis juga lebih utara daripada Pulau Kreta di Yunani, dan ujung selatan Spanyol.', 'Dan dari pesisir Tunisia ke Sisilia hanya sekitar seratus lima puluh kilometer.', 'Menurutmu, di mana Afrika dimulai?']}, 'fr': {'title': "Une partie de l'AFRIQUE est plus au nord qu'une partie de l'Europe", 'desc': "Une partie de l'AFRIQUE est plus au nord qu'une partie de l'Europe."}, 'de': {'title': 'Ein Teil AFRIKAS liegt nördlicher als ein Teil Europas', 'desc': 'Ein Teil AFRIKAS liegt nördlicher als ein Teil Europas.'}, 'ar': {'title': 'جزء من أفريقيا أبعد شمالًا من جزء من أوروبا', 'desc': 'جزء من أفريقيا أبعد شمالًا من جزء من أوروبا.'}, 'ja': {'title': 'アフリカの一部はヨーロッパの一部より北にある', 'desc': 'アフリカの一部はヨーロッパの一部より北にある.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-073-africa-north-europe", title=META["title"], seed=273, music=[(0, "curious"), (3, "wonder")], emphasis={"Africa", "Tunis", "Malta", "north"})
