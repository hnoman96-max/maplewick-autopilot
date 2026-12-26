"""EVEREST ISN'T THE CLOSEST POINT TO SPACE. Atlas of Why (Short).

Facts: Everest summit 8,849 m above sea level; Chimborazo (Ecuador, ~1.47 S) ~6,263 m. Because Earth bulges at the
equator, Chimborazo's summit is ~2.07-2.17 km farther from Earth's centre than Everest's (NOAA: 'over 2,072 m';
Wikipedia: 2,163-2,168 m), making it the point on Earth's surface farthest from the centre (Guinness). Earth's
equatorial radius exceeds its polar radius by ~21 km.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
EV, CH = (86.93, 27.99), (-78.82, -1.47)
EQ = [([(lo, 0.0) for lo in range(-180, 181, 10)], Y, 4, 0.4, 1.4)]
S = [
    ("Mount Everest is the highest mountain on Earth. But it's not the closest point to space.",
     {"cam": [(60, 20, 1.0), (86.9, 28.0, 6.0)], "move": 2.2, "dots": [(*EV, B, 1.6)], "labels": [(86.93, 29.6, "Everest 8,849 m", 2.0)]}),
    ("That title goes to Chimborazo, a volcano in Ecuador, which is more than two and a half kilometers lower.",
     {"cam": [(86.9, 28.0, 3.0), (-78.8, -1.5, 6.0)], "move": 2.6, "hl": {"ECU": (O, 255)}, "dots": [(*CH, O, 2.4)], "labels": [(-78.82, 0.3, "Chimborazo 6,263 m", 2.8)]}),
    ("The trick is the shape of the Earth. It isn't a perfect ball. It bulges out around the equator.",
     {"cam": (-40, 10, 0.9), "lines": EQ, "text": [("pill", "THE EQUATORIAL BULGE", 1.4, Y)]}),
    ("Chimborazo sits almost exactly on the equator, right on top of that bulge.",
     {"cam": (-78.8, -1.5, 5.0), "hl": {"ECU": (O, 255)}, "lines": EQ, "dots": [(*CH, O, 0.2)]}),
    ("So measured from the center of the Earth, its summit is about two kilometers farther out than Everest's.",
     {"cam": (-78.8, -1.5, 5.0), "hl": {"ECU": (O, 255)}, "dots": [(*CH, O, 0.0)], "text": [("big", "+2 km", 0.8, Y), ("sub", "farther from Earth's center", 1.1, None)]}),
    ("Which one would you rather climb?",
     {"cam": [(-78.8, -1.5, 3.0), (-20, 10, 0.9)], "move": 2.0, "dots": [(*CH, O, 0.0), (*EV, B, 0.0)], "text": [("title", "EVEREST OR CHIMBORAZO?", 0.2, Y)]}),
]
META = {"title": "Everest Isn't the Closest Point to Space",
        "desc": "Everest is the highest mountain above sea level, but because Earth bulges at the equator, the summit of Chimborazo in Ecuador is about 2 km farther from Earth's centre, the point on the surface closest to space.",
        "sources": "NOAA Ocean Service ('What is the highest point on Earth as measured from Earth's center?'); Wikipedia ('Chimborazo', 'Summits farthest from the Earth's center'); Guinness World Records.",
        "tags": ["chimborazo", "mount everest", "ecuador", "equatorial bulge", "closest point to space", "highest mountain"],
        "cover": {"line": 4, "off": 1.6, "text": ["NOT EVEREST", "CLOSEST TO SPACE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El Everest no es el punto más cercano al espacio", "desc": "Por el abultamiento ecuatorial, la cima del Chimborazo, en Ecuador, está unos 2 km más lejos del centro de la Tierra que la del Everest.",
        "lines": ["El monte Everest es la montaña más alta de la Tierra. Pero no es el punto más cercano al espacio.", "Ese título es del Chimborazo, un volcán de Ecuador que es más de dos kilómetros y medio más bajo.", "El truco está en la forma de la Tierra. No es una esfera perfecta. Se abulta alrededor del ecuador.", "El Chimborazo está casi exactamente sobre el ecuador, justo encima de ese abultamiento.", "Así que, medida desde el centro de la Tierra, su cima está unos dos kilómetros más lejos que la del Everest.", "¿Cuál preferirías escalar?"]},
 "pt": {"title": "O Everest não é o ponto mais próximo do espaço", "desc": "Por causa do achatamento da Terra, o topo do Chimborazo, no Equador, fica cerca de 2 km mais longe do centro da Terra que o do Everest.",
        "lines": ["O Monte Everest é a montanha mais alta da Terra. Mas não é o ponto mais próximo do espaço.", "Esse título é do Chimborazo, um vulcão no Equador que é mais de dois quilômetros e meio mais baixo.", "O segredo está no formato da Terra. Ela não é uma bola perfeita. Ela se alarga em volta do equador.", "O Chimborazo fica quase exatamente na linha do equador, bem em cima dessa saliência.", "Então, medido a partir do centro da Terra, o seu topo fica cerca de dois quilômetros mais longe que o do Everest.", "Qual você preferiria escalar?"]},
 "hi": {"title": "एवरेस्ट अंतरिक्ष के सबसे क़रीब नहीं है", "desc": "धरती भूमध्य रेखा पर फूली हुई है, इसलिए इक्वाडोर के चिम्बोराज़ो की चोटी धरती के केंद्र से एवरेस्ट से लगभग 2 किमी ज़्यादा दूर है।",
        "lines": ["माउंट एवरेस्ट धरती का सबसे ऊँचा पहाड़ है। लेकिन यह अंतरिक्ष के सबसे क़रीब की जगह नहीं है।", "यह ख़िताब इक्वाडोर के ज्वालामुखी चिम्बोराज़ो का है, जो ढाई किलोमीटर से भी ज़्यादा नीचा है।", "राज़ धरती के आकार में है। धरती पूरी गोल नहीं है। यह भूमध्य रेखा के आसपास बाहर की ओर फूली हुई है।", "चिम्बोराज़ो लगभग ठीक भूमध्य रेखा पर, उसी उभार के ऊपर है।", "इसलिए धरती के केंद्र से नापें, तो इसकी चोटी एवरेस्ट की चोटी से लगभग दो किलोमीटर ज़्यादा दूर है।", "आप किस पर चढ़ना पसंद करेंगे?"]},
 "id": {"title": "Everest Bukan Titik Terdekat ke Luar Angkasa", "desc": "Karena Bumi menggembung di khatulistiwa, puncak Chimborazo di Ekuador sekitar 2 km lebih jauh dari pusat Bumi daripada Everest.",
        "lines": ["Gunung Everest adalah gunung tertinggi di Bumi. Tapi bukan titik terdekat ke luar angkasa.", "Gelar itu milik Chimborazo, gunung berapi di Ekuador, yang lebih dari dua setengah kilometer lebih rendah.", "Rahasianya ada pada bentuk Bumi. Bumi bukan bola sempurna. Ia menggembung di sekitar khatulistiwa.", "Chimborazo terletak hampir tepat di khatulistiwa, tepat di atas gembungan itu.", "Jadi jika diukur dari pusat Bumi, puncaknya sekitar dua kilometer lebih jauh daripada puncak Everest.", "Mana yang ingin kamu daki?"]},
 "fr": {"title": "L'Everest n'est pas le point le plus proche de l'espace", "desc": "À cause du renflement équatorial, le sommet du Chimborazo est environ 2 km plus loin du centre de la Terre que celui de l'Everest."},
 "de": {"title": "Der Everest ist nicht der weltraumnächste Punkt", "desc": "Wegen der Äquatorwölbung ist der Gipfel des Chimborazo rund 2 km weiter vom Erdmittelpunkt entfernt als der des Everest."},
 "ar": {"title": "إيفرست ليس أقرب نقطة إلى الفضاء", "desc": "بسبب انتفاخ الأرض عند خط الاستواء، تبعد قمة تشيمبورازو نحو 2 كم أكثر من قمة إيفرست عن مركز الأرض."},
 "ja": {"title": "宇宙に一番近いのはエベレストではない", "desc": "赤道付近の膨らみのため、エクアドルのチンボラソ山頂は地球の中心からエベレストより約2km遠い。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-024-chimborazo-everest", title=META["title"], seed=224, music=[(0, "curious"), (3, "wonder")], emphasis={"Everest", "Chimborazo", "bulges", "equator", "two"})
