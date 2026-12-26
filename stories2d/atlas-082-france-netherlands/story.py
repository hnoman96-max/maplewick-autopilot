"""France and the Netherlands Share a Border, But NOT in Europe. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-26; sources looked up the same day):
Saint Martin island: French north (Saint-Martin), Dutch south (Sint Maarten); divided by the Treaty of Concordia, 23 March 1648; open border; the only land border between France and the Kingdom of the Netherlands (Wikipedia 'Saint Martin-Sint Maarten border', 'Treaty of Concordia').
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


SM = (-63.06, 18.07)
S = [
 ("France shares a land border with the Netherlands, but not in Europe.", {"flat": {"cam": (4, 49.3, 2300)}, "hl": {"FRA": (B, 235), "NLD": (O, 240)}, "labels": [(2.4, 46.8, "France", 0.1), (5.4, 52.6, "Netherlands", 0.1), (4.6, 50.2, "Belgium", 0.6)]}),
 ("You'll find it in the Caribbean, on a small island called Saint Martin.", {"cam": [(-30, 30, 1.2), (-63.06, 18.07, 14.0)], "move": 3.2, "dots": [(*SM, Y, 0.6)], "labels": [(*SM, "Saint Martin", 2.4)]}),
 ("The north is French. The south belongs to the Kingdom of the Netherlands.", {"flat": {"cam": (-63.06, 18.065, 200000)}, "hl": {"MAF": (B, 240), "SXM": (O, 240)}, "labels": [(-63.05, 18.075, "French", 0.2), (-63.07, 17.965, "Dutch", 1.6)]}),
 ("They agreed to split it in sixteen forty-eight. Today the border is open, and you can simply walk across.", {"flat": {"cam": (-63.06, 18.065, 230000)}, "hl": {"MAF": (B, 240), "SXM": (O, 240)}, "text": [("big", "1648", 0.8, Y), ("sub", "one island, two countries", 1.3, None)]}),
 ("Which side would you stay on?", {"cam": [(-63, 18, 14.0), (-50, 20, 1.0)], "move": 2.2, "dots": [(*SM, Y, 0.0)], "text": [("title", "FRENCH OR DUTCH?", 0.1, Y)]}),
]
META = {'title': 'France and the Netherlands Share a Border, But NOT in Europe', 'desc': 'On the Caribbean island of Saint Martin, the north is French and the south belongs to the Kingdom of the Netherlands. They agreed to divide it in 1648, and the border is open.', 'sources': "Wikipedia ('Saint Martin-Sint Maarten border', 'Treaty of Concordia').", 'tags': ['france', 'netherlands', 'saint martin', 'caribbean', 'borders', 'map facts'], 'cover': {'line': 0, 'off': 2.4, 'text': ['FRANCE BORDERS', 'THE NETHERLANDS?'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Francia y Países Bajos comparten frontera, pero NO en Europa', 'desc': 'Está en la isla caribeña de San Martín.', 'lines': ['Francia comparte una frontera terrestre con los Países Bajos, pero no en Europa.', 'Está en el Caribe, en una pequeña isla llamada San Martín.', 'El norte es francés. El sur pertenece al Reino de los Países Bajos.', 'Acordaron dividirla en mil seiscientos cuarenta y ocho. Hoy la frontera está abierta y puedes cruzarla caminando.', '¿En qué lado te quedarías?']}, 'pt': {'title': 'França e Holanda têm uma fronteira, mas NÃO na Europa', 'desc': 'Ela fica na ilha caribenha de São Martinho.', 'lines': ['A França tem uma fronteira terrestre com os Países Baixos, mas não na Europa.', 'Ela fica no Caribe, numa pequena ilha chamada São Martinho.', 'O norte é francês. O sul pertence ao Reino dos Países Baixos.', 'Eles concordaram em dividi-la em mil seiscentos e quarenta e oito. Hoje a fronteira é aberta, e dá para atravessar a pé.', 'De que lado você ficaria?']}, 'hi': {'title': 'फ़्रांस और नीदरलैंड की सीमा मिलती है, पर यूरोप में नहीं', 'desc': 'यह कैरिबियाई द्वीप सेंट मार्टिन पर है।', 'lines': ['फ़्रांस की नीदरलैंड के साथ ज़मीनी सीमा है, लेकिन यूरोप में नहीं।', 'यह कैरिबियन में है, सेंट मार्टिन नाम के एक छोटे द्वीप पर।', 'उत्तर फ़्रांसीसी है। दक्षिण नीदरलैंड के राजशाही का हिस्सा है।', 'सन सोलह सौ अड़तालीस में वे इसे बाँटने पर सहमत हुए। आज सीमा खुली है, और आप पैदल पार कर सकते हैं।', 'आप किस तरफ़ रुकना चाहेंगे?']}, 'id': {'title': 'Prancis dan Belanda Berbatasan Darat, tapi BUKAN di Eropa', 'desc': 'Letaknya di pulau Saint Martin, Karibia.', 'lines': ['Prancis punya perbatasan darat dengan Belanda, tapi bukan di Eropa.', 'Letaknya di Karibia, di pulau kecil bernama Saint Martin.', 'Bagian utara milik Prancis. Bagian selatan milik Kerajaan Belanda.', 'Mereka sepakat membaginya pada tahun seribu enam ratus empat puluh delapan. Kini perbatasannya terbuka, dan kamu bisa menyeberang dengan berjalan kaki.', 'Kamu mau tinggal di sisi mana?']}, 'fr': {'title': 'La France et les Pays-Bas ont une frontière, mais PAS en Europe', 'desc': 'La France et les Pays-Bas ont une frontière, mais PAS en Europe.'}, 'de': {'title': 'Frankreich grenzt an die Niederlande, aber NICHT in Europa', 'desc': 'Frankreich grenzt an die Niederlande, aber NICHT in Europa.'}, 'ar': {'title': 'لفرنسا حدود برية مع هولندا لكن ليس في أوروبا', 'desc': 'لفرنسا حدود برية مع هولندا لكن ليس في أوروبا.'}, 'ja': {'title': 'フランスとオランダの国境はヨーロッパにはない', 'desc': 'フランスとオランダの国境はヨーロッパにはない.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-082-france-netherlands", title=META["title"], seed=282, music=[(0, "curious"), (3, "drive")], emphasis={"France", "Netherlands", "Caribbean", "French", "Dutch"})
