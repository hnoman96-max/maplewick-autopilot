"""JAPAN HAS OVER 14,000 ISLANDS. Atlas of Why (Short).

Facts: in 2023 the Geospatial Information Authority of Japan recounted the country's islands using digital maps
and found 14,125, more than double the 6,852 counted in 1987 by the Japan Coast Guard; the count includes islands
with a coastline of at least 100 m; about 400 are inhabited; the four main islands are Honshu, Hokkaido, Kyushu and
Shikoku (GSI 2023; Kyodo/Japan Times reports).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
S = [
    ("Japan suddenly gained more than seven thousand islands. Without anything changing at all.",
     {"cam": [(130, 35, 1.2), (137, 37, 2.6)], "move": 2.2, "hl": {"JPN": (R, 255)}}),
    ("For decades, the official count was six thousand eight hundred and fifty-two.",
     {"cam": (137, 37, 2.6), "hl": {"JPN": (R, 255)}, "text": [("big", "6,852", 0.8, W), ("sub", "the old count", 1.1, None)]}),
    ("Then in 2023, Japan recounted using detailed digital maps, and found fourteen thousand one hundred and twenty-five.",
     {"cam": (137, 37, 2.6), "hl": {"JPN": (R, 255)}, "text": [("big", "2023", 0.6, None), ("big", "14,125", 3.4, Y), ("sub", "the new count", 3.7, None)]}),
    ("The islands were always there. Better maps simply picked up thousands of tiny ones that had been missed.",
     {"cam": (129.5, 33, 6.0), "hl": {"JPN": (R, 255)}, "text": [("pill", "BETTER MAPS", 1.6, B)]}),
    ("Most are tiny and empty. Only a few hundred have people living on them.",
     {"cam": (137, 37, 2.6), "hl": {"JPN": (R, 255)}, "text": [("pill", "ONLY ~400 INHABITED", 1.2, O)]}),
    ("Can you name Japan's four main islands?",
     {"cam": [(137, 37, 2.6), (130, 35, 1.2)], "move": 2.0, "hl": {"JPN": (R, 255)}, "text": [("title", "14,125 ISLANDS", 0.2, Y)]}),
]
META = {"title": "Japan Found 7,000 New Islands",
        "desc": "Japan's official island count was 6,852 for decades. In 2023 a recount using detailed digital maps found 14,125. Nothing changed on the ground: better maps picked up thousands of small islands. Only about 400 are inhabited.",
        "sources": "Geospatial Information Authority of Japan (2023); Japan Coast Guard (1987 count); news reports (Kyodo, The Japan Times).",
        "tags": ["japan", "japan islands", "14125 islands", "maps", "islands", "geography"],
        "cover": {"line": 2, "off": 4.2, "text": ["7,000 NEW", "ISLANDS?"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Japón encontró 7.000 islas nuevas", "desc": "En 2023, un nuevo recuento de Japón encontró 14.125 islas, frente a 6.852.",
        "lines": ["Japón ganó de repente más de siete mil islas. Sin que cambiara absolutamente nada.", "Durante décadas, la cifra oficial fue de seis mil ochocientas cincuenta y dos.", "Entonces, en 2023, Japón volvió a contar con mapas digitales detallados, y encontró catorce mil ciento veinticinco.", "Las islas siempre estuvieron ahí. Los mejores mapas simplemente detectaron miles de islas diminutas que se habían pasado por alto.", "La mayoría son diminutas y están vacías. Solo unos pocos cientos están habitadas.", "¿Puedes nombrar las cuatro islas principales de Japón?"]},
 "pt": {"title": "O Japão encontrou 7 mil ilhas novas", "desc": "Em 2023, uma nova contagem do Japão encontrou 14.125 ilhas, contra 6.852.",
        "lines": ["O Japão ganhou de repente mais de sete mil ilhas. Sem que nada mudasse.", "Por décadas, a contagem oficial foi de seis mil oitocentas e cinquenta e duas.", "Então, em 2023, o Japão contou de novo usando mapas digitais detalhados, e encontrou catorze mil cento e vinte e cinco.", "As ilhas sempre estiveram lá. Mapas melhores apenas encontraram milhares de ilhas minúsculas que tinham passado despercebidas.", "A maioria é minúscula e vazia. Só algumas centenas têm moradores.", "Você consegue dizer as quatro ilhas principais do Japão?"]},
 "hi": {"title": "जापान को 7,000 नए द्वीप मिले", "desc": "2023 में जापान की नई गिनती में 6,852 की जगह 14,125 द्वीप निकले।",
        "lines": ["जापान के पास अचानक सात हज़ार से ज़्यादा नए द्वीप आ गए। बिना कुछ बदले।", "दशकों तक आधिकारिक गिनती छह हज़ार आठ सौ बावन थी।", "फिर दो हज़ार तेईस में जापान ने बारीक डिजिटल नक्शों से दोबारा गिनती की, और चौदह हज़ार एक सौ पच्चीस द्वीप पाए।", "द्वीप तो हमेशा से वहीं थे। बेहतर नक्शों ने बस हज़ारों छोटे द्वीप पकड़ लिए जो पहले छूट गए थे।", "ज़्यादातर बहुत छोटे और ख़ाली हैं। सिर्फ़ कुछ सौ पर ही लोग रहते हैं।", "क्या आप जापान के चार मुख्य द्वीपों के नाम बता सकते हैं?"]},
 "id": {"title": "Jepang Menemukan 7.000 Pulau Baru", "desc": "Pada 2023, penghitungan ulang Jepang menemukan 14.125 pulau, bukan 6.852.",
        "lines": ["Jepang tiba-tiba punya lebih dari tujuh ribu pulau tambahan. Tanpa ada yang berubah sama sekali.", "Selama puluhan tahun, jumlah resminya enam ribu delapan ratus lima puluh dua.", "Lalu pada 2023, Jepang menghitung ulang dengan peta digital yang detail, dan menemukan empat belas ribu seratus dua puluh lima.", "Pulau-pulau itu selalu ada. Peta yang lebih baik hanya menangkap ribuan pulau kecil yang dulu terlewat.", "Sebagian besar kecil dan kosong. Hanya beberapa ratus yang berpenghuni.", "Bisakah kamu menyebut empat pulau utama Jepang?"]},
 "fr": {"title": "Le Japon a trouvé 7 000 nouvelles îles", "desc": "En 2023, un nouveau recensement a compté 14 125 îles au Japon, contre 6 852."},
 "de": {"title": "Japan hat 7.000 neue Inseln gefunden", "desc": "2023 ergab eine Neuzählung 14.125 Inseln statt 6.852."},
 "ar": {"title": "اليابان اكتشفت 7000 جزيرة جديدة", "desc": "في 2023 أحصت اليابان 14125 جزيرة بدلًا من 6852."},
 "ja": {"title": "日本の島は1万4125島だった", "desc": "2023年、国土地理院がデジタル地図で数え直し、島の数は6852から14125になった。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-045-japan-islands", title=META["title"], seed=245, music=[(0, "curious"), (3, "wonder")], emphasis={"Japan", "islands", "maps", "fourteen"})
