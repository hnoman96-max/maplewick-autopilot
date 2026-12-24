"""THE TALLEST WATERFALL ON EARTH. Atlas of Why (Short).

Facts: Angel Falls (Kerepakupai Meru) in Canaima National Park, Venezuela, is the world's highest uninterrupted
waterfall, 979 m total, with a single drop of 807 m (Britannica; Wikipedia); it falls from the tepui Auyan-tepui;
Niagara's Horseshoe Falls is about 51 m high (Britannica), so Angel Falls is ~19 times taller; it is named after US
aviator Jimmie Angel, who flew over it in 1933 and landed on top in 1937. The water often turns to mist before
reaching the bottom.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
AF = (-62.535, 5.967)
S = [
    ("The tallest waterfall on Earth is about nineteen times taller than Niagara Falls.",
     {"cam": [(-60, 10, 1.2), (-62.5, 6.0, 6.0)], "move": 2.4, "hl": {"VEN": (Y, 255)}, "dots": [(*AF, B, 2.0)]}),
    ("It's Angel Falls, in the rainforest of Venezuela. The water drops nine hundred and seventy-nine meters.",
     {"cam": (-62.5, 6.0, 8.0), "hl": {"VEN": (Y, 255)}, "dots": [(*AF, B, 0.0)], "labels": [(-62.535, 6.6, "Angel Falls", 0.6)], "text": [("big", "979 m", 2.6, B)]}),
    ("It pours off the edge of a giant flat-topped mountain called a tepui, and falls so far that much of it turns into mist.",
     {"cam": (-62.5, 5.9, 14.0), "hl": {"VEN": (Y, 255)}, "dots": [(*AF, B, 0.0)], "text": [("pill", "FALLS FROM A TEPUI", 1.0, G)]}),
    ("Its English name comes from an American pilot, Jimmie Angel, who flew over it in 1933.",
     {"cam": (-62.5, 6.0, 8.0), "hl": {"VEN": (Y, 255)}, "dots": [(*AF, B, 0.0)], "text": [("big", "1933", 1.6, None)]}),
    ("In the local Pemón language, it's called Kerepakupai Merú: the waterfall of the deepest place.",
     {"cam": (-62.5, 6.0, 8.0), "hl": {"VEN": (Y, 255)}, "dots": [(*AF, Y, 0.0)], "text": [("pill", "KEREPAKUPAI MER\u00da", 1.6, Y)]}),
    ("Would you stand under the tallest waterfall on Earth?",
     {"cam": [(-62.5, 6.0, 6.0), (-60, 10, 1.2)], "move": 2.0, "hl": {"VEN": (Y, 255)}, "dots": [(*AF, B, 0.0)], "text": [("title", "19\u00d7 NIAGARA", 0.2, Y)]}),
]
META = {"title": "The Tallest Waterfall on Earth",
        "desc": "Angel Falls in Venezuela drops 979 meters from the edge of a tepui, about 19 times the height of Niagara's Horseshoe Falls. Much of the water turns to mist on the way down. Its local Pemon name is Kerepakupai Meru.",
        "sources": "Britannica ('Angel Falls', 'Niagara Falls'); Wikipedia ('Angel Falls').",
        "tags": ["angel falls", "tallest waterfall", "venezuela", "niagara falls", "tepui", "geography"],
        "cover": {"line": 1, "off": 3.0, "text": ["19\u00d7 TALLER", "THAN NIAGARA"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "La cascada más alta de la Tierra", "desc": "El Salto Ángel, en Venezuela, cae 979 metros.",
        "lines": ["La cascada más alta de la Tierra es unas diecinueve veces más alta que las cataratas del Niágara.", "Es el Salto Ángel, en la selva de Venezuela. El agua cae novecientos setenta y nueve metros.", "Se precipita desde el borde de una enorme montaña de cima plana llamada tepuy, y cae tan lejos que gran parte se convierte en neblina.", "Su nombre viene de un piloto estadounidense, Jimmie Angel, que la sobrevoló en 1933.", "En la lengua pemón se llama Kerepakupai Merú: el salto del lugar más profundo.", "¿Te pararías bajo la cascada más alta del mundo?"]},
 "pt": {"title": "A cachoeira mais alta da Terra", "desc": "O Salto Ángel, na Venezuela, tem 979 metros de queda.",
        "lines": ["A cachoeira mais alta da Terra é cerca de dezenove vezes mais alta que as Cataratas do Niágara.", "É o Salto Ángel, na floresta da Venezuela. A água despenca novecentos e setenta e nove metros.", "Ela cai da beira de uma enorme montanha de topo plano chamada tepui, e cai de tão alto que boa parte vira névoa.", "Seu nome vem de um piloto americano, Jimmie Angel, que sobrevoou a cachoeira em 1933.", "Na língua pemón, ela se chama Kerepakupai Merú: a cachoeira do lugar mais profundo.", "Você ficaria embaixo da cachoeira mais alta do mundo?"]},
 "hi": {"title": "धरती का सबसे ऊँचा झरना", "desc": "वेनेज़ुएला का एंजेल फ़ॉल्स 979 मीटर ऊँचा है।",
        "lines": ["धरती का सबसे ऊँचा झरना नियाग्रा फ़ॉल्स से लगभग उन्नीस गुना ऊँचा है।", "यह है वेनेज़ुएला के वर्षावन में एंजेल फ़ॉल्स। इसका पानी नौ सौ उनासी मीटर नीचे गिरता है।", "यह टेपुई नाम के एक विशाल सपाट चोटी वाले पहाड़ के किनारे से गिरता है, और इतनी ऊँचाई से गिरता है कि ज़्यादातर पानी धुंध बन जाता है।", "इसका अंग्रेज़ी नाम एक अमेरिकी पायलट जिमी एंजेल से आया, जिसने उन्नीस सौ तैंतीस में इसके ऊपर से उड़ान भरी।", "स्थानीय पेमोन भाषा में इसे केरेपाकुपाई मेरू कहते हैं: सबसे गहरी जगह का झरना।", "क्या आप दुनिया के सबसे ऊँचे झरने के नीचे खड़े होना चाहेंगे?"]},
 "id": {"title": "Air Terjun Tertinggi di Bumi", "desc": "Air Terjun Angel di Venezuela tingginya 979 meter.",
        "lines": ["Air terjun tertinggi di Bumi sekitar sembilan belas kali lebih tinggi dari Air Terjun Niagara.", "Itulah Air Terjun Angel, di hutan hujan Venezuela. Airnya jatuh sembilan ratus tujuh puluh sembilan meter.", "Airnya tumpah dari tepi gunung raksasa berpuncak datar yang disebut tepui, dan jatuh begitu jauh hingga sebagian besar berubah jadi kabut.", "Nama Inggrisnya berasal dari pilot Amerika, Jimmie Angel, yang terbang di atasnya pada 1933.", "Dalam bahasa Pemón, namanya Kerepakupai Merú: air terjun dari tempat terdalam.", "Maukah kamu berdiri di bawah air terjun tertinggi di Bumi?"]},
 "fr": {"title": "La plus haute cascade du monde", "desc": "Le Salto Ángel, au Venezuela, chute de 979 mètres."},
 "de": {"title": "Der höchste Wasserfall der Erde", "desc": "Der Salto Ángel in Venezuela stürzt 979 Meter in die Tiefe."},
 "ar": {"title": "أعلى شلال على وجه الأرض", "desc": "يسقط شلال آنجل في فنزويلا من ارتفاع 979 مترًا."},
 "ja": {"title": "世界一高い滝", "desc": "ベネズエラのエンジェルフォールの落差は979メートル。"}}
NARRATOR = "eric"  # voice A/B test
setup(globals(), slug="atlas-053-angel-falls", title=META["title"], seed=253, music=[(0, "wonder"), (3, "curious")], emphasis={"Angel", "Niagara", "tallest", "Venezuela"})
