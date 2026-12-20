"""THE COUNTRY WITH THE MOST TIME ZONES IS FRANCE. Atlas of Why (Short).

Facts: France, counting its overseas territories, uses 12 time zones (13 with its Antarctic claim): UTC-10 (French
Polynesia/Tahiti), -9:30 (Marquesas), -9 (Gambier), -8 (Clipperton), -4 (Guadeloupe, Martinique), -3 (French Guiana,
St Pierre & Miquelon), +1 (metropolitan France), +3 (Mayotte), +4 (Reunion), +5 (Kerguelen), +11 (New Caledonia),
+12 (Wallis & Futuna). Russia and the US have 11 each. (timeanddate.com "Which country has the most time zones";
Wikipedia "Time in France"; Guinness World Records.) Midnight in Paris (UTC+1) = 11:00 same date in Wallis (UTC+12)
and 13:00 previous date in Tahiti (UTC-10), standard time.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
TERR = [(-61.5, 16.2), (-61.0, 14.6), (-53.2, 4.0), (-56.3, 46.9), (55.5, -21.1), (45.1, -12.8), (165.6, -21.3), (-149.5, -17.6), (-176.2, -13.3), (69.5, -49.3), (-109.2, 10.3), (2.5, 46.5)]
DOTS = [(lo, la, "#4fb3ff", 0.3) for lo, la in TERR]
FR = {k: ("#4fb3ff", 255) for k in ["FRA", "PYF", "NCL", "WLF", "SPM", "ATF", "BLM", "MAF"]}
S = [
    ("The country with the most time zones in the world isn't Russia, and it isn't the United States. It's France.",
     {"cam": [(60, 40, 1.0), (2.5, 46.5, 3.0)], "move": 2.6, "hl": {"RUS": ("#e9dcc0", 255), "USA": ("#e9dcc0", 255), "FRA": (B, 255)},
      "text": [("big", "12", 2.8, Y), ("sub", "time zones", 3.1, None)]}),
    ("Mainland France has just one time zone. So how does it end up with twelve?",
     {"cam": (2.5, 46.5, 4.5), "hl": {"FRA": (B, 255)}, "text": [("big", "1", 0.3, None), ("sub", "zone at home", 0.6, None)]}),
    ("Because France isn't only in Europe. It still has territories all over the world.",
     {"cam": [(2.5, 46.5, 4.5), (-20, 5, 0.85)], "move": 2.2, "hl": FR, "dots": DOTS}),
    ("In the Caribbean, Guadeloupe and Martinique. In South America, French Guiana.",
     {"cam": (-58, 10, 3.2), "hl": FR, "labels": [(-61.5, 16.9, "Guadeloupe", 0.2), (-61.0, 13.9, "Martinique", 0.8), (-53.2, 4.0, "French Guiana", 2.0)],
      "text": [("pill", "UTC\u22124 / \u22123", 0.4, B)]}),
    ("In the Indian Ocean, Réunion and Mayotte. In the Pacific, New Caledonia and French Polynesia.",
     {"cam": [(50, -18, 2.6), (-170, -18, 1.6)], "move": 3.0, "hl": FR, "dots": DOTS,
      "labels": [(55.5, -21.1, "Réunion", 0.2), (45.1, -12.8, "Mayotte", 0.7), (165.6, -21.3, "New Caledonia", 2.4), (-149.5, -17.6, "French Polynesia", 3.0)]}),
    ("Each one keeps its own local time. Add them all up, and France spans twelve different time zones.",
     {"cam": (-30, 0, 0.8), "hl": FR, "dots": DOTS, "text": [("big", "12", 0.6, Y), ("sub", "time zones, one country", 0.9, None)]}),
    ("Russia and the United States? Eleven each.",
     {"cam": [(-30, 0, 0.8), (-120, 55, 0.9)], "move": 1.6, "hl": {"RUS": ("#ff6b6b", 210), "USA": ("#ff6b6b", 210)},
      "text": [("big", "11", 0.6, O), ("sub", "Russia and the USA", 0.9, None)]}),
    ("So when it's midnight in Paris, it's already eleven in the morning in Wallis and Futuna, and still yesterday afternoon in Tahiti.",
     {"cam": (2.5, 46.5, 3.0), "hl": FR, "night": True, "text": [("pill", "PARIS 00:00", 0.2, B), ("pill", "WALLIS 11:00", 1.8, Y), ("pill", "TAHITI 13:00 (yesterday)", 3.8, O)]}),
    ("Which French time zone would you rather live in?",
     {"cam": [(2.5, 46.5, 3.0), (-30, 10, 0.85)], "move": 2.2, "hl": FR, "dots": DOTS, "text": [("big", "12 ZONES", 0.2, Y)]}),
]
META = {"title": "The Country With the Most Time Zones Isn't Russia",
        "desc": "It's France. Mainland France uses one time zone, but its overseas territories in the Caribbean, South America, the Indian Ocean and the Pacific bring the total to 12, more than Russia or the United States (11 each).",
        "sources": "timeanddate.com, 'Which Country Has the Most Time Zones?'; Wikipedia, 'Time in France'; Guinness World Records.",
        "tags": ["time zones", "france", "most time zones", "overseas territories", "french polynesia", "new caledonia"],
        "cover": {"line": 5, "off": 1.5, "text": ["MOST TIME ZONES?", "NOT RUSSIA"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El país con más husos horarios no es Rusia", "desc": "Es Francia. Sus territorios de ultramar suman 12 husos horarios, más que Rusia o EE. UU. (11 cada uno).",
        "lines": ["El país con más husos horarios del mundo no es Rusia, ni Estados Unidos. Es Francia.", "La Francia continental tiene un solo huso horario. ¿Cómo llega entonces a doce?", "Porque Francia no está solo en Europa. Todavía tiene territorios por todo el mundo.", "En el Caribe, Guadalupe y Martinica. En Sudamérica, la Guayana Francesa.", "En el océano Índico, Reunión y Mayotte. En el Pacífico, Nueva Caledonia y la Polinesia Francesa.", "Cada uno tiene su propia hora local. Súmalos todos y Francia abarca doce husos horarios distintos.", "¿Rusia y Estados Unidos? Once cada uno.", "Así que cuando es medianoche en París, ya son las once de la mañana en Wallis y Futuna, y todavía es la tarde de ayer en Tahití.", "¿En qué huso horario francés preferirías vivir?"]},
 "pt": {"title": "O país com mais fusos horários não é a Rússia", "desc": "É a França. Seus territórios ultramarinos somam 12 fusos horários, mais que a Rússia ou os EUA (11 cada).",
        "lines": ["O país com mais fusos horários do mundo não é a Rússia, nem os Estados Unidos. É a França.", "A França continental tem um único fuso horário. Então como ela chega a doze?", "Porque a França não está só na Europa. Ela ainda tem territórios pelo mundo todo.", "No Caribe, Guadalupe e Martinica. Na América do Sul, a Guiana Francesa.", "No Oceano Índico, Reunião e Mayotte. No Pacífico, Nova Caledônia e a Polinésia Francesa.", "Cada um mantém seu próprio horário. Somando todos, a França abrange doze fusos horários diferentes.", "Rússia e Estados Unidos? Onze cada.", "Então, quando é meia-noite em Paris, já são onze da manhã em Wallis e Futuna, e ainda é a tarde de ontem no Taiti.", "Em qual fuso horário francês você preferiria morar?"]},
 "hi": {"title": "सबसे ज़्यादा टाइम ज़ोन वाला देश रूस नहीं है", "desc": "वह फ़्रांस है। उसके विदेशी क्षेत्रों को मिलाकर 12 टाइम ज़ोन बनते हैं, रूस और अमेरिका (11-11) से ज़्यादा।",
        "lines": ["दुनिया में सबसे ज़्यादा टाइम ज़ोन वाला देश रूस नहीं है, और अमेरिका भी नहीं। वह है फ़्रांस।", "मुख्य फ़्रांस में सिर्फ़ एक टाइम ज़ोन है। तो फिर बारह कैसे हो गए?", "क्योंकि फ़्रांस सिर्फ़ यूरोप में नहीं है। उसके क्षेत्र आज भी पूरी दुनिया में फैले हैं।", "कैरेबियन में ग्वाडेलूप और मार्टीनिक। दक्षिण अमेरिका में फ़्रेंच गयाना।", "हिंद महासागर में रियूनियन और मायोट। प्रशांत महासागर में न्यू कैलेडोनिया और फ़्रेंच पोलिनेशिया।", "हर जगह का अपना स्थानीय समय है। सब जोड़ें, तो फ़्रांस बारह अलग टाइम ज़ोन में फैला है।", "रूस और अमेरिका? दोनों के ग्यारह-ग्यारह।", "यानी जब पेरिस में आधी रात होती है, तब वालिस और फ़्यूचूना में सुबह के ग्यारह बज चुके होते हैं, और ताहिती में अभी कल की दोपहर होती है।", "आप फ़्रांस के किस टाइम ज़ोन में रहना चाहेंगे?"]},
 "id": {"title": "Negara dengan Zona Waktu Terbanyak Bukan Rusia", "desc": "Itu Prancis. Wilayah seberang lautnya membuat total 12 zona waktu, lebih banyak dari Rusia atau AS (masing-masing 11).",
        "lines": ["Negara dengan zona waktu terbanyak di dunia bukan Rusia, dan bukan Amerika Serikat. Itu Prancis.", "Prancis daratan hanya punya satu zona waktu. Lalu bagaimana bisa jadi dua belas?", "Karena Prancis tidak hanya ada di Eropa. Prancis masih punya wilayah di seluruh dunia.", "Di Karibia, Guadeloupe dan Martinik. Di Amerika Selatan, Guyana Prancis.", "Di Samudra Hindia, Réunion dan Mayotte. Di Pasifik, Kaledonia Baru dan Polinesia Prancis.", "Masing-masing punya waktu lokal sendiri. Jika dijumlahkan, Prancis mencakup dua belas zona waktu berbeda.", "Rusia dan Amerika Serikat? Masing-masing sebelas.", "Jadi saat tengah malam di Paris, di Wallis dan Futuna sudah jam sebelas pagi, dan di Tahiti masih sore kemarin.", "Di zona waktu Prancis mana kamu ingin tinggal?"]},
 "fr": {"title": "Le pays qui a le plus de fuseaux horaires n'est pas la Russie", "desc": "C'est la France : avec ses territoires d'outre-mer, elle compte 12 fuseaux horaires, plus que la Russie ou les États-Unis (11 chacun)."},
 "de": {"title": "Das Land mit den meisten Zeitzonen ist nicht Russland", "desc": "Es ist Frankreich: Mit seinen Überseegebieten kommt es auf 12 Zeitzonen, mehr als Russland oder die USA (je 11)."},
 "ar": {"title": "الدولة صاحبة أكبر عدد من المناطق الزمنية ليست روسيا", "desc": "إنها فرنسا: بأقاليمها فيما وراء البحار تمتد عبر 12 منطقة زمنية، أكثر من روسيا أو الولايات المتحدة (11 لكل منهما)."},
 "ja": {"title": "時間帯が最も多い国はロシアではない", "desc": "答えはフランス。海外領土を含めると12の時間帯があり、ロシアやアメリカ（各11）より多い。"}}
CUT = [1, 3, 4]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-009-france-time-zones", title=META["title"], seed=209,
      music=[(0, "curious"), (5, "wonder")], emphasis={"France", "twelve", "eleven", "midnight", "yesterday"})
