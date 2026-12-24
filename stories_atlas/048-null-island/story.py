"""NULL ISLAND: THE PLACE THAT DOESN'T EXIST. Atlas of Why (Short).

Facts: the point 0 N 0 E, where the equator meets the prime meridian, is open ocean in the Gulf of Guinea, about
600 km south of Ghana; mapping software sends records with missing coordinates there, so mapmakers jokingly call it
'Null Island'; the PIRATA buoy 'Soul' (Station 13010) was moored there until it was relocated to 0N 3W in March 2021 (Wikipedia
'Null Island'; NOAA PIRATA).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
NULL = (0.0, 0.0)
EQ = [(-30 + 1.0 * i, 0.0) for i in range(61)]
PM = [(0.0, -30 + 1.0 * i) for i in range(61)]
S = [
    ("Millions of things on digital maps are in the same impossible place. Null Island.",
     {"cam": [(10, 20, 0.9), (0, 0, 2.2)], "move": 2.2, "dots": [(*NULL, O, 2.0)], "labels": [(0.0, 1.6, "Null Island", 2.2)]}),
    ("It's zero degrees latitude, zero degrees longitude. Where the equator meets the prime meridian.",
     {"cam": (0, 2, 2.4), "dots": [(*NULL, O, 0.0)], "lines": [(EQ, R, 5, 0.4, 1.6), (PM, B, 5, 2.4, 1.6)], "text": [("big", "0\u00b0, 0\u00b0", 4.0, Y)]}),
    ("But there's no island. It's open ocean in the Gulf of Guinea, about six hundred kilometers off the coast of Ghana.",
     {"cam": (0, 3, 3.0), "hl": {"GHA": (G, 255)}, "dots": [(*NULL, O, 0.0)], "lines": [(EQ, R, 5, 0.0, 0.01), (PM, B, 5, 0.0, 0.01)], "labels": [(-1.0, 8.0, "Ghana", 1.6)]}),
    ("When software can't find a location, it often fills in zero, zero. So lost data piles up right here.",
     {"cam": (0, 0, 4.0), "dots": [(*NULL, O, 0.0), (0.3, 0.2, Y, 1.0), (-0.2, 0.3, Y, 1.4), (0.1, -0.3, Y, 1.8), (-0.3, -0.1, Y, 2.2)], "text": [("pill", "LOST DATA LANDS HERE", 2.6, O)]}),
    ("For years, the only thing there was a weather buoy. In 2021, even that was moved away.",
     {"cam": (0, 0, 5.0), "dots": [(*NULL, B, 0.0)], "text": [("pill", "EVEN THE BUOY LEFT", 1.0, B)]}),
    ("Have you ever been sent to Null Island by a map?",
     {"cam": [(0, 0, 2.2), (10, 20, 0.9)], "move": 2.0, "dots": [(*NULL, O, 0.0)], "text": [("title", "NULL ISLAND", 0.2, Y)]}),
]
META = {"title": "Null Island: The Island That Doesn't Exist",
        "desc": "0 degrees latitude, 0 degrees longitude is open ocean in the Gulf of Guinea, about 600 km off Ghana. Software that can't find a location often fills in 0,0, so lost data piles up there, and mapmakers call it Null Island. For years the only thing there was a weather buoy, until it was moved in 2021.",
        "sources": "Wikipedia ('Null Island'); NOAA PIRATA buoy array.",
        "tags": ["null island", "0 0 coordinates", "equator", "prime meridian", "gis", "maps", "geography"],
        "cover": {"line": 1, "off": 4.4, "text": ["THIS ISLAND", "DOESN'T EXIST"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Isla Nula: la isla que no existe", "desc": "En 0° de latitud y 0° de longitud solo hay océano, pero los mapas digitales lo llaman Isla Nula.",
        "lines": ["Millones de cosas en los mapas digitales están en el mismo lugar imposible. La Isla Nula.", "Es cero grados de latitud y cero grados de longitud. Donde el ecuador se cruza con el meridiano de Greenwich.", "Pero no hay ninguna isla. Es océano abierto en el golfo de Guinea, a unos seiscientos kilómetros de la costa de Ghana.", "Cuando un programa no encuentra una ubicación, a menudo pone cero, cero. Así que los datos perdidos se amontonan justo aquí.", "Durante años, lo único que había allí era una boya meteorológica. En 2021, hasta eso se lo llevaron.", "¿Algún mapa te ha mandado alguna vez a la Isla Nula?"]},
 "pt": {"title": "Ilha Nula: a ilha que não existe", "desc": "Em 0° de latitude e 0° de longitude só há oceano, mas os mapas digitais chamam de Ilha Nula.",
        "lines": ["Milhões de coisas nos mapas digitais estão no mesmo lugar impossível. A Ilha Nula.", "É zero grau de latitude, zero grau de longitude. Onde a linha do Equador encontra o meridiano de Greenwich.", "Mas não existe ilha nenhuma. É oceano aberto no Golfo da Guiné, a cerca de seiscentos quilômetros da costa de Gana.", "Quando um programa não acha uma localização, muitas vezes ele preenche zero, zero. Então dados perdidos se acumulam bem aqui.", "Por anos, a única coisa ali era uma boia meteorológica. Em 2021, até ela foi retirada de lá.", "Algum mapa já mandou você para a Ilha Nula?"]},
 "hi": {"title": "नल आइलैंड: वह द्वीप जो है ही नहीं", "desc": "0° अक्षांश और 0° देशांतर पर सिर्फ़ समुद्र है, पर डिजिटल नक्शे इसे नल आइलैंड कहते हैं।",
        "lines": ["डिजिटल नक्शों पर लाखों चीज़ें एक ही असंभव जगह पर हैं। नल आइलैंड।", "यह शून्य डिग्री अक्षांश और शून्य डिग्री देशांतर है। जहाँ भूमध्य रेखा प्रधान मध्याह्न रेखा से मिलती है।", "लेकिन वहाँ कोई द्वीप नहीं है। यह गिनी की खाड़ी में खुला समुद्र है, घाना के तट से लगभग छह सौ किलोमीटर दूर।", "जब किसी सॉफ़्टवेयर को जगह नहीं मिलती, तो वह अक्सर शून्य, शून्य भर देता है। इसलिए खोया हुआ डेटा यहीं जमा हो जाता है।", "सालों तक वहाँ बस एक मौसम बॉय था। दो हज़ार इक्कीस में उसे भी वहाँ से हटा दिया गया।", "क्या किसी नक्शे ने आपको कभी नल आइलैंड भेजा है?"]},
 "id": {"title": "Null Island: Pulau yang Tidak Ada", "desc": "Di 0° lintang dan 0° bujur hanya ada laut, tapi peta digital menyebutnya Null Island.",
        "lines": ["Jutaan hal di peta digital berada di satu tempat yang mustahil. Null Island.", "Letaknya nol derajat lintang, nol derajat bujur. Tempat garis khatulistiwa bertemu meridian utama.", "Tapi tidak ada pulau di sana. Itu laut lepas di Teluk Guinea, sekitar enam ratus kilometer dari pantai Ghana.", "Saat perangkat lunak tidak menemukan lokasi, sering kali ia mengisi nol, nol. Jadi data yang hilang menumpuk tepat di sini.", "Selama bertahun-tahun, satu-satunya yang ada di sana adalah pelampung cuaca. Pada 2021, itu pun dipindahkan.", "Pernahkah peta mengirimmu ke Null Island?"]},
 "fr": {"title": "Null Island : l'île qui n'existe pas", "desc": "Le point 0°, 0° est en pleine mer dans le golfe de Guinée."},
 "de": {"title": "Null Island: die Insel, die es nicht gibt", "desc": "Der Punkt 0°, 0° liegt im offenen Golf von Guinea."},
 "ar": {"title": "جزيرة نَل: الجزيرة غير الموجودة", "desc": "النقطة 0°، 0° تقع في عرض المحيط في خليج غينيا."},
 "ja": {"title": "存在しない島「ヌル島」", "desc": "北緯0度・東経0度はギニア湾の外洋。地図データの迷子が集まる場所。"}}
setup(globals(), slug="atlas-048-null-island", title=META["title"], seed=248, music=[(0, "curious"), (3, "wonder")], emphasis={"Null", "zero", "island", "buoy"})
