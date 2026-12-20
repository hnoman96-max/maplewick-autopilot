"""GREENLAND IS NOT AS BIG AS AFRICA. Atlas of Why (Short).

Facts: Greenland 2,166,086 km2 (Statistics Greenland); Africa ~30,365,000 km2 (Britannica) -> Africa ~14x Greenland
(Wolfram geodata; NPR 2026-01-07). The Mercator projection enlarges areas by sec^2(latitude), growing toward the
poles; it is conformal (preserves angles/directions locally), which is why it is used for navigation.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from flat import continent  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f"
AF = {k: (G, 255) for k in continent("Africa")}
GL = {"GRL": (B, 255)}
BOTH = dict(AF, **GL)
FLAT = {"cam": (-15, 35, 260)}
S = [
    ("On a lot of world maps, Greenland looks almost as big as Africa.",
     {"flat": {"cam": [(-15, 35, 200), (-20, 40, 260)], "move": 2.0}, "hl": BOTH, "labels": [(-41, 74, "Greenland", 0.8), (18, 5, "Africa", 1.4)]}),
    ("In reality, Africa is about fourteen times bigger.",
     {"cam": [(-20, 40, 1.0), (0, 30, 1.15)], "hl": BOTH, "text": [("big", "14\u00d7", 0.4, G), ("sub", "Africa vs Greenland", 0.7, None)]}),
    ("Greenland covers about two point two million square kilometers. Africa covers more than thirty million.",
     {"cam": (-15, 35, 1.15), "hl": BOTH, "text": [("big", "2.2M km\u00b2", 0.2, B), ("big", "30M+ km\u00b2", 2.6, G)]}),
    ("So why do maps get it so wrong? Because the Earth is round, and paper is flat.",
     {"cam": [(-15, 35, 1.15), (-15, 35, 0.9)], "hl": BOTH, "text": [("title", "ROUND \u2192 FLAT", 1.4, Y)]}),
    ("The most famous flat map, the Mercator projection, stretches places more and more the further they are from the equator.",
     {"flat": {"cam": (-15, 35, 240)}, "hl": BOTH, "text": [("pill", "MERCATOR PROJECTION", 0.4, O)]}),
    ("Watch what happens if we slide Greenland down to the equator. On the same map, it shrinks.",
     {"flat": {"cam": (0, 30, 240), "ghosts": [{"iso": "GRL", "dlat": -72, "dlon": 62, "color": B, "at": 0.8, "dur": 3.2}]}, "hl": AF}),
    ("Africa sits right across the equator, so it barely gets stretched at all.",
     {"flat": {"cam": (15, 5, 330), "ghosts": [{"iso": "GRL", "dlat": -72, "dlon": 62, "color": B, "at": 0.0, "dur": 0.01}]}, "hl": AF}),
    ("Mercator's map is still great for navigation, because it keeps directions true. But it's terrible for comparing sizes.",
     {"flat": {"cam": (-15, 35, 240)}, "hl": BOTH, "text": [("pill", "GOOD FOR DIRECTIONS", 0.4, G), ("pill", "BAD FOR SIZES", 3.0, O)]}),
    ("Did you know Africa was this big?",
     {"cam": [(-15, 35, 0.9), (18, 5, 1.2)], "move": 2.0, "hl": AF, "text": [("title", "AFRICA IS HUGE", 0.2, G)]}),
]
META = {"title": "Greenland Is NOT as Big as Africa",
        "desc": "On Mercator maps Greenland looks about as big as Africa, but Africa is about 14 times bigger: roughly 30.4 million km² vs 2.2 million km². Mercator stretches areas more and more toward the poles, which is great for navigation but terrible for comparing sizes.",
        "sources": "Statistics Greenland (2,166,086 km²); Britannica (Africa ~30.37 million km²); Wolfram geodata and NPR on Mercator distortion.",
        "tags": ["greenland", "africa", "mercator", "map projection", "true size", "maps lie"],
        "cover": {"line": 0, "off": 2.4, "text": ["AFRICA IS 14\u00d7", "BIGGER THAN THIS"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Groenlandia NO es tan grande como África", "desc": "En los mapas de Mercator parecen similares, pero África es unas 14 veces más grande: unos 30,4 millones de km² frente a 2,2 millones.",
        "lines": ["En muchos mapas del mundo, Groenlandia parece casi tan grande como África.", "En realidad, África es unas catorce veces más grande.", "Groenlandia ocupa unos dos coma dos millones de kilómetros cuadrados. África, más de treinta millones.", "¿Por qué los mapas se equivocan tanto? Porque la Tierra es redonda y el papel es plano.", "El mapa plano más famoso, la proyección de Mercator, estira los lugares cada vez más cuanto más lejos están del ecuador.", "Mira lo que pasa si deslizamos Groenlandia hasta el ecuador. En el mismo mapa, se encoge.", "África está justo sobre el ecuador, así que apenas se estira.", "El mapa de Mercator sigue siendo genial para navegar, porque mantiene las direcciones. Pero es pésimo para comparar tamaños.", "¿Sabías que África era tan grande?"]},
 "pt": {"title": "A Groenlândia NÃO é tão grande quanto a África", "desc": "Nos mapas de Mercator parecem parecidas, mas a África é cerca de 14 vezes maior: uns 30,4 milhões de km² contra 2,2 milhões.",
        "lines": ["Em muitos mapas-múndi, a Groenlândia parece quase do tamanho da África.", "Na verdade, a África é cerca de catorze vezes maior.", "A Groenlândia tem uns dois vírgula dois milhões de quilômetros quadrados. A África tem mais de trinta milhões.", "Então por que os mapas erram tanto? Porque a Terra é redonda e o papel é plano.", "O mapa plano mais famoso, a projeção de Mercator, estica os lugares cada vez mais quanto mais longe estão do equador.", "Veja o que acontece se deslizarmos a Groenlândia até o equador. No mesmo mapa, ela encolhe.", "A África fica bem em cima do equador, então quase não é esticada.", "O mapa de Mercator ainda é ótimo para navegar, porque mantém as direções. Mas é péssimo para comparar tamanhos.", "Você sabia que a África era tão grande?"]},
 "hi": {"title": "ग्रीनलैंड अफ़्रीका जितना बड़ा नहीं है", "desc": "मर्केटर नक्शों पर दोनों एक जैसे दिखते हैं, लेकिन अफ़्रीका लगभग 14 गुना बड़ा है: लगभग 3.04 करोड़ वर्ग किमी बनाम 22 लाख वर्ग किमी।",
        "lines": ["कई विश्व मानचित्रों पर ग्रीनलैंड लगभग अफ़्रीका जितना बड़ा दिखता है।", "असल में अफ़्रीका लगभग चौदह गुना बड़ा है।", "ग्रीनलैंड लगभग बाईस लाख वर्ग किलोमीटर में फैला है। अफ़्रीका तीन करोड़ वर्ग किलोमीटर से भी ज़्यादा।", "तो नक्शे इतनी बड़ी ग़लती क्यों करते हैं? क्योंकि धरती गोल है और काग़ज़ सपाट।", "सबसे मशहूर सपाट नक्शा, मर्केटर प्रोजेक्शन, भूमध्य रेखा से जितनी दूर जगह हो, उसे उतना ही ज़्यादा खींच देता है।", "देखिए, अगर हम ग्रीनलैंड को खिसकाकर भूमध्य रेखा तक लाएँ, तो उसी नक्शे पर वह सिकुड़ जाता है।", "अफ़्रीका ठीक भूमध्य रेखा पर है, इसलिए वह मुश्किल से खिंचता है।", "मर्केटर का नक्शा आज भी समुद्री यात्रा के लिए बढ़िया है, क्योंकि यह दिशाएँ सही रखता है। लेकिन आकार की तुलना के लिए यह बहुत ख़राब है।", "क्या आप जानते थे कि अफ़्रीका इतना बड़ा है?"]},
 "id": {"title": "Greenland TIDAK Sebesar Afrika", "desc": "Di peta Mercator keduanya tampak mirip, tetapi Afrika sekitar 14 kali lebih besar: sekitar 30,4 juta km² dibanding 2,2 juta km².",
        "lines": ["Di banyak peta dunia, Greenland terlihat hampir sebesar Afrika.", "Kenyataannya, Afrika sekitar empat belas kali lebih besar.", "Greenland luasnya sekitar dua koma dua juta kilometer persegi. Afrika lebih dari tiga puluh juta.", "Jadi kenapa peta bisa sesalah itu? Karena Bumi itu bulat, dan kertas itu datar.", "Peta datar paling terkenal, proyeksi Mercator, meregangkan tempat semakin besar semakin jauh dari khatulistiwa.", "Lihat apa yang terjadi kalau kita geser Greenland ke khatulistiwa. Di peta yang sama, ia menyusut.", "Afrika berada tepat di khatulistiwa, jadi hampir tidak teregang sama sekali.", "Peta Mercator tetap bagus untuk navigasi, karena arahnya tetap benar. Tapi sangat buruk untuk membandingkan ukuran.", "Tahukah kamu Afrika sebesar ini?"]},
 "fr": {"title": "Le Groenland n'est PAS aussi grand que l'Afrique", "desc": "Sur la projection de Mercator ils semblent comparables, mais l'Afrique est environ 14 fois plus grande."},
 "de": {"title": "Grönland ist NICHT so groß wie Afrika", "desc": "Auf der Mercator-Karte wirken sie ähnlich groß, doch Afrika ist etwa 14-mal größer."},
 "ar": {"title": "غرينلاند ليست بحجم أفريقيا", "desc": "تبدوان متقاربتين على خرائط مركاتور، لكن أفريقيا أكبر بنحو 14 مرة."},
 "ja": {"title": "グリーンランドはアフリカほど大きくない", "desc": "メルカトル図法では同じくらいに見えるが、実際はアフリカの方が約14倍大きい。"}}
CUT = [2, 3]  # tightened to ~30 s on 2026-12-20 (Shorts completion rate)
setup(globals(), slug="atlas-014-greenland-africa", title=META["title"], seed=214,
      music=[(0, "curious"), (5, "wonder")], emphasis={"Greenland", "Africa", "fourteen", "Mercator", "equator", "shrinks"})
