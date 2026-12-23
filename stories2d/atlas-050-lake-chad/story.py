"""LAKE CHAD SHRANK BY ABOUT 90%. Atlas of Why (Short).

Facts: Lake Chad, shared by Chad, Cameroon, Niger and Nigeria, covered about 25,000 km2 in the 1960s and has shrunk by
about 90% since then (FAO; UNEP); causes include repeated droughts and irrigation that draws water from its rivers,
mainly the Chari; around 30 million people live in the wider Lake Chad basin region and depend on it (UNEP, FAO);
its area varies a lot by season and year.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
LC = (14.0, 13.2)
FOUR = {"TCD": (Y, 230), "CMR": (G, 220), "NER": (O, 220), "NGA": (B, 220)}
S = [
    ("One of Africa's biggest lakes has lost about ninety percent of its size in sixty years.",
     {"cam": [(15, 10, 1.2), (14, 13, 10.0)], "move": 2.2, "hl": FOUR, "dots": [(*LC, B, 2.0)], "labels": [(14.0, 14.6, "Lake Chad", 2.2)]}),
    ("This is Lake Chad. In the 1960s, it covered about twenty-five thousand square kilometers, bigger than some small countries.",
     {"cam": (14, 13, 28.0), "hl": FOUR, "dots": [(*LC, B, 0.0)], "circle": (*LC, 90, B), "text": [("big", "~25,000 km\u00b2", 1.4, B), ("sub", "in the 1960s", 1.7, None)]}),
    ("Today, its open water is a fraction of that. Long droughts, and farms taking water from its rivers, drained it away.",
     {"cam": (14, 13, 28.0), "hl": FOUR, "dots": [(*LC, R, 0.0)], "circle": (*LC, 28, R), "rivers": ["Chari"], "river_glow": 0.8, "text": [("big", "\u221290%", 0.8, R)]}),
    ("Four countries meet at its shores: Chad, Cameroon, Niger and Nigeria.",
     {"cam": (14, 13, 4.0), "hl": FOUR, "dots": [(*LC, B, 0.0)], "text": [("big", "4", 0.6, Y), ("sub", "countries", 0.9, None)]}),
    ("And tens of millions of people in the region depend on it for fishing, farming and water.",
     {"cam": (14, 12, 3.0), "hl": FOUR, "dots": [(*LC, B, 0.0)], "text": [("pill", "MILLIONS DEPEND ON IT", 1.0, O)]}),
    ("Can a shrinking lake be saved?",
     {"cam": [(14, 13, 8.0), (15, 10, 1.2)], "move": 2.0, "hl": FOUR, "dots": [(*LC, B, 0.0)], "text": [("title", "THE VANISHING LAKE", 0.2, Y)]}),
]
META = {"title": "This Lake Lost 90% of Its Size",
        "desc": "Lake Chad covered about 25,000 square kilometers in the 1960s and has shrunk by about 90% since, after long droughts and heavy use of its river water. Four countries share its shores, and tens of millions of people in the region depend on it.",
        "sources": "FAO; UN Environment Programme ('Lake Chad: almost gone'); Wikipedia ('Lake Chad').",
        "tags": ["lake chad", "shrinking lake", "chad", "nigeria", "cameroon", "niger", "climate", "geography"],
        "cover": {"line": 2, "off": 1.6, "text": ["THIS LAKE", "LOST 90%"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Este lago perdió el 90 % de su tamaño", "desc": "El lago Chad se ha reducido cerca de un 90 % desde los años sesenta.",
        "lines": ["Uno de los lagos más grandes de África ha perdido cerca del noventa por ciento de su tamaño en sesenta años.", "Este es el lago Chad. En los años sesenta cubría unos veinticinco mil kilómetros cuadrados, más que algunos países pequeños.", "Hoy, su agua abierta es una fracción de eso. Las largas sequías, y los cultivos que toman agua de sus ríos, lo fueron vaciando.", "Cuatro países se reparten sus orillas: Chad, Camerún, Níger y Nigeria.", "Y decenas de millones de personas en la región dependen de él para pescar, cultivar y beber.", "¿Se puede salvar un lago que se encoge?"]},
 "pt": {"title": "Este lago perdeu 90% do seu tamanho", "desc": "O Lago Chade encolheu cerca de 90% desde os anos 1960.",
        "lines": ["Um dos maiores lagos da África perdeu cerca de noventa por cento do seu tamanho em sessenta anos.", "Este é o Lago Chade. Nos anos sessenta, ele cobria cerca de vinte e cinco mil quilômetros quadrados, mais que alguns países pequenos.", "Hoje, sua água aberta é uma fração disso. Longas secas, e lavouras tirando água dos seus rios, foram secando o lago.", "Quatro países dividem suas margens: Chade, Camarões, Níger e Nigéria.", "E dezenas de milhões de pessoas na região dependem dele para pescar, plantar e ter água.", "Dá para salvar um lago que está encolhendo?"]},
 "hi": {"title": "इस झील का 90% हिस्सा ग़ायब हो गया", "desc": "1960 के दशक से चाड झील लगभग 90% सिकुड़ चुकी है।",
        "lines": ["अफ़्रीका की सबसे बड़ी झीलों में से एक साठ साल में अपना लगभग नब्बे प्रतिशत आकार खो चुकी है।", "यह है चाड झील। उन्नीस सौ साठ के दशक में यह लगभग पच्चीस हज़ार वर्ग किलोमीटर में फैली थी, कुछ छोटे देशों से भी बड़ी।", "आज इसका खुला पानी उसका एक छोटा-सा हिस्सा है। लंबे सूखे, और इसकी नदियों से पानी लेते खेतों ने इसे सुखा दिया।", "चार देश इसके किनारे साझा करते हैं: चाड, कैमरून, नाइजर और नाइजीरिया।", "और इस इलाक़े के करोड़ों लोग मछली, खेती और पानी के लिए इस पर निर्भर हैं।", "क्या सिकुड़ती झील को बचाया जा सकता है?"]},
 "id": {"title": "Danau Ini Kehilangan 90% Luasnya", "desc": "Danau Chad menyusut sekitar 90% sejak 1960-an.",
        "lines": ["Salah satu danau terbesar di Afrika telah kehilangan sekitar sembilan puluh persen luasnya dalam enam puluh tahun.", "Inilah Danau Chad. Pada 1960-an, luasnya sekitar dua puluh lima ribu kilometer persegi, lebih besar dari beberapa negara kecil.", "Sekarang, perairan terbukanya hanya sebagian kecil dari itu. Kemarau panjang, dan pertanian yang mengambil air dari sungainya, membuatnya mengering.", "Empat negara berbagi tepiannya: Chad, Kamerun, Niger, dan Nigeria.", "Dan puluhan juta orang di kawasan itu bergantung padanya untuk ikan, pertanian, dan air.", "Bisakah danau yang menyusut diselamatkan?"]},
 "fr": {"title": "Ce lac a perdu 90 % de sa taille", "desc": "Le lac Tchad a perdu environ 90 % de sa superficie depuis les années 1960."},
 "de": {"title": "Dieser See hat 90 % seiner Fläche verloren", "desc": "Der Tschadsee ist seit den 1960er-Jahren um etwa 90 % geschrumpft."},
 "ar": {"title": "هذه البحيرة فقدت 90% من مساحتها", "desc": "تقلصت بحيرة تشاد بنحو 90% منذ ستينيات القرن الماضي."},
 "ja": {"title": "面積の9割を失った湖", "desc": "チャド湖は1960年代から面積の約90%を失った。"}}
setup(globals(), slug="atlas-050-lake-chad", title=META["title"], seed=250, music=[(0, "somber"), (4, "curious")], emphasis={"Chad", "ninety", "shrunk", "drought"})
