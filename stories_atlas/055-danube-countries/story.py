"""THE RIVER THAT FLOWS THROUGH 10 COUNTRIES. Atlas of Why (Short).

Facts: the Danube (~2,850 km) flows through or along 10 countries, more than any other river: Germany, Austria,
Slovakia, Hungary, Croatia, Serbia, Romania, Bulgaria, Moldova and Ukraine; it passes four capitals: Vienna,
Bratislava, Budapest and Belgrade; it rises in Germany's Black Forest and ends in a delta on the Black Sea
(Britannica 'Danube River'; ICPDR).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
TEN = {k: (Y, 200) for k in ["DEU", "AUT", "SVK", "HUN", "HRV", "SRB", "ROU", "BGR", "MDA", "UKR"]}
CAPS = [(16.37, 48.21), (17.11, 48.15), (19.04, 47.50), (20.46, 44.82)]
S = [
    ("One river flows through more countries than any other on Earth.",
     {"cam": [(10, 45, 1.2), (20, 46, 3.0)], "move": 2.4, "hl": TEN, "rivers": ["Danube", "Donau"], "river_glow": 1.0}),
    ("The Danube starts in Germany's Black Forest, and ends almost three thousand kilometers later, in the Black Sea.",
     {"cam": (20, 46, 3.0), "hl": TEN, "rivers": ["Danube", "Donau"], "river_glow": 1.0, "dots": [(8.2, 47.95, Y, 0.6), (29.6, 45.2, Y, 3.4)], "text": [("big", "~2,850 km", 4.4, B)]}),
    ("Along the way, it touches ten countries: from Germany and Austria all the way to Moldova and Ukraine.",
     {"cam": (20, 46, 3.0), "hl": TEN, "rivers": ["Danube", "Donau"], "river_glow": 1.0, "text": [("big", "10", 0.6, Y), ("sub", "countries", 0.9, None)]}),
    ("It also passes four capital cities: Vienna, Bratislava, Budapest and Belgrade.",
     {"cam": (18, 47, 5.0), "hl": TEN, "rivers": ["Danube", "Donau"], "river_glow": 1.0, "dots": [(a, b, Y, 0.6 + 0.6 * k) for k, (a, b) in enumerate(CAPS)]}),
    ("For centuries, it was one of Europe's great highways, carrying traders and armies between the Alps and the Black Sea.",
     {"cam": [(18, 47, 5.0), (24, 45, 3.0)], "move": 4.0, "hl": TEN, "rivers": ["Danube", "Donau"], "river_glow": 1.0, "text": [("pill", "EUROPE'S HIGHWAY", 1.0, G)]}),
    ("How many of the Danube's countries have you been to?",
     {"cam": [(20, 46, 3.0), (10, 45, 1.2)], "move": 2.0, "hl": TEN, "rivers": ["Danube", "Donau"], "river_glow": 1.0, "text": [("title", "10 COUNTRIES, 1 RIVER", 0.2, Y)]}),
]
META = {"title": "The River That Flows Through 10 Countries",
        "desc": "The Danube runs about 2,850 km from Germany's Black Forest to the Black Sea, through or along 10 countries, more than any other river, and past four capitals: Vienna, Bratislava, Budapest and Belgrade.",
        "sources": "Britannica ('Danube River'); International Commission for the Protection of the Danube River (ICPDR).",
        "tags": ["danube", "rivers", "europe", "vienna", "budapest", "belgrade", "geography"],
        "cover": {"line": 2, "off": 1.6, "text": ["1 RIVER", "10 COUNTRIES"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "El río que cruza 10 países", "desc": "El Danubio pasa por 10 países y 4 capitales.",
        "lines": ["Un río atraviesa más países que ningún otro en la Tierra.", "El Danubio nace en la Selva Negra de Alemania y termina casi tres mil kilómetros después, en el mar Negro.", "Por el camino toca diez países: desde Alemania y Austria hasta Moldavia y Ucrania.", "También pasa por cuatro capitales: Viena, Bratislava, Budapest y Belgrado.", "Durante siglos fue una de las grandes autopistas de Europa, llevando comerciantes y ejércitos entre los Alpes y el mar Negro.", "¿A cuántos países del Danubio has ido?"]},
 "pt": {"title": "O rio que passa por 10 países", "desc": "O Danúbio passa por 10 países e 4 capitais.",
        "lines": ["Um rio passa por mais países do que qualquer outro na Terra.", "O Danúbio nasce na Floresta Negra, na Alemanha, e termina quase três mil quilômetros depois, no Mar Negro.", "No caminho, ele toca dez países: da Alemanha e da Áustria até a Moldávia e a Ucrânia.", "Ele também passa por quatro capitais: Viena, Bratislava, Budapeste e Belgrado.", "Por séculos, foi uma das grandes estradas da Europa, levando comerciantes e exércitos entre os Alpes e o Mar Negro.", "Em quantos países do Danúbio você já foi?"]},
 "hi": {"title": "वह नदी जो 10 देशों से होकर बहती है", "desc": "डेन्यूब नदी 10 देशों और 4 राजधानियों से होकर गुज़रती है।",
        "lines": ["एक नदी धरती की किसी भी दूसरी नदी से ज़्यादा देशों से होकर बहती है।", "डेन्यूब जर्मनी के ब्लैक फ़ॉरेस्ट से शुरू होती है, और लगभग तीन हज़ार किलोमीटर बाद काला सागर में मिलती है।", "रास्ते में यह दस देशों को छूती है: जर्मनी और ऑस्ट्रिया से लेकर मोल्दोवा और यूक्रेन तक।", "यह चार राजधानियों से भी गुज़रती है: वियना, ब्रातिस्लावा, बुडापेस्ट और बेलग्रेड।", "सदियों तक यह यूरोप के बड़े रास्तों में से एक थी, जो आल्प्स और काला सागर के बीच व्यापारियों और सेनाओं को ले जाती थी।", "आप डेन्यूब के कितने देशों में गए हैं?"]},
 "id": {"title": "Sungai yang Melintasi 10 Negara", "desc": "Sungai Danube melintasi 10 negara dan 4 ibu kota.",
        "lines": ["Ada satu sungai yang melintasi lebih banyak negara daripada sungai lain mana pun di Bumi.", "Sungai Danube berawal di Hutan Hitam Jerman, dan berakhir hampir tiga ribu kilometer kemudian, di Laut Hitam.", "Di sepanjang jalan, ia menyentuh sepuluh negara: dari Jerman dan Austria sampai Moldova dan Ukraina.", "Ia juga melewati empat ibu kota: Wina, Bratislava, Budapest, dan Beograd.", "Selama berabad-abad, sungai ini jadi salah satu jalan raya besar Eropa, membawa pedagang dan pasukan antara Pegunungan Alpen dan Laut Hitam.", "Sudah berapa negara Danube yang pernah kamu kunjungi?"]},
 "fr": {"title": "Le fleuve qui traverse 10 pays", "desc": "Le Danube traverse 10 pays et 4 capitales."},
 "de": {"title": "Der Fluss, der durch 10 Länder fließt", "desc": "Die Donau fließt durch 10 Länder und an 4 Hauptstädten vorbei."},
 "ar": {"title": "النهر الذي يمر عبر 10 دول", "desc": "يمر نهر الدانوب عبر 10 دول و4 عواصم."},
 "ja": {"title": "10か国を流れる川", "desc": "ドナウ川は10か国と4つの首都を流れる。"}}
setup(globals(), slug="atlas-055-danube-countries", title=META["title"], seed=255, music=[(0, "wonder"), (3, "drive")], emphasis={"Danube", "ten", "capitals", "river"})
