"""FRANCE'S LONGEST LAND BORDER IS WITH BRAZIL. Atlas of Why (Short).

Facts: French Guiana is an overseas region of France (and part of the EU) in South America; its border with Brazil
(Amapa state), largely along the Oyapock River, is longer than France's border with Spain (CIA World Factbook gives
Brazil 649 km vs Spain 646 km; Wikipedia gives ~730 km vs ~656 km), making it France's longest land border; the
Oyapock River Bridge opened in March 2017. Europe's Ariane rockets launch from Kourou in French Guiana.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
GUF = (-53.1, 3.9)
KOUROU = (-52.65, 5.16)
S = [
    ("France's longest land border isn't in Europe. It's with Brazil.",
     {"cam": [(0, 30, 1.0), (-53, 4, 5.0)], "move": 2.4, "hl": {"FRA": (B, 255), "BRA": (G, 230)}}),
    ("In South America, between Brazil and Suriname, is French Guiana. It isn't a colony. It's a full part of France.",
     {"cam": (-53, 4, 6.0), "hl": {"FRA": (B, 255), "BRA": (G, 230), "SUR": (Y, 200)}, "labels": [(-53.1, 3.6, "French Guiana", 0.8)]}),
    ("By most measures, its border with Brazil is longer than the whole border between France and Spain.",
     {"cam": (-52.5, 3.0, 8.0), "hl": {"FRA": (B, 255), "BRA": (G, 230)}, "lines": [([(-51.6, 4.4), (-52.0, 3.6), (-52.6, 2.6), (-53.6, 2.2), (-54.6, 2.3)], R, 8, 0.6, 2.4)], "text": [("pill", "LONGER THAN SPAIN'S", 2.4, R)]}),
    ("It uses the euro, it's part of the European Union, and its people vote in French elections.",
     {"cam": (-53, 4, 6.0), "hl": {"FRA": (B, 255), "BRA": (G, 200)}, "text": [("pill", "EURO", 0.6, Y), ("pill", "EU", 1.6, B), ("pill", "FRENCH VOTES", 3.0, O)]}),
    ("And Europe launches its rockets from here, near the equator, at Kourou.",
     {"cam": (-52.8, 4.8, 10.0), "hl": {"FRA": (B, 255)}, "dots": [(*KOUROU, Y, 0.4)], "labels": [(-52.65, 5.5, "Kourou", 0.8)]}),
    ("Did you know France and Brazil were neighbors?",
     {"cam": [(-53, 4, 5.0), (0, 30, 1.0)], "move": 2.0, "hl": {"FRA": (B, 255), "BRA": (G, 230)}, "text": [("title", "NEIGHBORS?", 0.2, Y)]}),
]
META = {"title": "France's Longest Border Is With Brazil",
        "desc": "French Guiana is a full part of France in South America, inside the EU and using the euro. Its border with Brazil is longer than France's border with Spain, which makes it France's longest land border. Europe launches its rockets from Kourou there.",
        "sources": "CIA World Factbook (France, Brazil); Wikipedia ('Brazil-France border', 'French Guiana', 'Guiana Space Centre').",
        "tags": ["france", "brazil", "french guiana", "borders", "european union", "geography"],
        "cover": {"line": 2, "off": 2.8, "text": ["FRANCE'S LONGEST", "BORDER: BRAZIL"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "La frontera terrestre más larga de Francia es con Brasil", "desc": "La Guayana Francesa hace que Francia y Brasil sean vecinos.",
        "lines": ["La frontera terrestre más larga de Francia no está en Europa. Es con Brasil.", "En Sudamérica, entre Brasil y Surinam, está la Guayana Francesa. No es una colonia. Es parte de Francia.", "Según la mayoría de las mediciones, su frontera con Brasil es más larga que toda la frontera entre Francia y España.", "Usa el euro, forma parte de la Unión Europea, y su gente vota en las elecciones francesas.", "Y Europa lanza sus cohetes desde aquí, cerca del ecuador, en Kourou.", "¿Sabías que Francia y Brasil eran vecinos?"]},
 "pt": {"title": "A maior fronteira terrestre da França é com o Brasil", "desc": "A Guiana Francesa faz da França vizinha do Brasil.",
        "lines": ["A maior fronteira terrestre da França não fica na Europa. É com o Brasil.", "Na América do Sul, entre o Brasil e o Suriname, fica a Guiana Francesa. Não é uma colônia. É parte da França.", "Pela maioria das medições, a fronteira dela com o Brasil é mais longa que toda a fronteira entre a França e a Espanha.", "Ela usa o euro, faz parte da União Europeia, e seus moradores votam nas eleições francesas.", "E a Europa lança seus foguetes daqui, perto da linha do Equador, em Kourou.", "Você sabia que a França e o Brasil eram vizinhos?"]},
 "hi": {"title": "फ़्रांस की सबसे लंबी ज़मीनी सीमा ब्राज़ील से लगती है", "desc": "फ़्रेंच गयाना की वजह से फ़्रांस और ब्राज़ील पड़ोसी हैं।",
        "lines": ["फ़्रांस की सबसे लंबी ज़मीनी सीमा यूरोप में नहीं है। वह ब्राज़ील के साथ है।", "दक्षिण अमेरिका में, ब्राज़ील और सूरीनाम के बीच, फ़्रेंच गयाना है। यह कोई उपनिवेश नहीं है। यह फ़्रांस का ही हिस्सा है।", "ज़्यादातर मापों के अनुसार, ब्राज़ील के साथ इसकी सीमा फ़्रांस और स्पेन की पूरी सीमा से भी लंबी है।", "यहाँ यूरो चलता है, यह यूरोपीय संघ का हिस्सा है, और यहाँ के लोग फ़्रांस के चुनावों में वोट देते हैं।", "और यूरोप अपने रॉकेट यहीं से, भूमध्य रेखा के पास कूरू से लॉन्च करता है।", "क्या आप जानते थे कि फ़्रांस और ब्राज़ील पड़ोसी हैं?"]},
 "id": {"title": "Perbatasan Darat Terpanjang Prancis Adalah dengan Brasil", "desc": "Guyana Prancis membuat Prancis bertetangga dengan Brasil.",
        "lines": ["Perbatasan darat terpanjang Prancis bukan di Eropa. Tapi dengan Brasil.", "Di Amerika Selatan, antara Brasil dan Suriname, ada Guyana Prancis. Itu bukan koloni. Itu bagian penuh dari Prancis.", "Menurut kebanyakan ukuran, perbatasannya dengan Brasil lebih panjang daripada seluruh perbatasan Prancis dan Spanyol.", "Di sana memakai euro, termasuk Uni Eropa, dan warganya ikut memilih dalam pemilu Prancis.", "Dan Eropa meluncurkan roketnya dari sini, dekat khatulistiwa, di Kourou.", "Tahukah kamu Prancis dan Brasil bertetangga?"]},
 "fr": {"title": "La plus longue frontière terrestre de la France est avec le Brésil", "desc": "Grâce à la Guyane, la France et le Brésil sont voisins."},
 "de": {"title": "Frankreichs längste Landgrenze ist die zu Brasilien", "desc": "Durch Französisch-Guayana sind Frankreich und Brasilien Nachbarn."},
 "ar": {"title": "أطول حدود برية لفرنسا هي مع البرازيل", "desc": "بفضل غويانا الفرنسية، فرنسا والبرازيل جارتان."},
 "ja": {"title": "フランス最長の陸の国境はブラジルとの国境", "desc": "仏領ギアナがあるため、フランスとブラジルは隣国同士。"}}
setup(globals(), slug="atlas-051-france-brazil", title=META["title"], seed=251, music=[(0, "curious"), (3, "drive")], emphasis={"France", "Brazil", "Guiana", "border"})
