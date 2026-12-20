"""THE COUNTRY THAT MOVED THE DATE LINE. Atlas of Why (Short).

Facts: Kiribati's islands straddle the equator and the 180th meridian, so its land lies in all four hemispheres
(WorldAtlas; Snopes notes France, UK and US can also claim this via territories). The International Date Line used to
run through the country, putting its eastern islands a day behind the west; on 1 January 1995 Kiribati moved the
line east around its territory so the whole country shares one date (Wikipedia "Line Islands", "International Date
Line"; Rob van Gent, "Recent adjustments to the International Date Line"). Before the change, government offices on
either side shared only four working days a week (Wikipedia "International Date Line"). Caroline Island, renamed
Millennium Island in 1997, became one of the first land areas to see each new day.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
KI = {"KIR": (O, 255)}
ISL = [(173.0, 1.4), (174.4, -1.0), (-171.7, -3.7), (-157.4, 1.9), (-159.4, 3.9), (-150.2, -9.9), (-155.0, -4.0)]
DOTS = [(lo, la, O, 0.2) for lo, la in ISL]
EQ = ([(150.0, 0.0), (-140.0, 0.0), (-140.0, -0.05), (150.0, -0.05)], Y, None, True)
OLD = [(180.0, 30.0), (180.0, -30.0)]
NEW = [(180.0, 30.0), (180.0, 6.0), (-150.0, 6.0), (-150.0, -12.0), (180.0, -12.0), (180.0, -30.0)]
S = [
    ("This country is spread across all four hemispheres: north and south, east and west.",
     {"cam": [(-100, 20, 0.9), (-170, 0, 1.6)], "move": 2.4, "hl": KI, "dots": DOTS, "text": [("big", "4", 2.4, Y), ("sub", "hemispheres", 2.7, None)]}),
    ("It's Kiribati, a nation of small coral islands scattered across the middle of the Pacific.",
     {"cam": (-170, 0, 2.4), "hl": KI, "dots": DOTS, "labels": [(173.0, 4.0, "Kiribati", 0.6)]}),
    ("Its islands stretch across both the equator and the 180th meridian.",
     {"cam": (-170, 0, 2.4), "hl": KI, "dots": DOTS, "poly": EQ, "text": [("pill", "EQUATOR + 180\u00b0", 0.6, Y)]}),
    ("For years, that caused a strange problem. The International Date Line ran right through the middle of the country.",
     {"cam": (-170, 0, 2.4), "hl": KI, "dots": DOTS, "lines": [(OLD, R, 8, 0.6, 1.2)], "text": [("pill", "DATE LINE", 1.6, R)]}),
    ("Islands in the east were a whole day behind islands in the west. Offices on the two sides shared only four working days a week.",
     {"cam": (-170, 0, 2.4), "hl": KI, "dots": DOTS, "lines": [(OLD, R, 8, 0.0, 0.01)], "labels": [(174.0, -6.0, "TUESDAY", 0.4), (-157.0, -6.0, "MONDAY", 1.0)],
      "text": [("big", "4 DAYS", 3.6, O), ("sub", "a week in common", 3.9, None)]}),
    ("So on the first of January, 1995, Kiribati moved the date line, bending it far to the east, around all of its islands.",
     {"cam": (-165, -2, 2.2), "hl": KI, "dots": DOTS, "lines": [(OLD, "#7a8aa8", 5, 0.0, 0.01), (NEW, R, 9, 1.0, 2.5)], "text": [("big", "1995", 0.4, None), ("sub", "the line moves", 0.7, R)]}),
    ("Now the whole country shares the same day.",
     {"cam": (-165, -2, 2.2), "hl": KI, "dots": DOTS, "lines": [(NEW, R, 9, 0.0, 0.01)], "text": [("title", "ONE COUNTRY, ONE DATE", 0.4, Y)]}),
    ("And its easternmost island, renamed Millennium Island, became one of the first places on Earth to see each new day.",
     {"cam": (-150.2, -9.9, 9.0), "hl": KI, "dots": [(-150.2, -9.9, Y, 0.2)], "labels": [(-150.2, -9.3, "Millennium Island", 0.8)], "night": True}),
    ("Would you move a line on the map, just to share a calendar?",
     {"cam": [(-150.2, -9.9, 6.0), (-170, 0, 1.0)], "move": 2.2, "hl": KI, "dots": DOTS, "text": [("title", "MOVE THE LINE?", 0.2, Y)]}),
]
META = {"title": "The Country That Moved the Date Line",
        "desc": "Kiribati's islands straddle the equator and the 180th meridian. The International Date Line once split the country so its east was a day behind its west, until on 1 January 1995 Kiribati bent the line east around all its islands. Millennium Island now sees one of the first sunrises of each day.",
        "sources": "Wikipedia, 'International Date Line', 'Line Islands', 'Caroline Island'; WorldAtlas; Snopes; R. H. van Gent, 'Recent Adjustments to the International Date Line'.",
        "tags": ["kiribati", "international date line", "four hemispheres", "millennium island", "pacific", "time zones"],
        "cover": {"line": 4, "off": 1.5, "text": ["THEY MOVED", "THE DATE LINE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El país que movió la línea de cambio de fecha", "desc": "Kiribati está a ambos lados del ecuador y del meridiano 180. En 1995 movió la línea de cambio de fecha para que todo el país compartiera el mismo día.",
        "lines": ["Este país se extiende por los cuatro hemisferios: norte y sur, este y oeste.", "Es Kiribati, una nación de pequeñas islas de coral repartidas por el centro del Pacífico.", "Sus islas cruzan tanto el ecuador como el meridiano 180.", "Durante años, eso causó un problema extraño. La línea internacional de cambio de fecha atravesaba el país por la mitad.", "Las islas del este iban un día entero por detrás de las del oeste. Las oficinas de ambos lados solo compartían cuatro días laborables a la semana.", "Así que el uno de enero de 1995, Kiribati movió la línea, curvándola muy al este, alrededor de todas sus islas.", "Ahora todo el país comparte el mismo día.", "Y su isla más oriental, rebautizada como Isla del Milenio, se convirtió en uno de los primeros lugares de la Tierra en ver cada nuevo día.", "¿Moverías una línea del mapa solo para compartir un calendario?"]},
 "pt": {"title": "O país que mudou a Linha Internacional de Data", "desc": "Kiribati fica dos dois lados do equador e do meridiano 180. Em 1995, mudou a linha de data para que todo o país tivesse o mesmo dia.",
        "lines": ["Este país se espalha pelos quatro hemisférios: norte e sul, leste e oeste.", "É Kiribati, uma nação de pequenas ilhas de coral espalhadas pelo meio do Pacífico.", "Suas ilhas cruzam tanto o equador quanto o meridiano 180.", "Por anos, isso causou um problema estranho. A Linha Internacional de Data passava bem no meio do país.", "As ilhas do leste estavam um dia inteiro atrás das do oeste. Os escritórios dos dois lados só tinham quatro dias úteis em comum por semana.", "Então, em primeiro de janeiro de 1995, Kiribati mudou a linha de data, curvando-a bem para o leste, em volta de todas as suas ilhas.", "Agora o país inteiro tem o mesmo dia.", "E sua ilha mais a leste, rebatizada de Ilha do Milênio, virou um dos primeiros lugares da Terra a ver cada novo dia.", "Você mudaria uma linha do mapa só para dividir o mesmo calendário?"]},
 "hi": {"title": "वह देश जिसने तिथि रेखा ही खिसका दी", "desc": "किरिबाती भूमध्य रेखा और 180वीं देशांतर रेखा दोनों के आर-पार है। 1995 में उसने तिथि रेखा खिसका दी ताकि पूरे देश में एक ही दिन हो।",
        "lines": ["यह देश चारों गोलार्धों में फैला है: उत्तर और दक्षिण, पूर्व और पश्चिम।", "यह है किरिबाती, प्रशांत महासागर के बीच बिखरे छोटे मूँगा द्वीपों का देश।", "इसके द्वीप भूमध्य रेखा और 180वीं देशांतर रेखा, दोनों के आर-पार फैले हैं।", "सालों तक इससे एक अजीब समस्या रही। अंतरराष्ट्रीय तिथि रेखा देश के ठीक बीच से गुज़रती थी।", "पूर्व के द्वीप पश्चिम के द्वीपों से पूरा एक दिन पीछे थे। दोनों तरफ़ के दफ़्तरों के पास हफ़्ते में सिर्फ़ चार साझा कामकाजी दिन थे।", "इसलिए 1 जनवरी 1995 को किरिबाती ने तिथि रेखा खिसका दी, उसे अपने सारे द्वीपों के चारों ओर दूर पूर्व तक मोड़ दिया।", "अब पूरे देश में एक ही दिन होता है।", "और इसका सबसे पूर्वी द्वीप, जिसका नया नाम मिलेनियम द्वीप रखा गया, धरती पर हर नया दिन सबसे पहले देखने वाली जगहों में से एक बन गया।", "क्या आप सिर्फ़ एक कैलेंडर साझा करने के लिए नक्शे की रेखा खिसका देते?"]},
 "id": {"title": "Negara yang Memindahkan Garis Tanggal", "desc": "Kiribati melintasi khatulistiwa dan meridian 180. Pada 1995 negara ini memindahkan Garis Tanggal Internasional agar seluruh negeri berada di hari yang sama.",
        "lines": ["Negara ini tersebar di keempat belahan bumi: utara dan selatan, timur dan barat.", "Inilah Kiribati, negara pulau-pulau karang kecil yang tersebar di tengah Pasifik.", "Pulau-pulaunya membentang melintasi khatulistiwa dan meridian 180.", "Selama bertahun-tahun, itu menimbulkan masalah aneh. Garis Tanggal Internasional melintas tepat di tengah negara.", "Pulau-pulau di timur tertinggal satu hari penuh dari pulau-pulau di barat. Kantor di kedua sisi hanya punya empat hari kerja yang sama dalam seminggu.", "Maka pada satu Januari 1995, Kiribati memindahkan garis tanggal, membelokkannya jauh ke timur, mengelilingi semua pulaunya.", "Sekarang seluruh negara berada di hari yang sama.", "Dan pulau paling timurnya, yang diganti namanya menjadi Pulau Milenium, menjadi salah satu tempat pertama di Bumi yang melihat setiap hari baru.", "Apakah kamu akan memindahkan garis di peta, hanya demi kalender yang sama?"]},
 "fr": {"title": "Le pays qui a déplacé la ligne de changement de date", "desc": "En 1995, Kiribati a déplacé la ligne de changement de date pour que tout le pays vive le même jour."},
 "de": {"title": "Das Land, das die Datumsgrenze verschob", "desc": "1995 verschob Kiribati die Datumsgrenze, damit im ganzen Land derselbe Tag gilt."},
 "ar": {"title": "الدولة التي حرّكت خط التاريخ الدولي", "desc": "في عام 1995 حرّكت كيريباتي خط التاريخ الدولي ليعيش البلد كله في اليوم نفسه."},
 "ja": {"title": "日付変更線を動かした国", "desc": "キリバスは1995年、国全体が同じ日付になるよう日付変更線を東へ動かした。"}}
CUT = [1, 6, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-015-kiribati-date-line", title=META["title"], seed=215,
      music=[(0, "curious"), (5, "wonder")], emphasis={"Kiribati", "four", "1995", "day", "Millennium"})
