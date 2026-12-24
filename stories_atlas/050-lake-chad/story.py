"""LAKE CHAD SHRANK BY ABOUT 90%. Atlas of Why (Short).

Facts: Lake Chad, shared by Chad, Cameroon, Niger and Nigeria, covered about 25,000 km2 in the 1960s and under 2,000 km2 in
the 1980s; stable over the two decades to 2020 (Pham-Duc et al., Scientific Reports 2020); causes include repeated droughts and irrigation that draws water from its rivers,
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
    ("One of Africa's biggest lakes lost about ninety percent of its open water in just a few decades.",
     {"cam": [(15, 10, 1.2), (14, 13, 10.0)], "move": 2.2, "hl": FOUR, "dots": [(*LC, B, 2.0)], "labels": [(14.0, 14.6, "Lake Chad", 2.2)]}),
    ("This is Lake Chad. In the 1960s, it covered about twenty-five thousand square kilometers, bigger than some small countries.",
     {"cam": (14, 13, 28.0), "hl": FOUR, "dots": [(*LC, B, 0.0)], "circle": (*LC, 90, B), "text": [("big", "~25,000 km\u00b2", 1.4, B), ("sub", "in the 1960s", 1.7, None)]}),
    ("By the 1980s, less than two thousand was left. Long droughts, and farms taking water from its rivers, had drained it.",
     {"cam": (14, 13, 28.0), "hl": FOUR, "dots": [(*LC, R, 0.0)], "circle": (*LC, 25, R), "rivers": ["Chari"], "river_glow": 0.8, "text": [("big", "\u221290%", 0.8, R)]}),
    ("Four countries meet at its shores: Chad, Cameroon, Niger and Nigeria.",
     {"cam": (14, 13, 4.0), "hl": FOUR, "dots": [(*LC, B, 0.0)], "text": [("big", "4", 0.6, Y), ("sub", "countries", 0.9, None)]}),
    ("But it stopped shrinking. Satellites show it has been roughly stable for about twenty years, though still far smaller than before.",
     {"cam": (14, 12, 3.0), "hl": FOUR, "dots": [(*LC, B, 0.0)], "text": [("pill", "STABLE SINCE ~2000", 1.0, O)]}),
    ("Did you know a lake this big almost vanished?",
     {"cam": [(14, 13, 8.0), (15, 10, 1.2)], "move": 2.0, "hl": FOUR, "dots": [(*LC, B, 0.0)], "text": [("title", "IT ALMOST VANISHED", 0.2, Y)]}),
]
META = {"title": "The Giant Lake That Almost Vanished",
        "desc": "Lake Chad covered about 25,000 square kilometers in the 1960s and less than 2,000 by the 1980s, after long droughts and heavy use of its river water. Satellite studies show it has been roughly stable over the last two decades, but far smaller than before.",
        "sources": "Pham-Duc et al., Scientific Reports (2020); UNCCD.",
        "tags": ["lake chad", "shrinking lake", "chad", "nigeria", "cameroon", "niger", "climate", "geography"],
        "cover": {"line": 2, "off": 1.6, "text": ["THIS LAKE", "LOST 90%"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El lago gigante que casi desapareció", "desc": "El lago Chad perdió más del 90 % de su agua abierta entre los años sesenta y ochenta.",
        "lines": ["Uno de los lagos más grandes de África perdió cerca del noventa por ciento de su agua abierta en pocas décadas.", "Este es el lago Chad. En los años sesenta cubría unos veinticinco mil kilómetros cuadrados, más que algunos países pequeños.", "En los años ochenta quedaban menos de dos mil. Las largas sequías, y los cultivos que toman agua de sus ríos, lo habían vaciado.", "Cuatro países se reparten sus orillas: Chad, Camerún, Níger y Nigeria.", "Pero dejó de encogerse. Los satélites muestran que lleva unos veinte años bastante estable, aunque sigue siendo mucho más pequeño que antes.", "¿Sabías que un lago tan grande casi desapareció?"]},
 "pt": {"title": "O lago gigante que quase sumiu", "desc": "O Lago Chade perdeu mais de 90% da sua água aberta entre os anos 1960 e 1980.",
        "lines": ["Um dos maiores lagos da África perdeu cerca de noventa por cento da sua água aberta em poucas décadas.", "Este é o Lago Chade. Nos anos sessenta, ele cobria cerca de vinte e cinco mil quilômetros quadrados, mais que alguns países pequenos.", "Nos anos oitenta, restavam menos de dois mil. Longas secas, e lavouras tirando água dos seus rios, tinham secado o lago.", "Quatro países dividem suas margens: Chade, Camarões, Níger e Nigéria.", "Mas ele parou de encolher. Satélites mostram que está mais ou menos estável há uns vinte anos, embora ainda muito menor do que antes.", "Você sabia que um lago tão grande quase sumiu?"]},
 "hi": {"title": "वह विशाल झील जो लगभग ग़ायब हो गई", "desc": "1960 से 1980 के दशक के बीच चाड झील का 90% से ज़्यादा खुला पानी ख़त्म हो गया।",
        "lines": ["अफ़्रीका की सबसे बड़ी झीलों में से एक ने कुछ ही दशकों में अपना लगभग नब्बे प्रतिशत खुला पानी खो दिया।", "यह है चाड झील। उन्नीस सौ साठ के दशक में यह लगभग पच्चीस हज़ार वर्ग किलोमीटर में फैली थी, कुछ छोटे देशों से भी बड़ी।", "उन्नीस सौ अस्सी के दशक तक दो हज़ार से भी कम बचा था। लंबे सूखे, और इसकी नदियों से पानी लेते खेतों ने इसे सुखा दिया था।", "चार देश इसके किनारे साझा करते हैं: चाड, कैमरून, नाइजर और नाइजीरिया।", "लेकिन इसका सिकुड़ना रुक गया। उपग्रह दिखाते हैं कि यह लगभग बीस साल से काफ़ी हद तक स्थिर है, हालाँकि पहले से अब भी बहुत छोटी है।", "क्या आप जानते थे कि इतनी बड़ी झील लगभग ग़ायब हो गई थी?"]},
 "id": {"title": "Danau Raksasa yang Hampir Lenyap", "desc": "Danau Chad kehilangan lebih dari 90% perairan terbukanya antara 1960-an dan 1980-an.",
        "lines": ["Salah satu danau terbesar di Afrika kehilangan sekitar sembilan puluh persen perairan terbukanya hanya dalam beberapa dekade.", "Inilah Danau Chad. Pada 1960-an, luasnya sekitar dua puluh lima ribu kilometer persegi, lebih besar dari beberapa negara kecil.", "Pada 1980-an, tersisa kurang dari dua ribu. Kemarau panjang, dan pertanian yang mengambil air dari sungainya, telah mengeringkannya.", "Empat negara berbagi tepiannya: Chad, Kamerun, Niger, dan Nigeria.", "Tapi danau ini berhenti menyusut. Satelit menunjukkan luasnya kurang lebih stabil selama sekitar dua puluh tahun, meski masih jauh lebih kecil dari dulu.", "Tahukah kamu danau sebesar ini hampir lenyap?"]},
 "fr": {"title": "Le lac géant qui a failli disparaître", "desc": "Le lac Tchad a perdu plus de 90 % de ses eaux libres entre les années 1960 et 1980."},
 "de": {"title": "Der Riesensee, der fast verschwand", "desc": "Der Tschadsee verlor zwischen den 1960er- und 1980er-Jahren über 90 % seiner offenen Wasserfläche."},
 "ar": {"title": "البحيرة العملاقة التي كادت تختفي", "desc": "فقدت بحيرة تشاد أكثر من 90% من مياهها المفتوحة بين الستينيات والثمانينيات."},
 "ja": {"title": "消えかけた巨大な湖", "desc": "チャド湖は1960年代から1980年代にかけて水面の90%以上を失った。"}}
CUT = [3]
setup(globals(), slug="atlas-050-lake-chad", title=META["title"], seed=250, music=[(0, "somber"), (4, "curious")], emphasis={"Chad", "ninety", "shrunk", "drought"})
