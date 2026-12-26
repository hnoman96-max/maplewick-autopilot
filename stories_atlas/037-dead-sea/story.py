"""THE LOWEST PLACE ON LAND. Atlas of Why (Short).

Facts: the Dead Sea shore is the lowest land on Earth, about 430 m below sea level and falling (Britannica; Wikipedia
'Dead Sea'); the level drops about 1 m per year; salinity ~34%, roughly ten times the ocean (~3.5%), so people float
easily and almost nothing lives in it except microbes. Bordered by Jordan to the east, Israel and the West Bank to
the west.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
DS = (35.5, 31.5)
S = [
    ("The lowest place you can stand on land is the shore of the Dead Sea.",
     {"cam": [(30, 30, 1.0), (35.5, 31.5, 14.0)], "move": 2.2, "dots": [(*DS, O, 2.0)], "labels": [(35.5, 32.6, "Dead Sea", 2.2)]}),
    ("It's about four hundred and thirty meters below sea level, and it gets lower every year.",
     {"cam": (35.5, 31.5, 30.0), "dots": [(*DS, O, 0.0)], "text": [("big", "\u2212430 m", 0.8, B), ("sub", "below sea level", 1.1, None)]}),
    ("The water is about ten times saltier than the ocean. So salty that you float without even trying.",
     {"cam": (35.5, 31.5, 45.0), "dots": [(*DS, O, 0.0)], "text": [("big", "~10\u00d7", 0.8, Y), ("sub", "saltier than the ocean", 1.1, None)]}),
    ("It's called dead because almost nothing can live in it. No fish, no plants, only tiny microbes.",
     {"cam": (35.5, 31.5, 60.0), "dots": [(*DS, R, 0.0)], "text": [("pill", "NO FISH. NO PLANTS.", 1.2, R)]}),
    ("And it's shrinking. Its surface drops by about a meter every year, because the river that feeds it is used up along the way.",
     {"cam": (35.5, 32.0, 24.0), "dots": [(*DS, O, 0.0)], "lines": [([(35.56, 32.7), (35.57, 32.2), (35.55, 31.8)], B, 6, 1.6, 2.0)], "text": [("big", "~1 m", 0.8, O), ("sub", "lower every year", 1.1, None)]}),
    ("Would you float in the lowest sea on Earth?",
     {"cam": [(35.5, 31.5, 14.0), (30, 30, 1.0)], "move": 2.0, "dots": [(*DS, O, 0.0)], "text": [("title", "THE LOWEST PLACE", 0.2, Y)]}),
]
META = {"title": "The Lowest Place on Land",
        "desc": "The shore of the Dead Sea is about 430 meters below sea level, the lowest land on Earth. Its water is about ten times saltier than the ocean, almost nothing lives in it, and it drops by about a meter a year.",
        "sources": "Britannica ('Dead Sea'); Wikipedia ('Dead Sea').",
        "tags": ["dead sea", "lowest place on earth", "below sea level", "salt water", "jordan", "geography"],
        "cover": {"line": 1, "off": 2.0, "text": ["430 M", "BELOW THE SEA"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El lugar más bajo de la Tierra firme", "desc": "La orilla del mar Muerto está a unos 430 metros bajo el nivel del mar.",
        "lines": ["El lugar más bajo en el que puedes pararte en tierra firme es la orilla del mar Muerto.", "Está a unos cuatrocientos treinta metros bajo el nivel del mar, y baja cada año.", "El agua es unas diez veces más salada que el océano. Tan salada que flotas sin esfuerzo.", "Se llama muerto porque casi nada puede vivir en él. Ni peces ni plantas, solo microbios diminutos.", "Y se está encogiendo. Su superficie baja cerca de un metro al año, porque el río que lo alimenta se usa por el camino.", "¿Flotarías en el mar más bajo de la Tierra?"]},
 "pt": {"title": "O lugar mais baixo em terra firme", "desc": "A margem do Mar Morto fica cerca de 430 metros abaixo do nível do mar.",
        "lines": ["O lugar mais baixo onde você pode ficar em terra firme é a margem do Mar Morto.", "Fica cerca de quatrocentos e trinta metros abaixo do nível do mar, e desce mais a cada ano.", "A água é cerca de dez vezes mais salgada que o oceano. Tão salgada que você boia sem esforço.", "Ele se chama morto porque quase nada vive nele. Nem peixes, nem plantas, só micróbios minúsculos.", "E está encolhendo. A superfície baixa cerca de um metro por ano, porque o rio que o alimenta é usado pelo caminho.", "Você boiaria no mar mais baixo da Terra?"]},
 "hi": {"title": "ज़मीन पर सबसे नीची जगह", "desc": "मृत सागर का किनारा समुद्र तल से लगभग 430 मीटर नीचे है।",
        "lines": ["ज़मीन पर सबसे नीची जगह जहाँ आप खड़े हो सकते हैं, वह है मृत सागर का किनारा।", "यह समुद्र तल से लगभग चार सौ तीस मीटर नीचे है, और हर साल और नीचे जा रहा है।", "इसका पानी समुद्र से लगभग दस गुना ज़्यादा खारा है। इतना खारा कि आप बिना कोशिश के तैरते रहते हैं।", "इसे मृत इसलिए कहते हैं क्योंकि इसमें लगभग कुछ भी नहीं जी सकता। न मछली, न पौधे, सिर्फ़ छोटे सूक्ष्मजीव।", "और यह सिकुड़ रहा है। इसकी सतह हर साल लगभग एक मीटर नीचे जाती है, क्योंकि इसे भरने वाली नदी का पानी रास्ते में ही इस्तेमाल हो जाता है।", "क्या आप धरती के सबसे नीचे सागर में तैरना चाहेंगे?"]},
 "id": {"title": "Tempat Terendah di Daratan", "desc": "Tepi Laut Mati berada sekitar 430 meter di bawah permukaan laut.",
        "lines": ["Tempat terendah yang bisa kamu pijak di daratan adalah tepi Laut Mati.", "Letaknya sekitar empat ratus tiga puluh meter di bawah permukaan laut, dan makin rendah setiap tahun.", "Airnya sekitar sepuluh kali lebih asin dari laut. Saking asinnya, kamu mengapung tanpa berusaha.", "Disebut mati karena hampir tidak ada yang bisa hidup di sana. Tidak ada ikan, tidak ada tumbuhan, hanya mikroba kecil.", "Dan danau ini menyusut. Permukaannya turun sekitar satu meter per tahun, karena sungai yang mengisinya dipakai di sepanjang jalan.", "Mau mengapung di laut terendah di Bumi?"]},
 "fr": {"title": "Le point le plus bas des terres émergées", "desc": "La rive de la mer Morte est à environ 430 mètres sous le niveau de la mer."},
 "de": {"title": "Der tiefste Ort an Land", "desc": "Das Ufer des Toten Meeres liegt etwa 430 Meter unter dem Meeresspiegel."},
 "ar": {"title": "أخفض مكان على اليابسة", "desc": "يقع شاطئ البحر الميت على عمق نحو 430 مترًا تحت مستوى سطح البحر."},
 "ja": {"title": "陸上で最も低い場所", "desc": "死海の湖岸は海抜マイナス約430メートル。地球の陸地で最も低い場所。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-037-dead-sea", title=META["title"], seed=237, music=[(0, "wonder"), (3, "somber")], emphasis={"Dead", "salty", "float", "shrinking"})
