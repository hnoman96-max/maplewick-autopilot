"""THE BIGGEST DESERT ISN'T THE SAHARA. Atlas of Why (Short).

Facts: a desert is defined by very low precipitation, not heat. Antarctica, ~14.2M km2, receives very little snow or
rain (interior averages ~50 mm water-equivalent a year or less), making it the largest desert on Earth; the Arctic is
second; the Sahara (~9.2M km2) is the largest hot desert (USGS; Britannica; NSF). Antarctica's ice sheet holds about
70% of Earth's fresh water (NSF; Smithsonian), built up over a very long time because snow rarely melts.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
AQ = {"ATA": ("#ffffff", 255)}
SAHARA = [(-17, 21), (-16, 28), (-9, 30.5), (0, 31.5), (10, 31.5), (20, 30.5), (32, 30), (35, 27), (37, 22), (36, 17), (30, 15.5), (20, 15), (10, 15), (0, 15), (-10, 16), (-17, 17)]
S = [
    ("The biggest desert on Earth isn't the Sahara. It's covered in ice.",
     {"cam": [(10, 20, 1.0), (0, -80, 1.3)], "move": 2.4, "hl": AQ, "snow": True, "text": [("title", "THE BIGGEST DESERT", 2.0, B)]}),
    ("A desert isn't about heat. It's about how little rain or snow falls. And Antarctica gets almost none.",
     {"cam": (0, -85, 1.4), "hl": AQ, "snow": True, "text": [("pill", "DESERT = ALMOST NO RAIN", 1.0, O)]}),
    ("Inland, it often gets less precipitation in a year than parts of the Sahara.",
     {"cam": [(0, -85, 1.4), (10, 22, 1.8)], "move": 2.6, "poly": (SAHARA, "#e8b04a", None, False), "hl": AQ}),
    ("At over fourteen million square kilometers, Antarctica is the largest desert on the planet. The Sahara is the biggest hot one.",
     {"cam": (0, -85, 1.4), "hl": AQ, "text": [("big", "14M km\u00b2", 1.6, B), ("sub", "largest desert on Earth", 1.9, None)]}),
    ("And because the little snow that falls almost never melts, its ice has built up to hold about seventy percent of Earth's fresh water.",
     {"cam": (0, -85, 1.4), "hl": AQ, "snow": True, "text": [("big", "~70%", 2.4, B), ("sub", "of Earth's fresh water", 2.7, None)]}),
    ("Did you know the biggest desert was frozen?",
     {"cam": [(0, -85, 1.4), (10, 20, 1.0)], "move": 2.0, "hl": AQ, "text": [("title", "A FROZEN DESERT", 0.2, B)]}),
]
META = {"title": "The Biggest Desert Isn't the Sahara",
        "desc": "Deserts are defined by how little rain or snow falls, not by heat. At over 14 million km², Antarctica is the largest desert on Earth; the Sahara is the biggest hot desert. Its ice holds about 70% of Earth's fresh water.",
        "sources": "USGS ('What is the largest desert?'); Britannica; US National Science Foundation and Smithsonian Ocean Portal (Antarctic ice and fresh water).",
        "tags": ["antarctica", "largest desert", "sahara", "polar desert", "fresh water", "ice sheet"],
        "cover": {"line": 3, "off": 2.4, "text": ["THE BIGGEST", "DESERT IS ICE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El desierto más grande no es el Sahara", "desc": "Los desiertos se definen por la poca lluvia, no por el calor. La Antártida, con más de 14 millones de km², es el mayor desierto del mundo.",
        "lines": ["El desierto más grande de la Tierra no es el Sahara. Está cubierto de hielo.", "Un desierto no tiene que ver con el calor. Tiene que ver con lo poco que llueve o nieva. Y la Antártida casi no recibe nada.", "En el interior, a menudo recibe menos precipitación en un año que partes del Sahara.", "Con más de catorce millones de kilómetros cuadrados, la Antártida es el mayor desierto del planeta. El Sahara es el mayor desierto cálido.", "Y como la poca nieve que cae casi nunca se derrite, su hielo se ha acumulado hasta guardar cerca del setenta por ciento del agua dulce de la Tierra.", "¿Sabías que el desierto más grande estaba congelado?"]},
 "pt": {"title": "O maior deserto não é o Saara", "desc": "Desertos são definidos pela pouca chuva, não pelo calor. A Antártida, com mais de 14 milhões de km², é o maior deserto do mundo.",
        "lines": ["O maior deserto da Terra não é o Saara. Ele é coberto de gelo.", "Um deserto não tem a ver com calor. Tem a ver com o quão pouco chove ou neva. E a Antártida quase não recebe nada.", "No interior, muitas vezes ela recebe menos precipitação em um ano do que partes do Saara.", "Com mais de catorze milhões de quilômetros quadrados, a Antártida é o maior deserto do planeta. O Saara é o maior deserto quente.", "E como a pouca neve que cai quase nunca derrete, o gelo se acumulou até guardar cerca de setenta por cento da água doce da Terra.", "Você sabia que o maior deserto era congelado?"]},
 "hi": {"title": "सबसे बड़ा रेगिस्तान सहारा नहीं है", "desc": "रेगिस्तान गर्मी से नहीं, बहुत कम बारिश से तय होता है। 1.4 करोड़ वर्ग किमी से बड़ा अंटार्कटिका दुनिया का सबसे बड़ा रेगिस्तान है।",
        "lines": ["धरती का सबसे बड़ा रेगिस्तान सहारा नहीं है। वह बर्फ़ से ढका है।", "रेगिस्तान का मतलब गर्मी नहीं है। मतलब है कि कितनी कम बारिश या बर्फ़ गिरती है। और अंटार्कटिका में लगभग कुछ नहीं गिरता।", "अंदरूनी हिस्सों में यहाँ एक साल में अक्सर सहारा के कुछ हिस्सों से भी कम वर्षा होती है।", "एक करोड़ चालीस लाख वर्ग किलोमीटर से ज़्यादा क्षेत्र के साथ अंटार्कटिका धरती का सबसे बड़ा रेगिस्तान है। सहारा सबसे बड़ा गर्म रेगिस्तान है।", "और क्योंकि जो थोड़ी बर्फ़ गिरती है वह लगभग कभी नहीं पिघलती, यहाँ की बर्फ़ में धरती के लगभग सत्तर प्रतिशत मीठे पानी का भंडार जमा हो गया है।", "क्या आप जानते थे कि सबसे बड़ा रेगिस्तान जमा हुआ है?"]},
 "id": {"title": "Gurun Terbesar Bukan Sahara", "desc": "Gurun ditentukan oleh sedikitnya hujan, bukan panas. Antartika, lebih dari 14 juta km², adalah gurun terbesar di Bumi.",
        "lines": ["Gurun terbesar di Bumi bukan Sahara. Gurun itu tertutup es.", "Gurun bukan soal panas. Gurun soal seberapa sedikit hujan atau salju yang turun. Dan Antartika hampir tidak mendapat apa-apa.", "Di pedalamannya, curah hujan setahun sering lebih sedikit daripada sebagian wilayah Sahara.", "Dengan luas lebih dari empat belas juta kilometer persegi, Antartika adalah gurun terbesar di planet ini. Sahara adalah gurun panas terbesar.", "Dan karena salju yang sedikit itu hampir tak pernah mencair, esnya menumpuk hingga menyimpan sekitar tujuh puluh persen air tawar Bumi.", "Tahukah kamu gurun terbesar itu membeku?"]},
 "fr": {"title": "Le plus grand désert n'est pas le Sahara", "desc": "Avec plus de 14 millions de km², l'Antarctique est le plus grand désert du monde ; le Sahara est le plus grand désert chaud."},
 "de": {"title": "Die größte Wüste ist nicht die Sahara", "desc": "Mit über 14 Mio. km² ist die Antarktis die größte Wüste der Welt; die Sahara ist die größte heiße Wüste."},
 "ar": {"title": "أكبر صحراء ليست الصحراء الكبرى", "desc": "بمساحة تتجاوز 14 مليون كم²، القارة القطبية الجنوبية هي أكبر صحراء في العالم، والصحراء الكبرى أكبر صحراء حارة."},
 "ja": {"title": "世界最大の砂漠はサハラではない", "desc": "1400万km²を超える南極大陸こそ世界最大の砂漠。サハラは最大の「暑い」砂漠だ。"}}
CUT = [2]  # keep under ~35 s
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-034-antarctica-desert", title=META["title"], seed=234, music=[(0, "curious"), (3, "wonder")], emphasis={"desert", "Antarctica", "ice", "seventy"})
