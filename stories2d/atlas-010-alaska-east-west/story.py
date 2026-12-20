"""ALASKA IS THE WESTERNMOST AND THE EASTERNMOST US STATE. Atlas of Why (Short).

Facts: the Aleutian Islands cross the 180th meridian. By longitude, the easternmost point of the US is Semisopochnoi
Island (Pochnoi Point, ~179.77 E) and the westernmost is Amatignak Island (~179.15 W); ~71 mi (~114 km) apart
(Mental Floss; WorldAtlas; Wikipedia "Extreme points of the United States", "Semisopochnoi Island").
Northernmost point: Point Barrow, Alaska. Southernmost: Ka Lae, Hawaii (Wikipedia, extreme points of the US).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
US = {"USA": (B, 220)}
M180 = ([(180.0, 40.0), (180.0, 62.0), (-179.99, 62.0), (-179.99, 40.0)], Y, None, True)
SEMI, AMAT = (179.77, 51.96), (-179.15, 51.27)
S = [
    ("The westernmost state in the US is Alaska. And so is the easternmost.",
     {"cam": [(-100, 40, 1.0), (-155, 58, 2.2)], "move": 2.4, "hl": US, "text": [("title", "WEST AND EAST?", 2.6, Y)]}),
    ("Alaska's Aleutian Islands stretch so far west that they cross the 180th meridian, the line halfway around the world from Greenwich.",
     {"cam": [(-160, 56, 3.0), (-178, 52, 7.0)], "move": 3.0, "hl": US, "poly": M180, "labels": [(-178.5, 54.8, "180\u00b0", 3.4)]}),
    ("Cross that line, and you're technically in the Eastern Hemisphere.",
     {"cam": (180, 52, 9.0), "hl": US, "poly": M180, "text": [("pill", "WEST | EAST", 0.4, Y)]}),
    ("So one Alaskan island, Semisopochnoi, is the easternmost point of the United States, by longitude.",
     {"cam": (179.8, 52.0, 26.0), "hl": US, "dots": [(*SEMI, R, 0.3)], "labels": [(179.77, 52.25, "Semisopochnoi", 0.6)],
      "text": [("pill", "EASTERNMOST", 1.8, R)]}),
    ("And just across the line, Amatignak Island is the westernmost.",
     {"cam": (-179.2, 51.4, 26.0), "hl": US, "dots": [(*AMAT, B, 0.3)], "labels": [(-179.15, 51.05, "Amatignak", 0.6)],
      "text": [("pill", "WESTERNMOST", 1.4, B)]}),
    ("The two extremes are only a little over a hundred kilometers apart.",
     {"cam": (180, 51.6, 18.0), "hl": US, "poly": M180, "dots": [(*SEMI, R, 0.2), (*AMAT, B, 0.5)], "text": [("big", "~114 km", 0.4, Y), ("sub", "east to west", 0.7, None)]}),
    ("Alaska also has the northernmost point in the country. So it holds three of America's four extreme points.",
     {"cam": [(180, 51.6, 6.0), (-156.8, 71.0, 4.0)], "move": 2.2, "hl": US, "labels": [(-156.8, 71.39, "Point Barrow", 2.4)],
      "text": [("big", "3 of 4", 2.6, Y)]}),
    ("The only one it's missing is south. That one belongs to Hawaii.",
     {"cam": [(-156.8, 71.0, 4.0), (-157, 20.5, 9.0)], "move": 2.0, "hl": US, "labels": [(-155.68, 18.91, "Ka Lae", 0.6)]}),
    ("Did you know America's east is in the west?",
     {"cam": [(-157, 20.5, 9.0), (-150, 45, 1.0)], "move": 2.2, "hl": US, "text": [("title", "EAST IS WEST", 0.2, Y)]}),
]
META = {"title": "Alaska Is America's Westernmost AND Easternmost State",
        "desc": "Alaska's Aleutian Islands cross the 180th meridian, so by longitude the US's easternmost point (Semisopochnoi Island) and westernmost point (Amatignak Island) are both in Alaska, about 114 km apart. Alaska also has the northernmost point.",
        "sources": "Wikipedia, 'Extreme points of the United States' and 'Semisopochnoi Island'; Mental Floss; WorldAtlas.",
        "tags": ["alaska", "aleutian islands", "180th meridian", "easternmost point", "westernmost point", "usa"],
        "cover": {"line": 6, "off": 2.2, "text": ["EASTERNMOST", "AND WESTERNMOST"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Alaska es el estado más occidental Y más oriental de EE. UU.", "desc": "Las islas Aleutianas cruzan el meridiano 180: los puntos más al este y al oeste de EE. UU. están en Alaska.",
        "lines": ["El estado más occidental de Estados Unidos es Alaska. Y el más oriental también.", "Las islas Aleutianas de Alaska llegan tan al oeste que cruzan el meridiano 180, la línea opuesta a Greenwich.", "Al cruzar esa línea, técnicamente estás en el hemisferio oriental.", "Así que una isla de Alaska, Semisopochnoi, es el punto más oriental de Estados Unidos, por longitud.", "Y justo al otro lado de la línea, la isla Amatignak es el más occidental.", "Los dos extremos están a poco más de cien kilómetros.", "Alaska también tiene el punto más al norte del país. Así que tiene tres de los cuatro extremos de Estados Unidos.", "El único que le falta es el sur. Ese le pertenece a Hawái.", "¿Sabías que el este de Estados Unidos está en el oeste?"]},
 "pt": {"title": "O Alasca é o estado mais a oeste E mais a leste dos EUA", "desc": "As Ilhas Aleutas cruzam o meridiano 180: os pontos extremos leste e oeste dos EUA ficam no Alasca.",
        "lines": ["O estado mais a oeste dos Estados Unidos é o Alasca. E o mais a leste também.", "As Ilhas Aleutas, no Alasca, vão tão a oeste que cruzam o meridiano 180, a linha do lado oposto de Greenwich.", "Atravesse essa linha e você está, tecnicamente, no Hemisfério Oriental.", "Então uma ilha do Alasca, Semisopochnoi, é o ponto mais a leste dos Estados Unidos, pela longitude.", "E logo do outro lado da linha, a Ilha Amatignak é o ponto mais a oeste.", "Os dois extremos ficam a pouco mais de cem quilômetros um do outro.", "O Alasca também tem o ponto mais ao norte do país. Ou seja, tem três dos quatro extremos dos Estados Unidos.", "O único que falta é o sul. Esse pertence ao Havaí.", "Você sabia que o leste dos Estados Unidos fica no oeste?"]},
 "hi": {"title": "अलास्का अमेरिका का सबसे पश्चिमी और सबसे पूर्वी राज्य है", "desc": "अल्यूशियन द्वीप 180वीं देशांतर रेखा पार करते हैं, इसलिए अमेरिका के सबसे पूर्वी और सबसे पश्चिमी बिंदु दोनों अलास्का में हैं।",
        "lines": ["अमेरिका का सबसे पश्चिमी राज्य अलास्का है। और सबसे पूर्वी भी।", "अलास्का के अल्यूशियन द्वीप इतने पश्चिम तक जाते हैं कि वे 180वीं देशांतर रेखा पार कर जाते हैं, जो ग्रीनविच से आधी दुनिया दूर है।", "उस रेखा को पार करते ही आप तकनीकी रूप से पूर्वी गोलार्ध में होते हैं।", "इसलिए अलास्का का एक द्वीप, सेमीसोपोचनोई, देशांतर के हिसाब से अमेरिका का सबसे पूर्वी बिंदु है।", "और रेखा के ठीक उस पार, अमाटिग्नाक द्वीप सबसे पश्चिमी बिंदु है।", "ये दोनों छोर बस सौ किलोमीटर से थोड़ा ज़्यादा दूर हैं।", "देश का सबसे उत्तरी बिंदु भी अलास्का में है। यानी अमेरिका के चार में से तीन छोर अलास्का के पास हैं।", "बस दक्षिण वाला छोर नहीं है। वह हवाई का है।", "क्या आप जानते थे कि अमेरिका का पूर्व पश्चिम में है?"]},
 "id": {"title": "Alaska Adalah Negara Bagian Paling Barat DAN Paling Timur AS", "desc": "Kepulauan Aleut melintasi meridian 180, sehingga titik paling timur dan paling barat AS sama-sama ada di Alaska.",
        "lines": ["Negara bagian paling barat di Amerika Serikat adalah Alaska. Begitu juga yang paling timur.", "Kepulauan Aleut di Alaska membentang begitu jauh ke barat hingga melintasi meridian 180, garis di sisi berlawanan dari Greenwich.", "Lewati garis itu, dan secara teknis kamu berada di Belahan Bumi Timur.", "Jadi satu pulau di Alaska, Semisopochnoi, adalah titik paling timur Amerika Serikat, menurut garis bujur.", "Dan tepat di seberang garis, Pulau Amatignak adalah titik paling barat.", "Kedua titik ekstrem itu hanya berjarak sedikit lebih dari seratus kilometer.", "Alaska juga punya titik paling utara negara itu. Jadi Alaska memegang tiga dari empat titik ekstrem Amerika.", "Satu-satunya yang tidak ada adalah selatan. Yang itu milik Hawaii.", "Tahukah kamu bahwa timurnya Amerika ada di barat?"]},
 "fr": {"title": "L'Alaska est l'État le plus à l'ouest ET le plus à l'est des États-Unis", "desc": "Les îles Aléoutiennes franchissent le 180e méridien : les points extrêmes est et ouest des États-Unis sont tous deux en Alaska."},
 "de": {"title": "Alaska ist der westlichste UND östlichste US-Bundesstaat", "desc": "Die Aleuten überqueren den 180. Längengrad: Der östlichste und der westlichste Punkt der USA liegen beide in Alaska."},
 "ar": {"title": "ألاسكا أقصى ولاية أمريكية غربًا وشرقًا معًا", "desc": "تعبر جزر ألوشيان خط الطول 180، لذا تقع أقصى نقطة شرقية وأقصى نقطة غربية في الولايات المتحدة كلتاهما في ألاسكا."},
 "ja": {"title": "アラスカはアメリカ最西端であり最東端でもある", "desc": "アリューシャン列島は180度経線をまたぐため、経度で見たアメリカの最東端と最西端はどちらもアラスカにある。"}}
CUT = [5, 6, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-010-alaska-east-west", title=META["title"], seed=210,
      music=[(0, "curious"), (6, "wonder")], emphasis={"westernmost", "easternmost", "180th", "three", "Hawaii"})
