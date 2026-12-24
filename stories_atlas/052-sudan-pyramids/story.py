"""SUDAN HAS MORE PYRAMIDS THAN EGYPT. Atlas of Why (Short).

Facts: Sudan has around 200 or more pyramids (sites at Meroe, Nuri, El-Kurru), built by the Kingdom of Kush, more than
Egypt's roughly 120; they are smaller and steeper; Kushite kings ruled Egypt as its 25th Dynasty (c. 8th-7th century
BCE); the Meroe pyramids are a UNESCO World Heritage Site (2011) (UNESCO 'Archaeological Sites of the Island of Meroe';
Britannica 'Meroe'; Wikipedia 'Nubian pyramids').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
MEROE = (33.75, 16.94)
GIZA = (31.13, 29.98)
S = [
    ("The country with the most pyramids isn't Egypt. It's Sudan.",
     {"cam": [(20, 20, 1.2), (32, 22, 2.6)], "move": 2.2, "hl": {"SDN": (Y, 255), "EGY": (B, 220)}}),
    ("Egypt has around a hundred and twenty. Sudan has more than two hundred.",
     {"cam": (32, 22, 2.6), "hl": {"SDN": (Y, 255), "EGY": (B, 220)}, "dots": [(*GIZA, B, 0.4), (*MEROE, Y, 2.2)], "text": [("big", "~120", 0.4, B), ("big", "200+", 2.6, Y)]}),
    ("They were built by the Kingdom of Kush, along the Nile, south of Egypt.",
     {"cam": (33, 18, 5.0), "hl": {"SDN": (Y, 255)}, "rivers": ["Nile"], "river_glow": 0.8, "dots": [(*MEROE, Y, 0.0)], "labels": [(33.75, 17.9, "Meroe", 0.6)]}),
    ("They're smaller and much steeper than the pyramids of Giza. And for a while, Kush's kings even ruled Egypt itself.",
     {"cam": [(33, 18, 5.0), (31, 26, 2.6)], "move": 4.0, "hl": {"SDN": (Y, 255), "EGY": (O, 230)}, "text": [("pill", "KUSH RULED EGYPT", 3.6, O)]}),
    ("Today, the pyramids of Meroë are a UNESCO World Heritage Site. But they get only a tiny fraction of Egypt's visitors.",
     {"cam": (33.75, 16.94, 8.0), "hl": {"SDN": (Y, 255)}, "dots": [(*MEROE, Y, 0.0)], "text": [("pill", "UNESCO WORLD HERITAGE", 1.0, B)]}),
    ("Had you ever heard of Sudan's pyramids?",
     {"cam": [(32, 22, 2.6), (20, 20, 1.2)], "move": 2.0, "hl": {"SDN": (Y, 255)}, "text": [("title", "MORE PYRAMIDS THAN EGYPT", 0.2, Y)]}),
]
META = {"title": "Sudan Has More Pyramids Than Egypt",
        "desc": "Sudan has more than 200 pyramids, more than Egypt's roughly 120. They were built by the Kingdom of Kush along the Nile; Kush's kings once ruled Egypt as its 25th Dynasty. The pyramids of Meroe are a UNESCO World Heritage Site.",
        "sources": "UNESCO ('Archaeological Sites of the Island of Meroe'); Britannica ('Meroe', 'Kush'); Wikipedia ('Nubian pyramids').",
        "tags": ["sudan", "pyramids", "nubian pyramids", "meroe", "kush", "egypt", "history", "geography"],
        "cover": {"line": 1, "off": 3.4, "text": ["MORE PYRAMIDS", "THAN EGYPT"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Sudán tiene más pirámides que Egipto", "desc": "Sudán tiene unas 200 pirámides, construidas por el reino de Kush.",
        "lines": ["El país con más pirámides no es Egipto. Es Sudán.", "Egipto tiene unas ciento veinte. Sudán tiene más de doscientas.", "Las construyó el reino de Kush, a orillas del Nilo, al sur de Egipto.", "Son más pequeñas y mucho más empinadas que las de Guiza. Y durante un tiempo, los reyes de Kush llegaron a gobernar Egipto.", "Hoy, las pirámides de Meroe son Patrimonio de la Humanidad. Pero reciben solo una pequeña parte de los visitantes de Egipto.", "¿Habías oído hablar de las pirámides de Sudán?"]},
 "pt": {"title": "O Sudão tem mais pirâmides que o Egito", "desc": "O Sudão tem cerca de 200 pirâmides, construídas pelo reino de Cuxe.",
        "lines": ["O país com mais pirâmides não é o Egito. É o Sudão.", "O Egito tem cerca de cento e vinte. O Sudão tem mais de duzentas.", "Elas foram construídas pelo reino de Cuxe, às margens do Nilo, ao sul do Egito.", "São menores e bem mais inclinadas que as de Gizé. E por um tempo, os reis de Cuxe chegaram a governar o próprio Egito.", "Hoje, as pirâmides de Meroé são Patrimônio Mundial da UNESCO. Mas recebem só uma pequena parte dos visitantes do Egito.", "Você já tinha ouvido falar das pirâmides do Sudão?"]},
 "hi": {"title": "सूडान में मिस्र से ज़्यादा पिरामिड हैं", "desc": "सूडान में लगभग 200 पिरामिड हैं, जिन्हें कुश राज्य ने बनाया था।",
        "lines": ["सबसे ज़्यादा पिरामिड वाला देश मिस्र नहीं है। वह है सूडान।", "मिस्र में लगभग एक सौ बीस पिरामिड हैं। सूडान में दो सौ से ज़्यादा।", "इन्हें कुश राज्य ने बनाया था, नील नदी के किनारे, मिस्र के दक्षिण में।", "ये गीज़ा के पिरामिडों से छोटे और कहीं ज़्यादा खड़े हैं। और कुछ समय के लिए कुश के राजाओं ने ख़ुद मिस्र पर भी राज किया।", "आज मेरोए के पिरामिड यूनेस्को विश्व धरोहर हैं। लेकिन यहाँ मिस्र के मुक़ाबले बहुत कम पर्यटक आते हैं।", "क्या आपने सूडान के पिरामिडों के बारे में सुना था?"]},
 "id": {"title": "Sudan Punya Lebih Banyak Piramida daripada Mesir", "desc": "Sudan punya sekitar 200 piramida yang dibangun Kerajaan Kush.",
        "lines": ["Negara dengan piramida terbanyak bukan Mesir. Tapi Sudan.", "Mesir punya sekitar seratus dua puluh. Sudan punya lebih dari dua ratus.", "Piramida itu dibangun Kerajaan Kush, di sepanjang Sungai Nil, di selatan Mesir.", "Ukurannya lebih kecil dan jauh lebih curam daripada piramida Giza. Dan untuk sementara waktu, raja-raja Kush bahkan memerintah Mesir.", "Kini, piramida Meroe adalah Situs Warisan Dunia UNESCO. Tapi pengunjungnya hanya sebagian kecil dari pengunjung Mesir.", "Pernahkah kamu mendengar tentang piramida Sudan?"]},
 "fr": {"title": "Le Soudan compte plus de pyramides que l'Égypte", "desc": "Le Soudan compte environ 200 pyramides, bâties par le royaume de Koush."},
 "de": {"title": "Der Sudan hat mehr Pyramiden als Ägypten", "desc": "Im Sudan stehen rund 200 Pyramiden, erbaut vom Königreich Kusch."},
 "ar": {"title": "في السودان أهرامات أكثر من مصر", "desc": "يضم السودان نحو 200 هرم بنتها مملكة كوش."},
 "ja": {"title": "スーダンにはエジプトより多くのピラミッドがある", "desc": "スーダンにはクシュ王国が築いた約200基のピラミッドがある。"}}
setup(globals(), slug="atlas-052-sudan-pyramids", title=META["title"], seed=252, music=[(0, "wonder"), (3, "curious")], emphasis={"Sudan", "pyramids", "Kush", "Egypt"})
