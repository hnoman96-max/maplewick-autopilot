"""NEPAL'S CLOCKS ARE 45 MINUTES OFF THE HOUR. Atlas of Why (Short).

Facts: Nepal Standard Time is UTC+5:45, based on the meridian of Gauri Shankar (~86.25 E), a peak ~100 km east of
Kathmandu; 15 minutes ahead of India (UTC+5:30). Only a few 45-minute offsets exist: Nepal, Chatham Islands
(UTC+12:45), and the unofficial Australian Central Western Time (UTC+8:45). (Wikipedia 'Nepal Standard Time',
'UTC+05:45'; timeanddate.com.) Noon UTC (London in winter) = 17:45 in Kathmandu.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#ff6b6b"
NP = {"NPL": (R, 255)}
KTM, GS = (85.32, 27.71), (86.34, 27.95)
MER = [([(86.25, 25.5), (86.25, 30.8)], Y, 5, 0.6, 1.2)]
S = [
    ("Almost every country sets its clocks in whole hours, or at least half hours. Nepal is forty-five minutes off.",
     {"cam": [(60, 30, 1.0), (84, 28, 5.0)], "move": 2.4, "hl": NP, "text": [("big", "+5:45", 2.6, Y), ("sub", "Nepal's time zone", 2.9, None)]}),
    ("Nepal's time is five hours and forty-five minutes ahead of world time.",
     {"cam": (84, 28.3, 7.0), "hl": NP, "text": [("big", "UTC +5:45", 0.6, Y)]}),
    ("So when it's noon in London, it's a quarter to six in the evening in Kathmandu.",
     {"cam": [(0, 51.5, 3.0), (85.3, 27.7, 7.0)], "move": 2.4, "hl": dict(NP, GBR=(B, 255)),
      "text": [("pill", "LONDON 12:00", 0.3, B), ("pill", "KATHMANDU 17:45", 2.6, R)]}),
    ("Why such an odd number? Nepal set its clock by a mountain.",
     {"cam": (85.8, 28.0, 12.0), "hl": NP, "text": [("title", "SET BY A MOUNTAIN", 0.8, Y)]}),
    ("Its official time follows the meridian that runs through Gauri Shankar, a Himalayan peak about a hundred kilometers east of Kathmandu.",
     {"cam": (85.8, 28.0, 12.0), "hl": NP, "lines": MER, "dots": [(*KTM, B, 0.2), (*GS, Y, 1.8)],
      "labels": [(85.32, 27.3, "Kathmandu", 0.4), (86.34, 28.55, "Gauri Shankar", 2.0)]}),
    ("That keeps Nepal's clocks close to the real sun, and exactly fifteen minutes ahead of India next door.",
     {"cam": (82, 25, 3.6), "hl": dict(NP, IND=(O, 220)), "text": [("pill", "INDIA +5:30", 0.4, O), ("pill", "NEPAL +5:45", 1.6, R)]}),
    ("Only a handful of places use a forty-five minute offset. Another is New Zealand's Chatham Islands.",
     {"cam": [(82, 25, 2.0), (-176.5, -44.0, 6.0)], "move": 3.0, "hl": {"NZL": (B, 255)}, "dots": [(-176.5, -44.0, Y, 2.8)],
      "labels": [(-176.5, -42.6, "Chatham Islands +12:45", 3.0)]}),
    ("So if you fly from India to Nepal, you only move your watch forward by fifteen minutes.",
     {"cam": (82, 25, 3.6), "hl": dict(NP, IND=(O, 220)), "lines": [([(77.2, 28.6), (85.3, 27.7)], Y, 6, 0.4, 1.2)], "text": [("big", "+15 min", 1.6, Y)]}),
    ("Did you know a time zone could be set by a mountain?",
     {"cam": [(84, 28, 5.0), (60, 30, 1.0)], "move": 2.2, "hl": NP, "text": [("title", "+5:45", 0.2, Y)]}),
]
META = {"title": "Nepal's Clocks Are 45 Minutes Off the Hour",
        "desc": "Nepal runs on UTC+5:45, set by the meridian through Gauri Shankar, a Himalayan peak east of Kathmandu. That keeps its clocks close to the real sun and exactly 15 minutes ahead of India. Only a few places use a 45-minute offset.",
        "sources": "Wikipedia, 'Nepal Standard Time' and 'UTC+05:45'; timeanddate.com, 'Time zone in Nepal'.",
        "tags": ["nepal", "time zones", "nepal time", "utc+5:45", "kathmandu", "gauri shankar"],
        "cover": {"line": 1, "off": 1.4, "text": ["NEPAL'S CLOCK", "IS 45 MIN OFF"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Los relojes de Nepal van 45 minutos desfasados", "desc": "Nepal usa UTC+5:45, fijado por el meridiano que pasa por el monte Gauri Shankar: 15 minutos por delante de la India.",
        "lines": ["Casi todos los países ajustan sus relojes en horas enteras, o al menos medias horas. Nepal va cuarenta y cinco minutos desfasado.", "La hora de Nepal va cinco horas y cuarenta y cinco minutos por delante de la hora mundial.", "Así que cuando es mediodía en Londres, en Katmandú son las seis menos cuarto de la tarde.", "¿Por qué un número tan raro? Nepal ajustó su reloj según una montaña.", "Su hora oficial sigue el meridiano que pasa por el Gauri Shankar, un pico del Himalaya a unos cien kilómetros al este de Katmandú.", "Eso mantiene los relojes de Nepal cerca del sol real, y exactamente quince minutos por delante de la vecina India.", "Solo unos pocos lugares usan un desfase de cuarenta y cinco minutos. Otro son las islas Chatham, de Nueva Zelanda.", "Así que si vuelas de la India a Nepal, solo adelantas tu reloj quince minutos.", "¿Sabías que un huso horario podía fijarse por una montaña?"]},
 "pt": {"title": "Os relógios do Nepal estão 45 minutos fora da hora cheia", "desc": "O Nepal usa UTC+5:45, definido pelo meridiano que passa pelo monte Gauri Shankar: 15 minutos à frente da Índia.",
        "lines": ["Quase todo país acerta os relógios em horas cheias, ou pelo menos meias horas. O Nepal está quarenta e cinco minutos fora.", "O horário do Nepal está cinco horas e quarenta e cinco minutos à frente do horário mundial.", "Então, quando é meio-dia em Londres, são quinze para as seis da tarde em Katmandu.", "Por que um número tão estranho? O Nepal acertou seu relógio por uma montanha.", "O horário oficial segue o meridiano que passa pelo Gauri Shankar, um pico do Himalaia a cerca de cem quilômetros a leste de Katmandu.", "Isso mantém os relógios do Nepal perto do sol real, e exatamente quinze minutos à frente da vizinha Índia.", "Só alguns lugares usam uma diferença de quarenta e cinco minutos. Outro são as Ilhas Chatham, da Nova Zelândia.", "Então, se você voar da Índia para o Nepal, só adianta o relógio em quinze minutos.", "Você sabia que um fuso horário podia ser definido por uma montanha?"]},
 "hi": {"title": "नेपाल की घड़ियाँ 45 मिनट के फ़र्क़ पर चलती हैं", "desc": "नेपाल UTC+5:45 पर चलता है, जो गौरीशंकर पर्वत से होकर जाने वाली देशांतर रेखा पर आधारित है: भारत से ठीक 15 मिनट आगे।",
        "lines": ["लगभग हर देश अपनी घड़ियाँ पूरे घंटे या कम से कम आधे घंटे के हिसाब से रखता है। नेपाल पैंतालीस मिनट के फ़र्क़ पर है।", "नेपाल का समय विश्व समय से पाँच घंटे पैंतालीस मिनट आगे है।", "यानी जब लंदन में दोपहर के बारह बजते हैं, काठमांडू में शाम के पौने छह बजते हैं।", "इतनी अजीब संख्या क्यों? नेपाल ने अपनी घड़ी एक पहाड़ के हिसाब से तय की।", "इसका आधिकारिक समय उस देशांतर रेखा पर चलता है जो गौरीशंकर से गुज़रती है, काठमांडू से लगभग सौ किलोमीटर पूर्व में हिमालय की एक चोटी।", "इससे नेपाल की घड़ियाँ असली सूरज के क़रीब रहती हैं, और पड़ोसी भारत से ठीक पंद्रह मिनट आगे।", "दुनिया में बस कुछ ही जगहें पैंतालीस मिनट का फ़र्क़ रखती हैं। एक और है न्यूज़ीलैंड के चैथम द्वीप।", "यानी अगर आप भारत से नेपाल उड़ान भरें, तो घड़ी बस पंद्रह मिनट आगे करनी होती है।", "क्या आप जानते थे कि कोई टाइम ज़ोन एक पहाड़ से तय हो सकता है?"]},
 "id": {"title": "Jam di Nepal Selisih 45 Menit dari Jam Bulat", "desc": "Nepal memakai UTC+5:45, berdasarkan meridian yang melewati gunung Gauri Shankar: tepat 15 menit lebih cepat dari India.",
        "lines": ["Hampir semua negara mengatur jamnya dalam jam bulat, atau setidaknya setengah jam. Nepal selisih empat puluh lima menit.", "Waktu Nepal lima jam empat puluh lima menit lebih cepat dari waktu dunia.", "Jadi saat tengah hari di London, di Kathmandu sudah pukul enam kurang seperempat sore.", "Kenapa angkanya aneh? Nepal mengatur jamnya berdasarkan sebuah gunung.", "Waktu resminya mengikuti meridian yang melewati Gauri Shankar, puncak Himalaya sekitar seratus kilometer di timur Kathmandu.", "Itu membuat jam Nepal dekat dengan matahari sebenarnya, dan tepat lima belas menit lebih cepat dari India di sebelahnya.", "Hanya sedikit tempat yang memakai selisih empat puluh lima menit. Salah satunya Kepulauan Chatham di Selandia Baru.", "Jadi kalau terbang dari India ke Nepal, kamu hanya memajukan jam lima belas menit.", "Tahukah kamu zona waktu bisa ditentukan oleh sebuah gunung?"]},
 "fr": {"title": "Au Népal, l'heure est décalée de 45 minutes", "desc": "Le Népal vit à UTC+5:45, fixé par le méridien du Gauri Shankar : 15 minutes d'avance sur l'Inde."},
 "de": {"title": "Nepals Uhren gehen 45 Minuten neben der vollen Stunde", "desc": "Nepal nutzt UTC+5:45, festgelegt nach dem Meridian des Gauri Shankar: 15 Minuten vor Indien."},
 "ar": {"title": "ساعات نيبال منحرفة بـ45 دقيقة", "desc": "تعتمد نيبال توقيت UTC+5:45 المحدد بخط الطول المار بجبل غوري شانكار، متقدمة 15 دقيقة على الهند."},
 "ja": {"title": "ネパールの時計は45分ずれている", "desc": "ネパールはガウリシャンカール山を通る経線に基づくUTC+5:45を採用し、インドより15分進んでいる。"}}
CUT = [1, 6, 7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-022-nepal-time-zone", title=META["title"], seed=222,
      music=[(0, "curious"), (4, "wonder")], emphasis={"forty-five", "mountain", "fifteen", "Nepal", "India"})
