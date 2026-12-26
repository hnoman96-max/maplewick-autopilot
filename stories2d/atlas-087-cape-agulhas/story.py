"""The Cape of Good Hope is NOT Africa's Southern Tip. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Cape Agulhas (34.83 S) is Africa's southernmost point; the Cape of Good Hope (34.36 S) is ~150 km to the west-northwest; Agulhas is the traditional dividing line between the Atlantic and Indian Oceans (Wikipedia; SANParks; own check 149 km).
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


AGU, GH = (20.0, -34.83), (18.47, -34.36)
S = [
 ("The Cape of Good Hope is not the southern tip of Africa.", {"cam": [(20, -10, 1.3), (19.2, -33.5, 7.0)], "move": 2.6, "hl": {"ZAF": (G, 235)}, "dots": [(*GH, R, 0.6)]}),
 ("The real one is here, at Cape Agulhas.", {"flat": {"cam": (19.6, -34.4, 13000)}, "hl": {"ZAF": (G, 235)}, "dots": [(*GH, R, 0.0), (*AGU, Y, 0.5)], "labels": [(18.6, -33.5, "Good Hope", 0.0), (20.2, -34.3, "Cape Agulhas", 0.6)], "lines": [lat(-34.83, 17.5, 21.8, 0.6, 0.8)]}),
 ("It's about a hundred and fifty kilometers away, and further south.", {"flat": {"cam": (19.3, -34.5, 16000)}, "hl": {"ZAF": (G, 235)}, "dots": [(*GH, R, 0.0), (*AGU, Y, 0.0)], "lines": [([GH, AGU], W, 9, 0.2, 1.4)], "text": [("big", "~150 km", 1.0, Y)]}),
 ("It's also the traditional line where the Atlantic Ocean meets the Indian Ocean.", {"flat": {"cam": (20, -35.2, 5200)}, "hl": {"ZAF": (G, 235)}, "dots": [(*AGU, Y, 0.0)], "lines": [lon(20, -34.83, -39.5, 0.4, 1.4)], "labels": [(17.2, -36.6, "Atlantic", 1.4), (23.0, -36.6, "Indian", 2.4)]}),
 ("Which one did you learn in school?", {"cam": [(20, -33, 5.0), (20, -15, 1.0)], "move": 2.2, "hl": {"ZAF": (G, 235)}, "dots": [(*AGU, Y, 0.0)], "text": [("title", "THE REAL TIP", 0.1, Y)]}),
]
META = {'title': "The Cape of Good Hope is NOT Africa's Southern Tip", 'desc': "Africa's southernmost point is Cape Agulhas, about 150 km from the Cape of Good Hope. It is also the traditional dividing line between the Atlantic and Indian Oceans.", 'sources': "SANParks (Agulhas National Park); Wikipedia ('Cape Agulhas', 'Cape of Good Hope').", 'tags': ['africa', 'cape of good hope', 'cape agulhas', 'south africa', 'ocean', 'map facts'], 'cover': {'line': 1, 'off': 1.5, 'text': ['NOT THE TIP', 'OF AFRICA'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'El Cabo de Buena Esperanza NO es la punta sur de África', 'desc': 'La verdadera es el cabo Agulhas.', 'lines': ['El Cabo de Buena Esperanza no es la punta sur de África.', 'La verdadera está aquí, en el cabo Agulhas.', 'Está a unos ciento cincuenta kilómetros, y más al sur.', 'También es la línea tradicional donde el océano Atlántico se encuentra con el Índico.', '¿Cuál aprendiste en la escuela?']}, 'pt': {'title': 'O Cabo da Boa Esperança NÃO é a ponta sul da África', 'desc': 'A verdadeira é o cabo das Agulhas.', 'lines': ['O Cabo da Boa Esperança não é a ponta sul da África.', 'A verdadeira fica aqui, no cabo das Agulhas.', 'Fica a uns cento e cinquenta quilômetros, e mais ao sul.', 'Também é a linha tradicional onde o oceano Atlântico encontra o Índico.', 'Qual deles você aprendeu na escola?']}, 'hi': {'title': 'केप ऑफ़ गुड होप अफ़्रीका का दक्षिणी सिरा नहीं है', 'desc': 'असली सिरा केप अगुलहास है।', 'lines': ['केप ऑफ़ गुड होप अफ़्रीका का दक्षिणी सिरा नहीं है।', 'असली सिरा यहाँ है, केप अगुलहास पर।', 'यह लगभग डेढ़ सौ किलोमीटर दूर है, और ज़्यादा दक्षिण में।', 'यही वह पारंपरिक रेखा भी है जहाँ अटलांटिक महासागर हिंद महासागर से मिलता है।', 'आपने स्कूल में कौन-सा पढ़ा था?']}, 'id': {'title': 'Tanjung Harapan BUKAN Ujung Selatan Afrika', 'desc': 'Yang sebenarnya adalah Tanjung Agulhas.', 'lines': ['Tanjung Harapan bukan ujung selatan Afrika.', 'Yang sebenarnya ada di sini, di Tanjung Agulhas.', 'Jaraknya sekitar seratus lima puluh kilometer, dan lebih ke selatan.', 'Di sinilah juga garis tradisional tempat Samudra Atlantik bertemu Samudra Hindia.', 'Mana yang kamu pelajari di sekolah?']}, 'fr': {'title': "Le cap de Bonne-Espérance n'est PAS la pointe sud de l'Afrique", 'desc': "Le cap de Bonne-Espérance n'est PAS la pointe sud de l'Afrique."}, 'de': {'title': 'Das Kap der Guten Hoffnung ist NICHT Afrikas Südspitze', 'desc': 'Das Kap der Guten Hoffnung ist NICHT Afrikas Südspitze.'}, 'ar': {'title': 'رأس الرجاء الصالح ليس أقصى جنوب أفريقيا', 'desc': 'رأس الرجاء الصالح ليس أقصى جنوب أفريقيا.'}, 'ja': {'title': '喜望峰はアフリカ最南端ではない', 'desc': '喜望峰はアフリカ最南端ではない.'}}
NARRATOR = "eric"
PAUSE = 0.5
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-087-cape-agulhas", title=META["title"], seed=287, music=[(0, "wonder"), (3, "curious")], emphasis={"Africa", "Agulhas", "Atlantic", "Indian"})
