"""RENO IS FURTHER WEST THAN LOS ANGELES. Atlas of Why (Short).

Facts: Reno ~119.81 W, Los Angeles ~118.24 W -> Reno ~1.57 deg further west (~139 km at ~37 N). California's coast
trends southeast going south. Six state capitals lie west of Los Angeles, incl. Carson City (Nevada Independent,
"Are there 6 state capitals west of Los Angeles?"); Wikipedia "Reno, Nevada"; geodatos.net coordinates.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
US = {"USA": ("#e9dcc0", 255)}
RENO, LA = (-119.81, 39.53), (-118.24, 34.05)
MER = ([(-119.81, 31.0), (-119.81, 42.0), (-119.80, 42.0), (-119.80, 31.0)], Y, None, True)
S = [
    ("Which city is further west: Los Angeles, on the Pacific coast, or Reno, out in the Nevada desert?",
     {"cam": [(-100, 38, 1.4), (-119, 37, 7.0)], "move": 2.4, "hl": US,
      "labels": [(*LA, "Los Angeles", 2.6), (*RENO, "Reno", 3.4)]}),
    ("Most people say Los Angeles. It's right on the ocean, after all.",
     {"cam": (-119, 37, 7.0), "hl": US, "circle": (*LA, 30, O), "labels": [(*LA, "Los Angeles", 0.2), (*RENO, "Reno", 0.2)]}),
    ("But Reno is further west, by more than a hundred kilometers.",
     {"cam": (-119, 37, 7.0), "hl": US, "poly": MER, "circle": (*RENO, 30, Y), "labels": [(*LA, "Los Angeles", 0.2), (*RENO, "Reno", 0.2)],
      "text": [("big", "~140 km", 1.2, Y), ("sub", "further WEST", 1.5, None)]}),
    ("The reason is California's coastline. As it runs south, it bends further and further east.",
     {"cam": [(-123, 40, 6.0), (-119, 34.5, 6.0)], "move": 3.0, "hl": {"USA": (O, 200)}, "text": [("pill", "THE COAST BENDS EAST", 0.4, O)]}),
    ("By the time it reaches Los Angeles, the coast has drifted a long way east of where it was up north.",
     {"cam": (-120, 37, 6.0), "hl": US, "poly": MER, "labels": [(*LA, "Los Angeles", 0.4), (*RENO, "Reno", 0.4)]}),
    ("In fact, six state capitals are further west than Los Angeles.",
     {"cam": [(-120, 37, 6.0), (-135, 45, 1.6)], "move": 2.2, "hl": US, "text": [("big", "6", 1.2, Y), ("sub", "state capitals west of LA", 1.5, None)]}),
    ("Including Carson City, the capital of Nevada, right next to Reno.",
     {"cam": (-119.75, 39.3, 30.0), "hl": US, "poly": MER, "dots": [(-119.77, 39.16, "#ffd166", 0.3), (*RENO, "#ff8a3d", 0.3)], "labels": [(-119.77, 39.05, "Carson City", 0.6), (-119.81, 39.62, "Reno", 0.4)]}),
    ("Maps can really trick your sense of direction.",
     {"cam": (-119, 37, 7.0), "hl": US, "poly": MER, "labels": [(*LA, "Los Angeles", 0.0), (*RENO, "Reno", 0.0)]}),
    ("Did you get it right?",
     {"cam": [(-119, 37, 7.0), (-100, 38, 1.4)], "move": 2.0, "hl": US, "text": [("title", "RENO > LA (WEST)", 0.2, Y)]}),
]
META = {"title": "Reno Is Further WEST Than Los Angeles",
        "desc": "Reno, in the Nevada desert, sits about 140 km further west than Los Angeles on the Pacific coast, because California's coastline bends east as it runs south. Six US state capitals are west of LA, including Carson City.",
        "sources": "Coordinates: Reno ~119.81 W, Los Angeles ~118.24 W (Wikipedia; geodatos.net); The Nevada Independent, 'Are there 6 state capitals west of Los Angeles?'.",
        "tags": ["reno", "los angeles", "nevada", "california", "map illusion", "geography trivia"],
        "cover": {"line": 2, "off": 2.4, "text": ["WHICH IS", "FURTHER WEST?"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Reno está más al OESTE que Los Ángeles", "desc": "Reno, en el desierto de Nevada, está unos 140 km más al oeste que Los Ángeles, porque la costa de California se curva hacia el este.",
        "lines": ["¿Qué ciudad está más al oeste: Los Ángeles, en la costa del Pacífico, o Reno, en el desierto de Nevada?", "Casi todos dicen Los Ángeles. Al fin y al cabo, está junto al océano.", "Pero Reno está más al oeste, por más de cien kilómetros.", "La razón es la costa de California. A medida que baja hacia el sur, se curva cada vez más hacia el este.", "Cuando llega a Los Ángeles, la costa ya se ha desplazado mucho hacia el este respecto al norte.", "De hecho, seis capitales estatales están más al oeste que Los Ángeles.", "Entre ellas Carson City, la capital de Nevada, justo al lado de Reno.", "Los mapas pueden engañar de verdad tu sentido de la orientación.", "¿Acertaste?"]},
 "pt": {"title": "Reno fica mais a OESTE que Los Angeles", "desc": "Reno, no deserto de Nevada, fica cerca de 140 km mais a oeste que Los Angeles, porque o litoral da Califórnia se curva para o leste.",
        "lines": ["Qual cidade fica mais a oeste: Los Angeles, no litoral do Pacífico, ou Reno, no deserto de Nevada?", "A maioria diz Los Angeles. Afinal, ela fica bem no oceano.", "Mas Reno fica mais a oeste, por mais de cem quilômetros.", "O motivo é o litoral da Califórnia. Conforme desce para o sul, ele se curva cada vez mais para o leste.", "Quando chega a Los Angeles, o litoral já se deslocou bastante para o leste em relação ao norte.", "Na verdade, seis capitais estaduais ficam mais a oeste que Los Angeles.", "Incluindo Carson City, a capital de Nevada, bem ao lado de Reno.", "Os mapas podem enganar mesmo o seu senso de direção.", "Você acertou?"]},
 "hi": {"title": "रेनो लॉस एंजिल्स से ज़्यादा पश्चिम में है", "desc": "नेवादा के रेगिस्तान में बसा रेनो, प्रशांत तट पर बसे लॉस एंजिल्स से लगभग 140 किमी ज़्यादा पश्चिम में है, क्योंकि कैलिफ़ोर्निया का तट दक्षिण की ओर पूर्व में मुड़ता है।",
        "lines": ["कौन-सा शहर ज़्यादा पश्चिम में है: प्रशांत तट पर बसा लॉस एंजिल्स, या नेवादा के रेगिस्तान में बसा रेनो?", "ज़्यादातर लोग कहते हैं लॉस एंजिल्स। आख़िर वह समुद्र के किनारे है।", "लेकिन रेनो सौ किलोमीटर से भी ज़्यादा पश्चिम में है।", "वजह है कैलिफ़ोर्निया का तट। दक्षिण की ओर जाते हुए यह और ज़्यादा पूर्व की ओर मुड़ता जाता है।", "लॉस एंजिल्स तक पहुँचते-पहुँचते तट उत्तर की तुलना में काफ़ी पूर्व की ओर खिसक चुका होता है।", "असल में, छह राज्यों की राजधानियाँ लॉस एंजिल्स से ज़्यादा पश्चिम में हैं।", "जिनमें नेवादा की राजधानी कार्सन सिटी भी है, जो रेनो के ठीक पास है।", "नक्शे सच में आपकी दिशा की समझ को धोखा दे सकते हैं।", "क्या आपका जवाब सही था?"]},
 "id": {"title": "Reno Lebih ke BARAT daripada Los Angeles", "desc": "Reno di gurun Nevada sekitar 140 km lebih ke barat daripada Los Angeles, karena garis pantai California melengkung ke timur.",
        "lines": ["Kota mana yang lebih ke barat: Los Angeles di pantai Pasifik, atau Reno di gurun Nevada?", "Kebanyakan orang menjawab Los Angeles. Bagaimanapun, kota itu ada di tepi laut.", "Tapi Reno lebih ke barat, lebih dari seratus kilometer.", "Alasannya adalah garis pantai California. Semakin ke selatan, pantainya semakin melengkung ke timur.", "Saat sampai di Los Angeles, pantainya sudah bergeser jauh ke timur dibandingkan di utara.", "Bahkan, enam ibu kota negara bagian berada lebih ke barat daripada Los Angeles.", "Termasuk Carson City, ibu kota Nevada, tepat di sebelah Reno.", "Peta benar-benar bisa menipu rasa arahmu.", "Apakah tebakanmu benar?"]},
 "fr": {"title": "Reno est plus à l'OUEST que Los Angeles", "desc": "Reno, dans le désert du Nevada, est environ 140 km plus à l'ouest que Los Angeles : la côte californienne s'incurve vers l'est."},
 "de": {"title": "Reno liegt weiter WESTLICH als Los Angeles", "desc": "Reno in der Wüste Nevadas liegt rund 140 km westlicher als Los Angeles, weil Kaliforniens Küste nach Süden hin nach Osten abbiegt."},
 "ar": {"title": "رينو تقع غرب لوس أنجلوس", "desc": "تقع رينو في صحراء نيفادا على بعد نحو 140 كم غرب لوس أنجلوس، لأن ساحل كاليفورنيا ينحني شرقًا كلما اتجه جنوبًا."},
 "ja": {"title": "リノはロサンゼルスより西にある", "desc": "ネバダ州の砂漠の町リノは、海沿いのロサンゼルスより約140km西にある。カリフォルニアの海岸線が南へ行くほど東に曲がるためだ。"}}
CUT = [7]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-012-reno-los-angeles", title=META["title"], seed=212,
      music=[(0, "curious"), (5, "wonder")], emphasis={"west", "Reno", "east", "six"})
