"""BRAZIL BORDERS ALMOST EVERY COUNTRY IN SOUTH AMERICA. Atlas of Why (Short).

Facts: Brazil borders 10 countries/territories... specifically every South American country except Chile and Ecuador:
Uruguay, Argentina, Paraguay, Bolivia, Peru, Colombia, Venezuela, Guyana, Suriname, plus French Guiana (France).
Brazil covers ~8.5M km2, about 47% of South America (CIA; Wikipedia 'Borders of Brazil'). Third-most land neighbours
after China and Russia (WorldAtlas).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
NB = {k: (Y, 220) for k in ["URY", "ARG", "PRY", "BOL", "PER", "COL", "VEN", "GUY", "SUR", "FRA"]}
S = [
    ("Brazil borders almost every country in South America. All but two.",
     {"cam": [(-40, -10, 1.0), (-58, -18, 1.9)], "move": 2.0, "hl": dict(NB, BRA=(G, 255)), "text": [("big", "10", 2.0, Y), ("sub", "neighbors", 2.3, None)]}),
    ("Its neighbors go all the way around: from Uruguay and Argentina in the south, to Venezuela and the Guianas in the north.",
     {"cam": (-58, -15, 1.9), "hl": dict(NB, BRA=(G, 255))}),
    ("The only two it doesn't touch are Chile and Ecuador.",
     {"cam": (-68, -18, 2.4), "hl": dict(NB, BRA=(G, 255), CHL=(R, 255), ECU=(R, 255)), "labels": [(-71.0, -30.0, "Chile", 0.6), (-78.5, -1.5, "Ecuador", 1.4)]}),
    ("Why? Brazil is enormous. It covers almost half of the whole continent.",
     {"cam": (-58, -15, 1.9), "hl": {"BRA": (G, 255)}, "text": [("big", "~47%", 1.0, G), ("sub", "of South America", 1.3, None)]}),
    ("Chile and Ecuador are both on the Pacific side, cut off by Peru, Bolivia and the Andes.",
     {"cam": (-70, -15, 2.4), "hl": dict(BRA=(G, 255), CHL=(R, 255), ECU=(R, 255), PER=(Y, 220), BOL=(Y, 220))}),
    ("Which of Brazil's neighbors would you visit first?",
     {"cam": [(-58, -15, 1.9), (-40, -10, 1.0)], "move": 2.0, "hl": dict(NB, BRA=(G, 255)), "text": [("title", "ALL BUT TWO", 0.2, Y)]}),
]
META = {"title": "Brazil Borders Almost Every Country in South America",
        "desc": "Brazil touches every South American country except Chile and Ecuador, plus French Guiana. It covers about 47% of the continent, and the two it misses sit on the Pacific side, beyond Peru, Bolivia and the Andes.",
        "sources": "CIA World Factbook (Brazil); Wikipedia ('Borders of Brazil'); WorldAtlas.",
        "tags": ["brazil", "south america", "borders", "chile", "ecuador", "neighbors"],
        "cover": {"line": 2, "off": 2.2, "text": ["ALL BUT", "TWO COUNTRIES"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Brasil limita con casi todos los países de Sudamérica", "desc": "Brasil limita con todos los países sudamericanos excepto Chile y Ecuador.",
        "lines": ["Brasil limita con casi todos los países de Sudamérica. Con todos menos dos.", "Sus vecinos lo rodean por completo: desde Uruguay y Argentina en el sur hasta Venezuela y las Guayanas en el norte.", "Los únicos dos que no toca son Chile y Ecuador.", "¿Por qué? Brasil es enorme. Ocupa casi la mitad de todo el continente.", "Chile y Ecuador están en el lado del Pacífico, separados por Perú, Bolivia y los Andes.", "¿Qué vecino de Brasil visitarías primero?"]},
 "pt": {"title": "O Brasil faz fronteira com quase todo país da América do Sul", "desc": "O Brasil faz fronteira com todos os países sul-americanos, exceto Chile e Equador.",
        "lines": ["O Brasil faz fronteira com quase todos os países da América do Sul. Com todos, menos dois.", "Seus vizinhos estão em toda a volta: do Uruguai e da Argentina no sul até a Venezuela e as Guianas no norte.", "Os únicos dois que ele não toca são o Chile e o Equador.", "Por quê? O Brasil é enorme. Ele ocupa quase metade do continente inteiro.", "Chile e Equador ficam no lado do Pacífico, separados pelo Peru, pela Bolívia e pelos Andes.", "Qual vizinho do Brasil você visitaria primeiro?"]},
 "hi": {"title": "ब्राज़ील की सीमा लगभग हर दक्षिण अमेरिकी देश से लगती है", "desc": "चिली और इक्वाडोर को छोड़कर ब्राज़ील की सीमा हर दक्षिण अमेरिकी देश से लगती है।",
        "lines": ["ब्राज़ील की सीमा दक्षिण अमेरिका के लगभग हर देश से लगती है। दो को छोड़कर सबसे।", "इसके पड़ोसी चारों ओर हैं: दक्षिण में उरुग्वे और अर्जेंटीना से लेकर उत्तर में वेनेज़ुएला और गियाना तक।", "सिर्फ़ दो देश ऐसे हैं जिन्हें यह नहीं छूता: चिली और इक्वाडोर।", "क्यों? ब्राज़ील बहुत विशाल है। यह पूरे महाद्वीप का लगभग आधा हिस्सा है।", "चिली और इक्वाडोर दोनों प्रशांत की तरफ़ हैं, पेरू, बोलीविया और एंडीज़ के उस पार।", "आप ब्राज़ील के किस पड़ोसी देश में सबसे पहले जाएँगे?"]},
 "id": {"title": "Brasil Berbatasan dengan Hampir Semua Negara Amerika Selatan", "desc": "Brasil berbatasan dengan semua negara Amerika Selatan kecuali Chili dan Ekuador.",
        "lines": ["Brasil berbatasan dengan hampir semua negara di Amerika Selatan. Semuanya kecuali dua.", "Tetangganya ada di sekelilingnya: dari Uruguay dan Argentina di selatan, sampai Venezuela dan Guyana di utara.", "Hanya dua yang tidak disentuhnya: Chili dan Ekuador.", "Kenapa? Brasil sangat besar. Luasnya hampir separuh seluruh benua.", "Chili dan Ekuador sama-sama di sisi Pasifik, terhalang Peru, Bolivia, dan Pegunungan Andes.", "Tetangga Brasil mana yang ingin kamu kunjungi pertama?"]},
 "fr": {"title": "Le Brésil touche presque tous les pays d'Amérique du Sud", "desc": "Le Brésil borde tous les pays sud-américains sauf le Chili et l'Équateur."},
 "de": {"title": "Brasilien grenzt an fast jedes Land Südamerikas", "desc": "Brasilien grenzt an alle südamerikanischen Länder außer Chile und Ecuador."},
 "ar": {"title": "البرازيل تحد كل دول أمريكا الجنوبية تقريبًا", "desc": "تحد البرازيل كل دول أمريكا الجنوبية ما عدا تشيلي والإكوادور."},
 "ja": {"title": "ブラジルは南米のほぼすべての国と接している", "desc": "ブラジルはチリとエクアドルを除く南米のすべての国と国境を接している。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-035-brazil-borders", title=META["title"], seed=235, music=[(0, "curious"), (3, "drive")], emphasis={"Brazil", "Chile", "Ecuador", "half"})
