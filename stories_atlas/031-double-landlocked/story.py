"""ONLY TWO COUNTRIES ARE DOUBLE-LANDLOCKED. Atlas of Why (Short).

Facts: a doubly landlocked country is landlocked and surrounded only by landlocked countries. There are two:
Liechtenstein (between Switzerland and Austria) and Uzbekistan (bordered by Kazakhstan, Kyrgyzstan, Tajikistan,
Afghanistan, Turkmenistan; the Caspian/Aral are inland). From either, you must cross at least two borders to reach
the ocean (Wikipedia 'Landlocked country'; WorldAtlas).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
UZ_N = {k: (B, 220) for k in ["KAZ", "KGZ", "TJK", "AFG", "TKM"]}
LI_N = {k: (B, 220) for k in ["CHE", "AUT"]}
S = [
    ("Only two countries in the world are double-landlocked.",
     {"cam": [(40, 40, 1.0), (40, 43, 1.4)], "move": 2.0, "hl": {"LIE": (O, 255), "UZB": (O, 255)}, "text": [("big", "2", 1.6, Y), ("sub", "double-landlocked countries", 1.9, None)]}),
    ("That means they have no coastline, and neither does any country around them.",
     {"cam": (64, 41, 3.0), "hl": dict(UZ_N, UZB=(O, 255)), "text": [("pill", "NO SEA. NEIGHBORS: NO SEA.", 0.8, B)]}),
    ("The first is Uzbekistan, in Central Asia. Every one of its five neighbors is landlocked too.",
     {"cam": (64, 41, 3.0), "hl": dict(UZ_N, UZB=(O, 255)), "labels": [(64.0, 41.5, "Uzbekistan", 0.4)]}),
    ("The second is tiny Liechtenstein, tucked between Switzerland and Austria in the Alps.",
     {"cam": [(64, 41, 2.0), (9.55, 47.15, 40.0)], "move": 2.4, "hl": dict(LI_N, LIE=(O, 255)), "dots": [(9.55, 47.15, O, 2.4)], "labels": [(9.55, 47.4, "Liechtenstein", 2.6)]}),
    ("From either one, you have to cross at least two borders just to reach the sea.",
     {"cam": (9.55, 47.15, 12.0), "hl": dict(LI_N, LIE=(O, 255)), "lines": [([(9.55, 47.15), (8.9, 46.0), (8.9, 44.4)], Y, 6, 0.4, 2.0)], "text": [("big", "2+", 1.6, Y), ("sub", "borders to the sea", 1.9, None)]}),
    ("Did you know there were only two?",
     {"cam": [(9.55, 47.15, 4.0), (40, 40, 1.0)], "move": 2.0, "hl": {"LIE": (O, 255), "UZB": (O, 255)}, "text": [("title", "ONLY TWO", 0.2, Y)]}),
]
META = {"title": "Only 2 Countries Are Double-Landlocked",
        "desc": "A double-landlocked country has no coastline and is surrounded only by countries with no coastline. There are just two: Uzbekistan in Central Asia and Liechtenstein in the Alps. From either, you cross at least two borders to reach the sea.",
        "sources": "Wikipedia ('Landlocked country'); WorldAtlas ('Doubly landlocked countries').",
        "tags": ["double landlocked", "uzbekistan", "liechtenstein", "landlocked countries", "central asia", "alps"],
        "cover": {"line": 0, "off": 2.4, "text": ["ONLY 2 COUNTRIES", "ARE LIKE THIS"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Solo 2 países tienen doble enclaustramiento", "desc": "Uzbekistán y Liechtenstein no tienen costa y todos sus vecinos tampoco.",
        "lines": ["Solo dos países del mundo tienen doble enclaustramiento.", "Es decir, no tienen costa, y ningún país a su alrededor la tiene tampoco.", "El primero es Uzbekistán, en Asia Central. Sus cinco vecinos tampoco tienen salida al mar.", "El segundo es el diminuto Liechtenstein, encajado entre Suiza y Austria, en los Alpes.", "Desde cualquiera de los dos, hay que cruzar al menos dos fronteras solo para llegar al mar.", "¿Sabías que solo había dos?"]},
 "pt": {"title": "Só 2 países são duplamente sem litoral", "desc": "O Uzbequistão e o Liechtenstein não têm litoral, e nenhum dos seus vizinhos tem.",
        "lines": ["Só dois países no mundo são duplamente sem litoral.", "Ou seja, eles não têm costa, e nenhum país em volta deles tem.", "O primeiro é o Uzbequistão, na Ásia Central. Todos os seus cinco vizinhos também não têm saída para o mar.", "O segundo é o minúsculo Liechtenstein, encaixado entre a Suíça e a Áustria, nos Alpes.", "De qualquer um dos dois, é preciso cruzar pelo menos duas fronteiras só para chegar ao mar.", "Você sabia que eram só dois?"]},
 "hi": {"title": "सिर्फ़ 2 देश दोहरे भू-आबद्ध हैं", "desc": "उज़्बेकिस्तान और लिकटेंस्टाइन का कोई समुद्र तट नहीं है, और उनके किसी पड़ोसी का भी नहीं।",
        "lines": ["दुनिया में सिर्फ़ दो देश दोहरे भू-आबद्ध हैं।", "यानी उनका कोई समुद्र तट नहीं है, और उनके आसपास के किसी देश का भी नहीं।", "पहला है मध्य एशिया का उज़्बेकिस्तान। इसके पाँचों पड़ोसी भी समुद्र से कटे हुए हैं।", "दूसरा है छोटा-सा लिकटेंस्टाइन, आल्प्स में स्विट्ज़रलैंड और ऑस्ट्रिया के बीच बसा।", "इनमें से किसी से भी समुद्र तक पहुँचने के लिए कम से कम दो सीमाएँ पार करनी पड़ती हैं।", "क्या आप जानते थे कि ऐसे सिर्फ़ दो देश हैं?"]},
 "id": {"title": "Hanya 2 Negara yang Terkurung Daratan Ganda", "desc": "Uzbekistan dan Liechtenstein tidak punya pantai, begitu juga semua tetangganya.",
        "lines": ["Hanya dua negara di dunia yang terkurung daratan ganda.", "Artinya mereka tidak punya pantai, dan tak satu pun negara di sekitarnya punya.", "Yang pertama Uzbekistan, di Asia Tengah. Kelima tetangganya juga tidak punya laut.", "Yang kedua Liechtenstein yang mungil, terselip di antara Swiss dan Austria di Pegunungan Alpen.", "Dari keduanya, kamu harus melewati setidaknya dua perbatasan hanya untuk sampai ke laut.", "Tahukah kamu hanya ada dua?"]},
 "fr": {"title": "Seuls 2 pays sont doublement enclavés", "desc": "L'Ouzbékistan et le Liechtenstein n'ont pas de côte, et aucun de leurs voisins non plus."},
 "de": {"title": "Nur 2 Länder sind doppelt binnenländisch", "desc": "Usbekistan und Liechtenstein haben keine Küste, und auch keiner ihrer Nachbarn."},
 "ar": {"title": "دولتان فقط محاطتان باليابسة مرتين", "desc": "أوزبكستان وليختنشتاين بلا سواحل، وكذلك جميع جيرانهما."},
 "ja": {"title": "二重内陸国はたった2か国", "desc": "ウズベキスタンとリヒテンシュタインは海岸線がなく、隣国もすべて内陸国だ。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-031-double-landlocked", title=META["title"], seed=231, music=[(0, "curious"), (3, "drive")], emphasis={"two", "Uzbekistan", "Liechtenstein", "sea"})
