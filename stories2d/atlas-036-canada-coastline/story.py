"""CANADA HAS THE LONGEST COASTLINE ON EARTH. Atlas of Why (Short).

Facts: Canada's coastline is the world's longest under every measure: 202,080 km (CIA World Factbook) or 243,042 km
including offshore islands (Statistics Canada); Guinness cites 202,080-243,042 km. Most of it belongs to the Arctic
Archipelago's tens of thousands of islands (~52,000 islands per Statistics Canada). The coastline paradox: the
measured length depends on the ruler, so sources differ. Earth's equatorial circumference ~40,075 km.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
CA = {"CAN": (R, 230)}
S = [
    ("The country with the longest coastline in the world is Canada, and it's not even close.",
     {"cam": [(-60, 40, 1.0), (-95, 62, 1.8)], "move": 2.2, "hl": CA, "text": [("title", "LONGEST COASTLINE", 2.0, Y)]}),
    ("Depending on how you measure, it's somewhere between two hundred and two hundred and forty thousand kilometers.",
     {"cam": (-95, 62, 1.8), "hl": CA, "text": [("big", "200,000+ km", 1.2, Y)]}),
    ("That's enough coastline to wrap around the equator at least five times.",
     {"cam": (-60, 0, 0.9), "lines": [([(lo, 0.0) for lo in range(-180, 181, 10)], Y, 5, 0.4, 2.0)], "text": [("big", "5\u00d7+", 1.4, Y), ("sub", "around the equator", 1.7, None)]}),
    ("Most of it isn't the mainland. It's the Arctic, where Canada has tens of thousands of islands, each with its own shore.",
     {"cam": (-90, 72, 3.0), "hl": CA, "text": [("pill", "TENS OF THOUSANDS OF ISLANDS", 1.6, B)]}),
    ("And the closer you look, the longer it gets. Every bay and inlet adds more. That's why sources disagree on the exact number.",
     {"cam": (-80, 70, 6.0), "hl": CA, "text": [("pill", "THE COASTLINE PARADOX", 1.4, O)]}),
    ("Did you guess Canada?",
     {"cam": [(-90, 70, 2.0), (-60, 40, 1.0)], "move": 2.0, "hl": CA, "text": [("title", "CANADA", 0.2, R)]}),
]
META = {"title": "Canada Has the Longest Coastline on Earth",
        "desc": "Canada's coastline is the longest in the world: about 202,000 km by the CIA's count, or 243,000 km including offshore islands by Statistics Canada, enough to circle the equator at least five times. Most of it is in the Arctic islands.",
        "sources": "CIA World Factbook (coastline 202,080 km); Statistics Canada (243,042 km incl. offshore islands); Guinness World Records.",
        "tags": ["canada", "longest coastline", "arctic archipelago", "coastline paradox", "geography facts"],
        "cover": {"line": 3, "off": 2.2, "text": ["LONGEST COASTLINE", "ON EARTH"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Canadá tiene la costa más larga del mundo", "desc": "La costa de Canadá mide entre unos 202.000 y 243.000 km según el método, la más larga del mundo.",
        "lines": ["El país con la costa más larga del mundo es Canadá, y por mucho.", "Según cómo se mida, tiene entre doscientos y doscientos cuarenta mil kilómetros.", "Es costa suficiente para dar al menos cinco vueltas al ecuador.", "La mayor parte no está en el continente. Está en el Ártico, donde Canadá tiene decenas de miles de islas, cada una con su propia orilla.", "Y cuanto más de cerca miras, más larga se vuelve. Cada bahía y cada entrada suman. Por eso las fuentes no coinciden en la cifra exacta.", "¿Adivinaste que era Canadá?"]},
 "pt": {"title": "O Canadá tem o maior litoral do mundo", "desc": "O litoral do Canadá tem entre cerca de 202.000 e 243.000 km, dependendo do método, o maior do mundo.",
        "lines": ["O país com o maior litoral do mundo é o Canadá, e com folga.", "Dependendo de como se mede, ele tem entre duzentos e duzentos e quarenta mil quilômetros.", "É litoral suficiente para dar pelo menos cinco voltas no equador.", "A maior parte não fica no continente. Fica no Ártico, onde o Canadá tem dezenas de milhares de ilhas, cada uma com sua própria costa.", "E quanto mais de perto você olha, maior ele fica. Cada baía e enseada soma mais. Por isso as fontes discordam do número exato.", "Você adivinhou que era o Canadá?"]},
 "hi": {"title": "कनाडा का समुद्र तट दुनिया में सबसे लंबा है", "desc": "मापने के तरीक़े के हिसाब से कनाडा का समुद्र तट लगभग 2,02,000 से 2,43,000 किमी है, दुनिया में सबसे लंबा।",
        "lines": ["दुनिया में सबसे लंबे समुद्र तट वाला देश कनाडा है, और कोई उसके आसपास भी नहीं।", "नापने के तरीक़े पर निर्भर करते हुए, यह दो लाख से दो लाख चालीस हज़ार किलोमीटर के बीच है।", "यह इतना लंबा है कि भूमध्य रेखा के चारों ओर कम से कम पाँच बार लपेटा जा सके।", "इसका ज़्यादातर हिस्सा मुख्य भूमि पर नहीं है। यह आर्कटिक में है, जहाँ कनाडा के हज़ारों द्वीप हैं, हर एक का अपना किनारा।", "और जितना पास से देखें, यह उतना लंबा होता जाता है। हर खाड़ी और हर मोड़ और जोड़ता है। इसीलिए स्रोत सटीक संख्या पर सहमत नहीं होते।", "क्या आपने कनाडा का अंदाज़ा लगाया था?"]},
 "id": {"title": "Kanada Punya Garis Pantai Terpanjang di Bumi", "desc": "Garis pantai Kanada sekitar 202.000 hingga 243.000 km tergantung metodenya, terpanjang di dunia.",
        "lines": ["Negara dengan garis pantai terpanjang di dunia adalah Kanada, dan jauh di atas yang lain.", "Tergantung cara mengukurnya, panjangnya antara dua ratus sampai dua ratus empat puluh ribu kilometer.", "Itu cukup untuk melilit khatulistiwa setidaknya lima kali.", "Sebagian besar bukan di daratan utama. Itu di Arktik, tempat Kanada punya puluhan ribu pulau, masing-masing dengan pantainya sendiri.", "Dan semakin dekat kamu melihat, semakin panjang jadinya. Setiap teluk dan lekukan menambah panjang. Karena itu sumber-sumber berbeda soal angka pastinya.", "Apakah kamu menebak Kanada?"]},
 "fr": {"title": "Le Canada a le plus long littoral du monde", "desc": "Le littoral canadien mesure entre environ 202 000 et 243 000 km selon la méthode, le plus long du monde."},
 "de": {"title": "Kanada hat die längste Küste der Welt", "desc": "Kanadas Küste misst je nach Methode rund 202.000 bis 243.000 km, die längste der Welt."},
 "ar": {"title": "كندا تملك أطول ساحل في العالم", "desc": "يتراوح طول ساحل كندا بين نحو 202 ألف و243 ألف كم حسب طريقة القياس، وهو الأطول في العالم."},
 "ja": {"title": "世界一長い海岸線を持つ国はカナダ", "desc": "カナダの海岸線は測り方により約20万2000〜24万3000km、世界最長だ。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-036-canada-coastline", title=META["title"], seed=236, music=[(0, "curious"), (3, "wonder")], emphasis={"Canada", "coastline", "equator", "islands"})
