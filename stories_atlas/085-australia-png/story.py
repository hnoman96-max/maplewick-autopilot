"""Australia Is Only a Few Kilometers From ANOTHER Country. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Saibai Island (Australia) ~4-5 km from Papua New Guinea; mainland Australia (Cape York) ~150 km (Queensland Government community histories; Wikipedia 'Saibai Island'; own check 148 km). The Torres Strait Treaty lets traditional inhabitants cross without passports or visas for traditional activities.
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


SAI, CY, PN = (142.69, -9.40), (142.53, -10.69), (142.69, -9.33)
S = [
 ("Australia is only a few kilometers from another country.", {"flat": {"cam": (140, -18, 900)}, "hl": {"AUS": (O, 240), "PNG": (G, 235)}, "dots": [(*SAI, Y, 0.3)], "labels": [(134, -26, "Australia", 0.1)]}),
 ("This is Saibai, an Australian island, and just across the water is Papua New Guinea.", {"flat": {"cam": [(142, -11, 2600), (142.69, -9.35, 90000)], "move": 3.6}, "hl": {"AUS": (O, 240), "PNG": (G, 235)}, "labels": [(142.69, -9.41, "Saibai", 2.6)]}),
 ("The gap is about four to five kilometers.", {"flat": {"cam": (142.69, -9.36, 120000)}, "hl": {"AUS": (O, 240), "PNG": (G, 235)}, "labels": [(142.69, -9.41, "Saibai", 0.0)], "text": [("big", "4–5 km", 0.6, Y)]}),
 ("Mainland Australia is about a hundred and fifty kilometers away. And under a treaty, local islanders can cross for traditional visits without a passport.", {"flat": {"cam": (142.6, -10.0, 11000)}, "hl": {"AUS": (O, 240), "PNG": (G, 235)}, "dots": [(*SAI, Y, 0.0), (*CY, W, 1.2)], "lines": [([SAI, CY], W, 9, 0.2, 1.4)], "labels": [(142.69, -9.36, "Saibai", 0.0)], "text": [("big", "~150 km", 1.2, W)]}),
 ("Did you think Australia had neighbors this close?", {"cam": [(142, -10, 6.0), (138, -18, 1.0)], "move": 2.4, "hl": {"AUS": (O, 240), "PNG": (G, 235)}, "text": [("title", "CLOSER THAN IT LOOKS", 0.1, Y)]}),
]
META = {'title': 'Australia Is Only a Few Kilometers From ANOTHER Country', 'desc': 'Saibai, an Australian island in the Torres Strait, is about 4 to 5 km from Papua New Guinea, while mainland Australia is about 150 km away.', 'sources': "Queensland Government (community histories, Saibai); Wikipedia ('Saibai Island'); Torres Strait Treaty.", 'tags': ['australia', 'papua new guinea', 'torres strait', 'saibai', 'borders', 'map facts'], 'cover': {'line': 1, 'off': 4.0, 'text': ["AUSTRALIA'S", '5 KM NEIGHBOR'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Australia está a solo unos KILÓMETROS de otro país', 'desc': 'La isla Saibai está a 4 o 5 km de Papúa Nueva Guinea.', 'lines': ['Australia está a solo unos kilómetros de otro país.', 'Esta es Saibai, una isla australiana, y al otro lado del agua está Papúa Nueva Guinea.', 'La distancia es de unos cuatro a cinco kilómetros.', 'La Australia continental está a unos ciento cincuenta kilómetros. Y, según un tratado, los isleños locales pueden cruzar para visitas tradicionales sin pasaporte.', '¿Pensabas que Australia tenía vecinos tan cercanos?']}, 'pt': {'title': 'A Austrália fica a poucos QUILÔMETROS de outro país', 'desc': 'A ilha Saibai fica a 4 ou 5 km da Papua-Nova Guiné.', 'lines': ['A Austrália fica a apenas alguns quilômetros de outro país.', 'Esta é Saibai, uma ilha australiana, e do outro lado da água está a Papua-Nova Guiné.', 'A distância é de cerca de quatro a cinco quilômetros.', 'A Austrália continental fica a uns cento e cinquenta quilômetros. E, por um tratado, os ilhéus locais podem cruzar para visitas tradicionais sem passaporte.', 'Você achava que a Austrália tinha vizinhos tão próximos?']}, 'hi': {'title': 'ऑस्ट्रेलिया दूसरे देश से बस कुछ किलोमीटर दूर है', 'desc': 'साइबाई द्वीप पापुआ न्यू गिनी से 4–5 किमी दूर है।', 'lines': ['ऑस्ट्रेलिया दूसरे देश से सिर्फ़ कुछ किलोमीटर दूर है।', 'यह साइबाई है, एक ऑस्ट्रेलियाई द्वीप, और पानी के ठीक उस पार पापुआ न्यू गिनी है।', 'बीच की दूरी लगभग चार से पाँच किलोमीटर है।', 'ऑस्ट्रेलिया की मुख्य भूमि लगभग डेढ़ सौ किलोमीटर दूर है। और एक संधि के तहत स्थानीय द्वीपवासी पारंपरिक यात्राओं के लिए बिना पासपोर्ट पार जा सकते हैं।', 'क्या आपने सोचा था कि ऑस्ट्रेलिया के पड़ोसी इतने पास हैं?']}, 'id': {'title': 'Australia Hanya Beberapa KILOMETER dari Negara Lain', 'desc': 'Pulau Saibai berjarak 4–5 km dari Papua Nugini.', 'lines': ['Australia hanya beberapa kilometer dari negara lain.', 'Ini Saibai, pulau milik Australia, dan tepat di seberang airnya adalah Papua Nugini.', 'Jaraknya sekitar empat sampai lima kilometer.', 'Daratan utama Australia berjarak sekitar seratus lima puluh kilometer. Dan menurut sebuah perjanjian, penduduk pulau setempat boleh menyeberang untuk kunjungan tradisional tanpa paspor.', 'Pernahkah kamu mengira Australia punya tetangga sedekat ini?']}, 'fr': {'title': "L'Australie n'est qu'à quelques KILOMÈTRES d'un autre pays", 'desc': "L'Australie n'est qu'à quelques KILOMÈTRES d'un autre pays."}, 'de': {'title': 'Australien ist nur wenige KILOMETER von einem anderen Land entfernt', 'desc': 'Australien ist nur wenige KILOMETER von einem anderen Land entfernt.'}, 'ar': {'title': 'أستراليا على بعد بضعة كيلومترات فقط من دولة أخرى', 'desc': 'أستراليا على بعد بضعة كيلومترات فقط من دولة أخرى.'}, 'ja': {'title': 'オーストラリアは隣の国からわずか数キロ', 'desc': 'オーストラリアは隣の国からわずか数キロ.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-085-australia-png", title=META["title"], seed=285, music=[(0, "curious"), (3, "wonder")], emphasis={"Australia", "Saibai", "Papua", "passport"})
