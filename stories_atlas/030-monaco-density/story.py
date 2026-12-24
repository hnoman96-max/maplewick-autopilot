"""THE MOST CROWDED COUNTRY ON EARTH. Atlas of Why (Short).

Facts: Monaco, ~2 km2 (2.02-2.08 km2 by source), population ~38,000; density ~18,600 people per km2 (corrected 2026-12-24: the earlier 26,000 did not match population / area), the highest of
any country (UN/Worldometer; Statista 2024). Surrounded on land by France; on the Mediterranean. About a quarter of
its land has been reclaimed from the sea (e.g. Fontvieille, Le Portier extension completed 2024 - Wikipedia 'Monaco').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
MC = (7.42, 43.74)
S = [
    ("This is the most crowded country on Earth.",
     {"cam": [(10, 45, 1.6), (7.42, 43.74, 60.0)], "move": 2.4, "hl": {"FRA": ("#e9dcc0", 255), "MCO": (O, 255)}, "dots": [(*MC, O, 1.8)], "labels": [(7.42, 43.95, "Monaco", 2.0)]}),
    ("It's Monaco, squeezed between France and the Mediterranean. The whole country is only about two square kilometers.",
     {"cam": (7.42, 43.74, 90.0), "hl": {"FRA": (B, 200), "MCO": (O, 255)}, "dots": [(*MC, O, 0.0)], "text": [("big", "~2 km\u00b2", 1.6, Y)]}),
    ("Around thirty-eight thousand people live there. That's more than eighteen thousand people for every square kilometer.",
     {"cam": (7.42, 43.74, 90.0), "hl": {"FRA": (B, 200), "MCO": (O, 255)}, "dots": [(*MC, O, 0.0)], "night": True, "text": [("big", "18,000+", 1.6, Y), ("sub", "people per km\u00b2", 1.9, None)]}),
    ("With no room left to grow outward, Monaco builds upward, and even outward into the sea, on land reclaimed from the water.",
     {"cam": (7.42, 43.74, 120.0), "hl": {"FRA": (B, 200), "MCO": (O, 255)}, "dots": [(*MC, O, 0.0)], "text": [("pill", "BUILT ON THE SEA", 1.6, B)]}),
    ("About a quarter of the country today stands on land that used to be sea.",
     {"cam": (7.42, 43.74, 120.0), "hl": {"MCO": (O, 255)}, "dots": [(*MC, O, 0.0)], "text": [("big", "~1/4", 0.6, B), ("sub", "reclaimed from the sea", 0.9, None)]}),
    ("Could you live somewhere this packed?",
     {"cam": [(7.42, 43.74, 30.0), (10, 45, 1.6)], "move": 2.0, "hl": {"MCO": (O, 255)}, "dots": [(*MC, O, 0.0)], "text": [("title", "TOO CROWDED?", 0.2, Y)]}),
]
META = {"title": "The Most Crowded Country on Earth",
        "desc": "Monaco is about 2 km², squeezed between France and the Mediterranean, with roughly 38,000 people: more than 18,000 per square kilometer, the highest density of any country. With nowhere to expand, it builds up, and out into the sea.",
        "sources": "UN population estimates via Worldometer; Statista (2024 density ranking); Wikipedia ('Monaco', land reclamation).",
        "tags": ["monaco", "most densely populated", "population density", "microstates", "france", "mediterranean"],
        "cover": {"line": 2, "off": 2.4, "text": ["18,000+ PEOPLE", "PER KM\u00b2"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El país más abarrotado de la Tierra", "desc": "Mónaco mide unos 2 km² y tiene unas 38.000 personas: más de 18.000 por kilómetro cuadrado, la mayor densidad del mundo.",
        "lines": ["Este es el país más abarrotado de la Tierra.", "Es Mónaco, encajado entre Francia y el Mediterráneo. Todo el país mide solo unos dos kilómetros cuadrados.", "Allí viven unas treinta y ocho mil personas. Eso son más de dieciocho mil personas por cada kilómetro cuadrado.", "Sin espacio para crecer hacia los lados, Mónaco construye hacia arriba, e incluso hacia el mar, sobre tierra ganada al agua.", "Cerca de una cuarta parte del país está hoy sobre terreno que antes era mar.", "¿Podrías vivir en un lugar tan lleno?"]},
 "pt": {"title": "O país mais lotado da Terra", "desc": "Mônaco tem cerca de 2 km² e uns 38 mil habitantes: mais de 18 mil por quilômetro quadrado, a maior densidade do mundo.",
        "lines": ["Este é o país mais lotado da Terra.", "É Mônaco, espremido entre a França e o Mediterrâneo. O país inteiro tem só cerca de dois quilômetros quadrados.", "Cerca de trinta e oito mil pessoas moram lá. São mais de dezoito mil pessoas por quilômetro quadrado.", "Sem espaço para crescer para os lados, Mônaco cresce para cima, e até para dentro do mar, em terra conquistada à água.", "Cerca de um quarto do país hoje está em terra que antes era mar.", "Você conseguiria morar num lugar tão cheio?"]},
 "hi": {"title": "धरती का सबसे भीड़-भाड़ वाला देश", "desc": "मोनाको लगभग 2 वर्ग किमी का है और यहाँ लगभग 38,000 लोग रहते हैं: 18,000 से ज़्यादा प्रति वर्ग किमी, दुनिया में सबसे ज़्यादा।",
        "lines": ["यह धरती का सबसे भीड़-भाड़ वाला देश है।", "यह है मोनाको, फ़्रांस और भूमध्य सागर के बीच दबा हुआ। पूरा देश सिर्फ़ लगभग दो वर्ग किलोमीटर का है।", "यहाँ लगभग अड़तीस हज़ार लोग रहते हैं। यानी हर वर्ग किलोमीटर में अठारह हज़ार से ज़्यादा लोग।", "बाहर फैलने की जगह न होने से मोनाको ऊपर की ओर बनता है, और समुद्र से निकाली गई ज़मीन पर समुद्र की ओर भी।", "आज देश का लगभग एक चौथाई हिस्सा उस ज़मीन पर है जो पहले समुद्र थी।", "क्या आप इतनी भीड़ वाली जगह में रह सकते हैं?"]},
 "id": {"title": "Negara Paling Padat di Bumi", "desc": "Monako luasnya sekitar 2 km² dengan sekitar 38.000 penduduk: lebih dari 18.000 orang per kilometer persegi, terpadat di dunia.",
        "lines": ["Inilah negara paling padat di Bumi.", "Itu Monako, terjepit di antara Prancis dan Laut Tengah. Seluruh negara hanya sekitar dua kilometer persegi.", "Sekitar tiga puluh delapan ribu orang tinggal di sana. Itu lebih dari delapan belas ribu orang per kilometer persegi.", "Tanpa ruang untuk melebar, Monako membangun ke atas, bahkan ke arah laut, di atas lahan reklamasi.", "Sekitar seperempat negara itu kini berdiri di atas tanah yang dulunya laut.", "Bisakah kamu tinggal di tempat sepadat ini?"]},
 "fr": {"title": "Le pays le plus densément peuplé du monde", "desc": "Monaco fait environ 2 km² pour quelque 38 000 habitants : plus de 18 000 par km², record mondial."},
 "de": {"title": "Das am dichtesten besiedelte Land der Welt", "desc": "Monaco ist rund 2 km² groß und hat etwa 38.000 Einwohner: über 18.000 pro km², Weltrekord."},
 "ar": {"title": "أكثر دولة ازدحامًا على الأرض", "desc": "مساحة موناكو نحو 2 كم² ويسكنها نحو 38 ألف شخص: أكثر من 18 ألفًا لكل كيلومتر مربع."},
 "ja": {"title": "世界で最も人口密度の高い国", "desc": "モナコの面積は約2km²、人口約3万8000人。1km²あたり1万8000人以上で世界一。"}}
NARRATOR = "eric"
setup(globals(), slug="atlas-030-monaco-density", title=META["title"], seed=230, music=[(0, "curious"), (3, "drive")], emphasis={"Monaco", "crowded", "sea", "eighteen"})
