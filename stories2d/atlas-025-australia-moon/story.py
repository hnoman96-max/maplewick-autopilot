"""AUSTRALIA IS WIDER THAN THE MOON. Atlas of Why (Short).

Facts: mainland Australia spans ~4,000 km east-west; the Moon's diameter is ~3,474-3,476 km (NASA via Snopes; The
Conversation), so Australia is wider by roughly 500 km on a straight line (Snopes notes it compares a flat span with a
sphere). Australia ~7.69M km2 land; the Moon's surface area ~38M km2.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B = PAL["hl"], PAL["hl2"], "#4fb3ff"
AU = {"AUS": ("#e3b26a", 255)}
MOON = (133.5, -25.5, 1737, "#d8dde6")
WIDTH = [([(113.2, -25.5), (153.6, -25.5)], Y, 6, 0.4, 1.4)]
S = [
    ("Australia is wider than the Moon.",
     {"cam": [(100, -10, 1.0), (133.5, -26, 2.0)], "move": 2.0, "hl": AU, "text": [("title", "WIDER THAN THE MOON?", 1.6, Y)]}),
    ("From east to west, mainland Australia stretches about four thousand kilometers.",
     {"cam": (133.5, -26, 2.0), "hl": AU, "lines": WIDTH, "text": [("big", "~4,000 km", 1.2, Y)]}),
    ("The Moon is only about three thousand five hundred kilometers across.",
     {"cam": (133.5, -26, 2.0), "hl": AU, "circle": MOON, "text": [("big", "3,474 km", 1.0, "#d8dde6"), ("sub", "the Moon, edge to edge", 1.3, None)]}),
    ("So if you could lay the Moon flat on top of Australia, the country would stick out on both sides.",
     {"cam": (133.5, -26, 2.0), "hl": AU, "circle": MOON, "lines": WIDTH}),
    ("Of course, the Moon is a ball, so it has far more surface. But edge to edge, Australia wins.",
     {"cam": (133.5, -26, 2.0), "hl": AU, "circle": MOON, "text": [("pill", "EDGE TO EDGE: AUSTRALIA WINS", 1.8, Y)]}),
    ("Did you know Australia was that big?",
     {"cam": [(133.5, -26, 2.0), (100, -10, 1.0)], "move": 2.0, "hl": AU, "text": [("title", "AUSTRALIA > MOON", 0.2, Y)]}),
]
META = {"title": "Australia Is Wider Than the Moon",
        "desc": "Mainland Australia is about 4,000 km wide from east to west. The Moon is about 3,474 km across. Edge to edge, Australia wins, though the Moon, being a ball, has far more surface area.",
        "sources": "NASA Moon facts (diameter ~3,475 km); Snopes, 'Is Australia wider than the Moon?'; The Conversation, 'How big is the Moon?'.",
        "tags": ["australia", "moon", "australia wider than the moon", "size comparison", "geography facts"],
        "cover": {"line": 3, "off": 1.6, "text": ["AUSTRALIA IS", "WIDER THAN THE MOON"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Australia es más ancha que la Luna", "desc": "Australia mide unos 4.000 km de este a oeste; la Luna, unos 3.474 km de diámetro.",
        "lines": ["Australia es más ancha que la Luna.", "De este a oeste, la Australia continental mide unos cuatro mil kilómetros.", "La Luna mide solo unos tres mil quinientos kilómetros de lado a lado.", "Así que si pudieras poner la Luna plana sobre Australia, el país sobresaldría por ambos lados.", "Claro que la Luna es una esfera, así que tiene mucha más superficie. Pero de borde a borde, gana Australia.", "¿Sabías que Australia era tan grande?"]},
 "pt": {"title": "A Austrália é mais larga que a Lua", "desc": "A Austrália tem cerca de 4.000 km de leste a oeste; a Lua tem cerca de 3.474 km de diâmetro.",
        "lines": ["A Austrália é mais larga que a Lua.", "De leste a oeste, a Austrália continental tem cerca de quatro mil quilômetros.", "A Lua tem só cerca de três mil e quinhentos quilômetros de um lado ao outro.", "Então, se você pudesse colocar a Lua deitada sobre a Austrália, o país sobraria dos dois lados.", "Claro, a Lua é uma bola, então tem muito mais superfície. Mas de ponta a ponta, a Austrália ganha.", "Você sabia que a Austrália era tão grande?"]},
 "hi": {"title": "ऑस्ट्रेलिया चाँद से भी चौड़ा है", "desc": "ऑस्ट्रेलिया पूर्व से पश्चिम लगभग 4,000 किमी चौड़ा है; चाँद का व्यास लगभग 3,474 किमी है।",
        "lines": ["ऑस्ट्रेलिया चाँद से भी ज़्यादा चौड़ा है।", "पूर्व से पश्चिम तक, मुख्य ऑस्ट्रेलिया लगभग चार हज़ार किलोमीटर फैला है।", "चाँद एक किनारे से दूसरे किनारे तक सिर्फ़ लगभग साढ़े तीन हज़ार किलोमीटर का है।", "यानी अगर आप चाँद को ऑस्ट्रेलिया के ऊपर सपाट रख सकें, तो देश दोनों तरफ़ से बाहर निकल आएगा।", "बेशक चाँद एक गोला है, इसलिए उसकी सतह कहीं ज़्यादा है। लेकिन किनारे से किनारे तक, ऑस्ट्रेलिया जीतता है।", "क्या आप जानते थे कि ऑस्ट्रेलिया इतना बड़ा है?"]},
 "id": {"title": "Australia Lebih Lebar dari Bulan", "desc": "Australia sekitar 4.000 km dari timur ke barat; diameter Bulan sekitar 3.474 km.",
        "lines": ["Australia lebih lebar dari Bulan.", "Dari timur ke barat, daratan Australia membentang sekitar empat ribu kilometer.", "Bulan hanya sekitar tiga ribu lima ratus kilometer dari ujung ke ujung.", "Jadi kalau Bulan bisa diletakkan rata di atas Australia, negara itu akan menonjol di kedua sisinya.", "Tentu, Bulan berbentuk bola, jadi permukaannya jauh lebih luas. Tapi dari ujung ke ujung, Australia menang.", "Tahukah kamu Australia sebesar itu?"]},
 "fr": {"title": "L'Australie est plus large que la Lune", "desc": "L'Australie fait environ 4 000 km d'est en ouest ; la Lune, environ 3 474 km de diamètre."},
 "de": {"title": "Australien ist breiter als der Mond", "desc": "Australien ist von Ost nach West rund 4.000 km breit, der Mond hat etwa 3.474 km Durchmesser."},
 "ar": {"title": "أستراليا أعرض من القمر", "desc": "يبلغ عرض أستراليا نحو 4000 كم من الشرق إلى الغرب، بينما يبلغ قطر القمر نحو 3474 كم."},
 "ja": {"title": "オーストラリアは月より幅が広い", "desc": "オーストラリア本土は東西約4000km、月の直径は約3474km。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-025-australia-moon", title=META["title"], seed=225, music=[(0, "curious"), (3, "wonder")], emphasis={"Moon", "Australia", "wider", "four"})
