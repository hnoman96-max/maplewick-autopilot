"""No Country Claims This Huge LAND. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
Marie Byrd Land, ~1.61 million km2, largest unclaimed land on Earth (Wikipedia; Atlas Obscura); Iran ~1.65 million km2; seven claimants; Antarctic Treaty of 1959 bars new claims (Wikipedia; Secretariat). Shape on the map approximate (90-150 W, unclaimed sector).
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


SEC = [(-150 + 60 * i / 40, -71.5) for i in range(41)] + [(-90 - 60 * i / 40, -89.0) for i in range(41)]
S = [
 ("No country on Earth claims this land.", {"cam": [(-120, -58, 1.3), (-120, -76, 1.7)], "move": 1.8, "hl": {"ATA": (W, 70)}, "poly": (SEC, O, "ATA", None)}),
 ("It's Marie Byrd Land, in Antarctica. It covers about one point six million square kilometers, almost as big as Iran.", {"cam": (-120, -77, 2.0), "hl": {"ATA": (W, 70)}, "poly": (SEC, O, "ATA", None), "labels": [(-120, -68, "Marie Byrd Land", 0.4)], "text": [("big", "1.6 million", 3.0, Y), ("sub", "square kilometers", 3.2, W)]}),
 ("Seven countries claim other parts of Antarctica. But nobody ever took this one.", {"cam": [(-60, -80, 1.6), (-120, -82, 1.6)], "move": 4.0, "hl": {"ATA": (B, 170)}, "poly": (SEC, O, "ATA", None), "text": [("pill", "7 COUNTRIES", 0.4, B), ("pill", "NOBODY", 3.2, O)]}),
 ("And you can't just plant a flag. A treaty from 1959 bans any new claims.", {"cam": (-115, -78, 2.2), "hl": {"ATA": (W, 70)}, "poly": (SEC, O, "ATA", None), "text": [("big", "1959", 2.0, Y), ("sub", "no new claims", 2.8, W)]}),
 ("If you could, what would you call your country?", {"cam": [(-120, -76, 1.9), (-110, -50, 1.05)], "move": 2.4, "hl": {"ATA": (W, 70)}, "poly": (SEC, O, "ATA", None), "text": [("title", "NAME YOUR COUNTRY", 0.1, Y)]}),
]
META = {'title': 'No Country Claims This Huge LAND', 'desc': 'Marie Byrd Land in Antarctica covers about 1.6 million square kilometers, and it is the largest piece of land on Earth that no country claims. A treaty from 1959 bans new claims. The area on the map is approximate.', 'sources': "Wikipedia ('Marie Byrd Land', 'Territorial claims in Antarctica'); Atlas Obscura.", 'tags': ['antarctica', 'marie byrd land', 'unclaimed land', 'terra nullius', 'borders'], 'cover': {'line': 1, 'off': 2.4, 'text': ['NOBODY', 'OWNS THIS'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Ningún país reclama esta TIERRA enorme', 'desc': 'La Tierra de Marie Byrd, en la Antártida, no es de nadie.', 'lines': ['Ningún país de la Tierra reclama este territorio.', 'Es la Tierra de Marie Byrd, en la Antártida. Mide un millón seiscientos mil kilómetros cuadrados, casi como Irán.', 'Siete países reclaman otras partes de la Antártida. Pero nadie tomó nunca esta.', 'Y no puedes simplemente plantar una bandera. Un tratado de 1959 prohíbe nuevos reclamos.', 'Si pudieras, ¿cómo llamarías a tu país?']}, 'pt': {'title': 'Nenhum país reivindica esta TERRA enorme', 'desc': 'A Terra de Marie Byrd, na Antártida, não é de ninguém.', 'lines': ['Nenhum país do mundo reivindica esta terra.', 'É a Terra de Marie Byrd, na Antártida. Tem cerca de um milhão e seiscentos mil quilômetros quadrados, quase como o Irã.', 'Sete países reivindicam outras partes da Antártida. Mas ninguém nunca pegou esta.', 'E não dá para simplesmente fincar uma bandeira. Um tratado de 1959 proíbe novas reivindicações.', 'Se você pudesse, como chamaria o seu país?']}, 'hi': {'title': 'इस विशाल ज़मीन पर किसी देश का दावा नहीं', 'desc': 'अंटार्कटिका की मैरी बर्ड लैंड किसी की नहीं है।', 'lines': ['पृथ्वी का कोई देश इस ज़मीन पर दावा नहीं करता।', 'यह अंटार्कटिका की मैरी बर्ड लैंड है। यह लगभग सोलह लाख वर्ग किलोमीटर है, करीब ईरान जितनी बड़ी।', 'सात देश अंटार्कटिका के दूसरे हिस्सों पर दावा करते हैं। लेकिन इसे कभी किसी ने नहीं लिया।', 'और आप बस झंडा नहीं गाड़ सकते। 1959 की एक संधि नए दावों पर रोक लगाती है।', 'अगर आप कर सकते, तो अपने देश का क्या नाम रखते?']}, 'id': {'title': 'Tidak ada negara yang mengklaim DARATAN ini', 'desc': 'Marie Byrd Land di Antarktika tidak dimiliki siapa pun.', 'lines': ['Tidak ada negara di Bumi yang mengklaim daratan ini.', 'Ini Marie Byrd Land, di Antarktika. Luasnya sekitar satu koma enam juta kilometer persegi, hampir sebesar Iran.', 'Tujuh negara mengklaim bagian lain Antarktika. Tapi tidak ada yang pernah mengambil yang ini.', 'Dan kamu tidak bisa asal menancapkan bendera. Perjanjian tahun 1959 melarang klaim baru.', 'Kalau bisa, apa nama negaramu?']}, 'fr': {'title': 'Aucun pays ne revendique cette TERRE immense', 'desc': 'Aucun pays ne revendique cette TERRE immense.'}, 'de': {'title': 'Kein Land beansprucht dieses riesige GEBIET', 'desc': 'Kein Land beansprucht dieses riesige GEBIET.'}, 'ar': {'title': 'لا تطالب أي دولة بهذه الأرض الشاسعة', 'desc': 'لا تطالب أي دولة بهذه الأرض الشاسعة.'}, 'ja': {'title': 'どの国も領有を主張しない広大な土地', 'desc': 'どの国も領有を主張しない広大な土地.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-115-unclaimed-land", title=META["title"], seed=315, music=[(0, "mystery"), (3, "curious")], emphasis={"No", "Antarctica", "Seven", "nobody"})
