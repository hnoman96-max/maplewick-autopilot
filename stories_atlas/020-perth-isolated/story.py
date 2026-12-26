"""THE LONELIEST BIG CITY ON EARTH? Atlas of Why (Short).

Facts: Greater Perth ~2.3M (ABS 2023); Western Australia ~2.9M (~79% in Greater Perth). Nearest city of 500k+ is
Adelaide, ~2,104 km in a straight line, ~2,600-2,700 km by road across the Nullarbor (id.com.au "Is Perth the most
remote city in the world?"); the title is contested (Honolulu, Auckland by other thresholds). Perth-Denpasar (Bali)
~2,600 km vs Perth-Sydney ~3,290 km. Perth lies on the Swan River with a Mediterranean climate; inland WA is largely
arid.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
AU = {"AUS": ("#e3b26a", 255)}
PER, ADL, SYD, DPS = (115.86, -31.95), (138.6, -34.93), (151.21, -33.87), (115.22, -8.65)
S = [
    ("Perth may be the loneliest big city on Earth.",
     {"cam": [(130, -25, 1.2), (118, -30, 3.0)], "move": 2.0, "hl": AU, "dots": [(*PER, O, 1.6)], "labels": [(115.86, -29.6, "Perth", 1.8)]}),
    ("It sits on the far west coast of Australia, and more than two million people live there.",
     {"cam": (116.5, -31.5, 9.0), "hl": AU, "night": True, "cities": [("AUS", 1000000, 1)], "text": [("big", "2M+", 1.4, Y), ("sub", "people", 1.7, None)]}),
    ("The nearest city of more than half a million people is Adelaide, over two thousand kilometers away.",
     {"cam": (127, -32, 3.4), "hl": AU, "dots": [(*PER, O, 0.0), (*ADL, B, 1.0)], "lines": [([PER, ADL], Y, 6, 1.2, 1.6)],
      "labels": [(115.86, -29.6, "Perth", 0.0), (138.6, -32.6, "Adelaide", 1.2)], "text": [("big", "2,100+ km", 2.6, Y)]}),
    ("By road, that's a drive of more than two and a half thousand kilometers, much of it across the empty Nullarbor Plain.",
     {"cam": (127, -31, 4.0), "hl": AU, "labels": [(128.5, -30.2, "Nullarbor Plain", 1.4)], "text": [("big", "2,600+ km", 0.4, O), ("sub", "by road", 0.7, None)]}),
    ("In fact, Perth is closer to Bali, in Indonesia, than it is to Sydney.",
     {"cam": [(127, -31, 2.0), (130, -20, 1.8)], "move": 1.8, "hl": dict(AU, IDN=("#7bd88f", 255)),
      "dots": [(*PER, O, 0.0), (*DPS, "#7bd88f", 1.0), (*SYD, B, 2.0)], "lines": [([PER, DPS], "#7bd88f", 6, 1.0, 1.0), ([PER, SYD], B, 6, 2.0, 1.4)],
      "labels": [(115.2, -6.3, "Bali", 1.2), (151.2, -31.6, "Sydney", 2.2)]}),
    ("Why so isolated? Most of Western Australia is dry desert. Good rain and farmland hug the coast.",
     {"cam": (121, -26, 3.4), "hl": {"AUS": ("#c9a26a", 255)}, "text": [("pill", "DESERT INTERIOR", 0.4, O)]}),
    ("So Perth grew up alone, on a river, on one of the few stretches of coast with a mild climate.",
     {"cam": (116, -32, 12.0), "hl": AU, "dots": [(*PER, O, 0.0)], "labels": [(115.86, -31.0, "Perth, on the Swan River", 0.4)]}),
    ("Today, nearly eight in ten Western Australians live in Greater Perth.",
     {"cam": (121, -26, 3.0), "hl": AU, "dots": [(*PER, O, 0.0)], "text": [("big", "~8 in 10", 0.4, Y), ("sub", "W. Australians live in Perth", 0.7, None)]}),
    ("Could you live this far from everyone else?",
     {"cam": [(118, -30, 3.0), (130, -25, 1.2)], "move": 2.0, "hl": AU, "dots": [(*PER, O, 0.0)], "text": [("title", "TOO FAR?", 0.2, O)]}),
]
META = {"title": "Perth: The Loneliest Big City on Earth?",
        "desc": "Perth, home to more than 2 million people, is more than 2,100 km from Adelaide, the nearest city of over half a million, and 2,600+ km by road across the Nullarbor. It's even closer to Bali than to Sydney. Whether it's THE most isolated depends on how you count.",
        "sources": "id.com.au, 'Is Perth the most remote city in the world?'; Australian Bureau of Statistics (population); great-circle distances computed from city coordinates.",
        "tags": ["perth", "western australia", "most isolated city", "adelaide", "nullarbor", "bali"],
        "cover": {"line": 2, "off": 3.2, "text": ["2,100+ KM", "TO THE NEXT BIG CITY"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Perth: ¿la gran ciudad más solitaria del mundo?", "desc": "Perth, con más de 2 millones de habitantes, está a unos 2.100 km de Adelaida, la ciudad grande más cercana, y está más cerca de Bali que de Sídney.",
        "lines": ["Perth podría ser la gran ciudad más solitaria de la Tierra.", "Está en la lejana costa oeste de Australia, y allí viven más de dos millones de personas.", "La ciudad más cercana con más de medio millón de habitantes es Adelaida, a más de dos mil kilómetros.", "Por carretera, es un viaje de más de dos mil quinientos kilómetros, gran parte cruzando la vacía llanura de Nullarbor.", "De hecho, Perth está más cerca de Bali, en Indonesia, que de Sídney.", "¿Por qué tan aislada? La mayor parte de Australia Occidental es desierto seco. La lluvia y las tierras de cultivo se pegan a la costa.", "Así que Perth creció sola, junto a un río, en uno de los pocos tramos de costa con clima templado.", "Hoy, casi ocho de cada diez habitantes de Australia Occidental viven en el Gran Perth.", "¿Podrías vivir tan lejos de todos los demás?"]},
 "pt": {"title": "Perth: a cidade grande mais solitária do mundo?", "desc": "Perth, com mais de 2 milhões de habitantes, fica a cerca de 2.100 km de Adelaide, a cidade grande mais próxima, e está mais perto de Bali do que de Sydney.",
        "lines": ["Perth talvez seja a cidade grande mais solitária da Terra.", "Ela fica no extremo oeste da Austrália, e mais de dois milhões de pessoas moram lá.", "A cidade mais próxima com mais de meio milhão de habitantes é Adelaide, a mais de dois mil quilômetros.", "Pela estrada, é uma viagem de mais de dois mil e quinhentos quilômetros, boa parte pela vazia Planície de Nullarbor.", "Na verdade, Perth fica mais perto de Bali, na Indonésia, do que de Sydney.", "Por que tão isolada? A maior parte da Austrália Ocidental é deserto seco. A chuva e as terras férteis ficam junto ao litoral.", "Então Perth cresceu sozinha, à beira de um rio, num dos poucos trechos de costa com clima ameno.", "Hoje, quase oito em cada dez moradores da Austrália Ocidental vivem na Grande Perth.", "Você conseguiria viver tão longe de todo mundo?"]},
 "hi": {"title": "पर्थ: धरती का सबसे अकेला बड़ा शहर?", "desc": "20 लाख से ज़्यादा आबादी वाला पर्थ सबसे नज़दीकी बड़े शहर एडिलेड से लगभग 2,100 किमी दूर है, और सिडनी से ज़्यादा बाली के पास है।",
        "lines": ["पर्थ शायद धरती का सबसे अकेला बड़ा शहर है।", "यह ऑस्ट्रेलिया के सुदूर पश्चिमी तट पर है, और यहाँ बीस लाख से ज़्यादा लोग रहते हैं।", "पाँच लाख से ज़्यादा आबादी वाला सबसे नज़दीकी शहर एडिलेड है, जो दो हज़ार किलोमीटर से भी ज़्यादा दूर है।", "सड़क से यह ढाई हज़ार किलोमीटर से ज़्यादा का सफ़र है, जिसका बड़ा हिस्सा सुनसान नलारबोर मैदान से गुज़रता है।", "असल में पर्थ, सिडनी के मुक़ाबले इंडोनेशिया के बाली के ज़्यादा पास है।", "यह इतना अलग-थलग क्यों है? पश्चिमी ऑस्ट्रेलिया का ज़्यादातर हिस्सा सूखा रेगिस्तान है। अच्छी बारिश और खेती की ज़मीन तट के पास ही है।", "इसलिए पर्थ अकेले ही बढ़ा, एक नदी के किनारे, तट के उन गिने-चुने हिस्सों में से एक पर जहाँ मौसम सुहाना है।", "आज पश्चिमी ऑस्ट्रेलिया के लगभग दस में से आठ लोग ग्रेटर पर्थ में रहते हैं।", "क्या आप सबसे इतनी दूर रह सकते हैं?"]},
 "id": {"title": "Perth: Kota Besar Paling Terpencil di Bumi?", "desc": "Perth, berpenduduk lebih dari 2 juta, berjarak sekitar 2.100 km dari Adelaide, kota besar terdekat, dan lebih dekat ke Bali daripada ke Sydney.",
        "lines": ["Perth mungkin kota besar paling kesepian di Bumi.", "Kota ini ada di ujung pantai barat Australia, dan lebih dari dua juta orang tinggal di sana.", "Kota terdekat dengan lebih dari setengah juta penduduk adalah Adelaide, lebih dari dua ribu kilometer jauhnya.", "Lewat jalan darat, itu perjalanan lebih dari dua ribu lima ratus kilometer, sebagian besar melintasi Dataran Nullarbor yang kosong.", "Bahkan, Perth lebih dekat ke Bali, di Indonesia, daripada ke Sydney.", "Kenapa begitu terpencil? Sebagian besar Australia Barat adalah gurun kering. Hujan dan lahan subur hanya ada di dekat pantai.", "Jadi Perth tumbuh sendirian, di tepi sungai, di salah satu dari sedikit pantai yang beriklim sejuk.", "Kini, hampir delapan dari sepuluh warga Australia Barat tinggal di Perth Raya.", "Bisakah kamu tinggal sejauh ini dari orang lain?"]},
 "fr": {"title": "Perth : la grande ville la plus isolée du monde ?", "desc": "Perth (plus de 2 millions d'habitants) est à environ 2 100 km d'Adélaïde et plus proche de Bali que de Sydney."},
 "de": {"title": "Perth: die einsamste Großstadt der Welt?", "desc": "Perth (über 2 Millionen Einwohner) liegt rund 2.100 km von Adelaide entfernt und näher an Bali als an Sydney."},
 "ar": {"title": "بيرث: أكثر مدينة كبيرة عزلة في العالم؟", "desc": "تبعد بيرث (أكثر من مليوني نسمة) نحو 2100 كم عن أديلايد، وهي أقرب إلى بالي منها إلى سيدني."},
 "ja": {"title": "パース：世界で最も孤立した大都市？", "desc": "人口200万人超のパースは最寄りの大都市アデレードから約2100km。シドニーよりバリ島の方が近い。"}}
CUT = [3, 6]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-020-perth-isolated", title=META["title"], seed=220,
      music=[(0, "curious"), (5, "somber"), (7, "wonder")], emphasis={"Perth", "Adelaide", "Bali", "Sydney", "desert"})
