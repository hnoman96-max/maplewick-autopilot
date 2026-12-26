"""CHINA IS AS WIDE AS THE US, BUT HAS ONE TIME ZONE. Atlas of Why (Short).

Facts: China spans ~73 E to ~135 E, about five geographic (solar) time zones, but since 1949 the whole country
officially uses Beijing Time (UTC+8) (Wikipedia 'Time in China'; timeanddate.com 'One time zone'). In Xinjiang,
sunrise can come around 10 a.m. Beijing time; many residents (largely Uyghur and other groups) use unofficial
Xinjiang/Urumqi Time (UTC+6), and state TV's Uyghur and Kazakh channels follow Xinjiang time (Wikipedia 'Xinjiang Time').
China's east-west extent (~5,000 km) is comparable to the contiguous US (~4,500 km).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
CN = {"CHN": (R, 230)}
ZONES = [([(lo, 18.0), (lo, 54.0)], "#ffffff", 4, 0.3 + k * 0.4, 0.6) for k, lo in enumerate([82.5, 97.5, 112.5, 127.5])]
BJ, KS = (116.4, 39.9), (75.99, 39.47)
S = [
    ("China is about as wide as the continental United States. But the whole country runs on a single clock.",
     {"cam": [(150, 40, 0.9), (104, 35, 2.0)], "move": 2.4, "hl": CN, "text": [("big", "1", 2.4, Y), ("sub", "time zone", 2.7, None)]}),
    ("By the sun, China stretches across about five time zones.",
     {"cam": (104, 36, 2.2), "hl": CN, "lines": ZONES, "text": [("big", "~5", 1.2, Y), ("sub", "solar time zones", 1.5, None)]}),
    ("But since 1949, everyone has officially used Beijing time.",
     {"cam": (104, 36, 2.2), "hl": CN, "dots": [(*BJ, Y, 0.4)], "labels": [(116.4, 41.7, "Beijing", 0.6)], "text": [("pill", "BEIJING TIME (UTC+8)", 1.4, Y)]}),
    ("In Beijing, in the east, that matches the sun pretty well.",
     {"cam": (114, 38, 4.0), "hl": CN, "dots": [(*BJ, Y, 0.0)], "labels": [(116.4, 41.0, "Beijing \u2600 7:00", 0.4)]}),
    ("But out in Xinjiang, in the far west, the sun can rise as late as ten in the morning.",
     {"cam": [(114, 38, 3.0), (82, 41, 4.0)], "move": 2.0, "hl": CN, "night": True, "dots": [(*KS, O, 2.0)], "labels": [(76.0, 41.2, "Kashgar \u2600 ~10:00", 2.4)]}),
    ("So many people there live by an unofficial local clock, two hours behind Beijing.",
     {"cam": (84, 41, 4.0), "hl": CN, "text": [("pill", "XINJIANG TIME (UTC+6)", 0.4, O)]}),
    ("In the same city, shops, schools and even TV channels can follow different clocks.",
     {"cam": (87.6, 43.8, 9.0), "hl": CN, "dots": [(87.6, 43.8, O, 0.2)], "labels": [(87.6, 44.8, "\u00dcr\u00fcmqi", 0.4)], "text": [("pill", "TWO CLOCKS, ONE CITY", 1.2, Y)]}),
    ("One country, one clock. But the sun doesn't agree.",
     {"cam": (104, 36, 2.2), "hl": CN, "lines": [(z[0], z[1], z[2], 0.0, 0.01) for z in ZONES], "text": [("title", "ONE CLOCK", 0.4, Y)]}),
    ("Would you want your whole country on one clock?",
     {"cam": [(104, 36, 2.2), (150, 40, 0.9)], "move": 2.2, "hl": CN, "text": [("title", "ONE CLOCK?", 0.2, Y)]}),
]
META = {"title": "China Is as Wide as the US, but Has ONE Time Zone",
        "desc": "By the sun, China spans about five time zones, but since 1949 the whole country officially runs on Beijing time. In Xinjiang the sun can rise around 10 a.m., so many people use an unofficial local time two hours behind.",
        "sources": "Wikipedia, 'Time in China' and 'Xinjiang Time'; timeanddate.com, 'China has one time zone'.",
        "tags": ["china", "time zones", "beijing time", "xinjiang", "one time zone", "geography trivia"],
        "cover": {"line": 1, "off": 2.0, "text": ["5 TIME ZONES", "ONE CLOCK"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "China es tan ancha como EE. UU., pero tiene UN solo huso horario", "desc": "Por el sol, China abarca unos cinco husos horarios, pero desde 1949 todo el país usa la hora de Pekín. En Xinjiang el sol puede salir cerca de las 10 de la mañana.",
        "lines": ["China es más o menos tan ancha como Estados Unidos continental. Pero todo el país funciona con un solo reloj.", "Según el sol, China se extiende por unos cinco husos horarios.", "Pero desde 1949, todo el mundo usa oficialmente la hora de Pekín.", "En Pekín, en el este, eso coincide bastante bien con el sol.", "Pero en Xinjiang, en el lejano oeste, el sol puede salir hasta a las diez de la mañana.", "Por eso mucha gente allí vive con un reloj local no oficial, dos horas por detrás de Pekín.", "En una misma ciudad, tiendas, escuelas e incluso canales de televisión pueden seguir relojes distintos.", "Un país, un reloj. Pero el sol no está de acuerdo.", "¿Querrías que todo tu país tuviera un solo reloj?"]},
 "pt": {"title": "A China é tão larga quanto os EUA, mas tem UM fuso horário", "desc": "Pelo sol, a China abrange uns cinco fusos, mas desde 1949 o país inteiro usa o horário de Pequim. Em Xinjiang o sol pode nascer perto das 10 da manhã.",
        "lines": ["A China é mais ou menos tão larga quanto os Estados Unidos continentais. Mas o país inteiro funciona com um único relógio.", "Pelo sol, a China se estende por cerca de cinco fusos horários.", "Mas desde 1949, todo mundo usa oficialmente o horário de Pequim.", "Em Pequim, no leste, isso combina bem com o sol.", "Mas em Xinjiang, no extremo oeste, o sol pode nascer só às dez da manhã.", "Por isso muita gente lá vive por um relógio local não oficial, duas horas atrás de Pequim.", "Na mesma cidade, lojas, escolas e até canais de TV podem seguir relógios diferentes.", "Um país, um relógio. Mas o sol não concorda.", "Você gostaria que o seu país inteiro tivesse um só relógio?"]},
 "hi": {"title": "चीन अमेरिका जितना चौड़ा है, फिर भी टाइम ज़ोन एक", "desc": "सूरज के हिसाब से चीन लगभग पाँच टाइम ज़ोन में फैला है, लेकिन 1949 से पूरा देश बीजिंग समय पर चलता है। शिनजियांग में सूरज सुबह 10 बजे के आसपास उगता है।",
        "lines": ["चीन लगभग महाद्वीपीय अमेरिका जितना चौड़ा है। लेकिन पूरा देश एक ही घड़ी पर चलता है।", "सूरज के हिसाब से चीन लगभग पाँच टाइम ज़ोन में फैला है।", "लेकिन 1949 से सब लोग आधिकारिक तौर पर बीजिंग समय मानते हैं।", "पूर्व में बीजिंग में यह सूरज से काफ़ी मेल खाता है।", "लेकिन सुदूर पश्चिम में शिनजियांग में सूरज सुबह दस बजे तक भी उग सकता है।", "इसलिए वहाँ बहुत से लोग एक अनौपचारिक स्थानीय घड़ी पर चलते हैं, बीजिंग से दो घंटे पीछे।", "एक ही शहर में दुकानें, स्कूल और यहाँ तक कि टीवी चैनल भी अलग-अलग घड़ियों पर चल सकते हैं।", "एक देश, एक घड़ी। लेकिन सूरज इससे सहमत नहीं।", "क्या आप चाहेंगे कि आपका पूरा देश एक ही घड़ी पर चले?"]},
 "id": {"title": "Tiongkok Selebar AS, tapi Hanya Punya SATU Zona Waktu", "desc": "Menurut matahari, Tiongkok mencakup sekitar lima zona waktu, tetapi sejak 1949 seluruh negeri memakai waktu Beijing. Di Xinjiang matahari bisa terbit sekitar pukul 10 pagi.",
        "lines": ["Tiongkok kira-kira selebar daratan Amerika Serikat. Tapi seluruh negeri memakai satu jam yang sama.", "Menurut matahari, Tiongkok membentang di sekitar lima zona waktu.", "Tapi sejak 1949, semua orang resmi memakai waktu Beijing.", "Di Beijing, di timur, waktu itu cukup cocok dengan matahari.", "Tapi di Xinjiang, di ujung barat, matahari bisa terbit sampai pukul sepuluh pagi.", "Jadi banyak orang di sana hidup dengan jam lokal tidak resmi, dua jam di belakang Beijing.", "Di kota yang sama, toko, sekolah, bahkan saluran TV bisa mengikuti jam yang berbeda.", "Satu negara, satu jam. Tapi matahari tidak setuju.", "Maukah kamu seluruh negaramu memakai satu jam saja?"]},
 "fr": {"title": "La Chine est aussi large que les États-Unis… avec UN seul fuseau", "desc": "Selon le soleil, la Chine couvre environ cinq fuseaux, mais depuis 1949 tout le pays vit à l'heure de Pékin."},
 "de": {"title": "China ist so breit wie die USA, hat aber EINE Zeitzone", "desc": "Nach dem Sonnenstand umfasst China etwa fünf Zeitzonen, doch seit 1949 gilt im ganzen Land die Pekinger Zeit."},
 "ar": {"title": "الصين بعرض الولايات المتحدة… لكن بمنطقة زمنية واحدة", "desc": "وفق الشمس تمتد الصين عبر نحو خمس مناطق زمنية، لكن منذ 1949 يعتمد البلد كله توقيت بكين."},
 "ja": {"title": "アメリカ並みに広い中国、時間帯はたった一つ", "desc": "太陽の動きで見ると中国は約5つの時間帯にまたがるが、1949年以降は全国で北京時間を使っている。"}}
CUT = [6]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-021-china-one-time-zone", title=META["title"], seed=221,
      music=[(0, "curious"), (4, "somber"), (7, "wonder")], emphasis={"one", "five", "Beijing", "Xinjiang", "ten"})
