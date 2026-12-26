"""THE EQUATOR CROSSES 13 COUNTRIES. Atlas of Why (Short).

Facts: the equator passes through the land or territorial waters of 13 countries: Ecuador, Colombia, Brazil,
Sao Tome and Principe, Gabon, Republic of the Congo, DR Congo, Uganda, Kenya, Somalia, Maldives, Indonesia and
Kiribati; Ecuador is named after it (Spanish 'ecuador' = equator); it is about 40,075 km long (Wikipedia 'Equator').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
EQ = {k: (Y, 255) for k in ["ECU", "COL", "BRA", "STP", "GAB", "COG", "COD", "UGA", "KEN", "SOM", "MDV", "IDN", "KIR"]}


def eq(lon0):
    """equator segment on the visible half of the globe around lon0"""
    return [(lon0 - 80 + 4 * i, 0.0) for i in range(41)]


S = [
    ("Thirteen countries sit on the equator. One of them is even named after it.",
     {"cam": [(0, 10, 0.9), (-60, 0, 1.0)], "move": 2.2, "hl": EQ, "lines": [(eq(-60), R, 5, 1.6, 2.0)]}),
    ("In South America, it crosses Ecuador, Colombia and Brazil. Ecuador literally means equator in Spanish.",
     {"cam": (-62, 0, 1.6), "hl": EQ, "lines": [(eq(-62), R, 5, 0.0, 0.01)], "labels": [(-78.5, -2.5, "Ecuador", 2.6)]}),
    ("In Africa: São Tomé and Príncipe, Gabon, both Congos, Uganda, Kenya and Somalia.",
     {"cam": (20, 0, 1.5), "hl": EQ, "lines": [(eq(20), R, 5, 0.0, 0.01)]}),
    ("And across the oceans: the Maldives, Indonesia and Kiribati.",
     {"cam": (120, 0, 1.0), "hl": EQ, "lines": [(eq(120), R, 5, 0.0, 0.01)]}),
    ("Most of the equator is open ocean. Land covers only about a fifth of its forty thousand kilometers.",
     {"cam": (-150, 0, 1.0), "hl": EQ, "lines": [(eq(-150), R, 5, 0.0, 0.01)], "text": [("big", "40,075 km", 0.8, B), ("sub", "around the Earth", 1.1, None)]}),
    ("How many equator countries could you name?",
     {"cam": [(-60, 0, 1.0), (0, 10, 0.9)], "move": 2.0, "hl": EQ, "text": [("title", "13 COUNTRIES", 0.2, Y)]}),
]
META = {"title": "The 13 Countries on the Equator",
        "desc": "The equator passes through 13 countries: Ecuador, Colombia, Brazil, Sao Tome and Principe, Gabon, the Republic of the Congo, DR Congo, Uganda, Kenya, Somalia, the Maldives, Indonesia and Kiribati. Ecuador is named after it. (The count includes the Maldives and Kiribati, where it crosses only their waters.)",
        "sources": "Wikipedia ('Equator', 'List of countries on the equator').",
        "tags": ["equator", "countries on the equator", "ecuador", "latitude", "geography quiz", "geography"],
        "cover": {"line": 0, "off": 3.0, "text": ["13 COUNTRIES", "ON ONE LINE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Los 13 países del ecuador", "desc": "El ecuador cruza 13 países, y uno de ellos lleva su nombre.",
        "lines": ["Trece países están sobre el ecuador. Uno de ellos incluso lleva su nombre.", "En Sudamérica cruza Ecuador, Colombia y Brasil. Ecuador significa literalmente eso: la línea del ecuador.", "En África: Santo Tomé y Príncipe, Gabón, los dos Congos, Uganda, Kenia y Somalia.", "Y en los océanos: Maldivas, Indonesia y Kiribati.", "La mayor parte del ecuador es océano abierto. La tierra ocupa solo una quinta parte de sus cuarenta mil kilómetros.", "¿Cuántos países del ecuador sabrías nombrar?"]},
 "pt": {"title": "Os 13 países da linha do Equador", "desc": "A linha do Equador cruza 13 países, e um deles tem o seu nome.",
        "lines": ["Treze países ficam sobre a linha do Equador. Um deles até tem o nome dela.", "Na América do Sul, ela cruza o Equador, a Colômbia e o Brasil. Equador, em espanhol, é o nome da própria linha.", "Na África: São Tomé e Príncipe, Gabão, os dois Congos, Uganda, Quênia e Somália.", "E pelos oceanos: Maldivas, Indonésia e Kiribati.", "A maior parte da linha é oceano aberto. A terra cobre só cerca de um quinto dos seus quarenta mil quilômetros.", "Quantos países da linha do Equador você sabe dizer?"]},
 "hi": {"title": "भूमध्य रेखा पर बसे 13 देश", "desc": "भूमध्य रेखा 13 देशों से होकर गुज़रती है, और एक देश का नाम ही इसी पर है।",
        "lines": ["तेरह देश भूमध्य रेखा पर बसे हैं। उनमें से एक का नाम तो इसी रेखा पर रखा गया है।", "दक्षिण अमेरिका में यह इक्वाडोर, कोलंबिया और ब्राज़ील से गुज़रती है। स्पेनिश में इक्वाडोर का मतलब ही भूमध्य रेखा है।", "अफ़्रीका में: साओ टोमे और प्रिंसिपे, गैबॉन, दोनों कांगो, युगांडा, केन्या और सोमालिया।", "और महासागरों के पार: मालदीव, इंडोनेशिया और किरिबाती।", "भूमध्य रेखा का ज़्यादातर हिस्सा खुला समुद्र है। इसके चालीस हज़ार किलोमीटर में से सिर्फ़ लगभग पाँचवाँ हिस्सा ज़मीन पर है।", "आप भूमध्य रेखा वाले कितने देशों के नाम बता सकते हैं?"]},
 "id": {"title": "13 Negara di Garis Khatulistiwa", "desc": "Garis khatulistiwa melintasi 13 negara, termasuk Indonesia.",
        "lines": ["Tiga belas negara dilintasi garis khatulistiwa. Salah satunya bahkan dinamai dari garis itu.", "Di Amerika Selatan, ia melintasi Ekuador, Kolombia, dan Brasil. Ekuador dalam bahasa Spanyol berarti khatulistiwa.", "Di Afrika: Sao Tome dan Principe, Gabon, kedua Kongo, Uganda, Kenya, dan Somalia.", "Dan melintasi samudra: Maladewa, Indonesia, dan Kiribati.", "Sebagian besar garis khatulistiwa adalah laut lepas. Daratan hanya sekitar seperlima dari empat puluh ribu kilometernya.", "Berapa negara khatulistiwa yang bisa kamu sebutkan?"]},
 "fr": {"title": "Les 13 pays sur l'équateur", "desc": "L'équateur traverse 13 pays, dont l'un porte son nom."},
 "de": {"title": "Die 13 Länder am Äquator", "desc": "Der Äquator verläuft durch 13 Länder, eines davon ist nach ihm benannt."},
 "ar": {"title": "الدول الـ13 على خط الاستواء", "desc": "يمر خط الاستواء عبر 13 دولة، وإحداها تحمل اسمه."},
 "ja": {"title": "赤道が通る13の国", "desc": "赤道は13か国を通り、その一つは赤道にちなんで名付けられた。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-047-equator-countries", title=META["title"], seed=247, music=[(0, "drive"), (3, "curious")], emphasis={"equator", "Ecuador", "thirteen", "ocean"})
