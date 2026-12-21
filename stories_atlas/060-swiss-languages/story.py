"""SWITZERLAND HAS FOUR NATIONAL LANGUAGES. Atlas of Why (Short).

Facts: Switzerland has four national languages: German (~62% main language), French (~23%), Italian (~8%) and Romansh
(~0.5%) (Swiss Federal Statistical Office, 2021-22); the language regions follow its neighbours: German in the north
and east, French in the west, Italian in Ticino in the south, Romansh in parts of Graubunden; Romansh became a national
language in 1938; there is no single 'Swiss' language.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
S = [
    ("There's no such thing as the Swiss language. Switzerland has four.",
     {"cam": [(8, 47, 2.0), (8.2, 46.8, 14.0)], "move": 2.4, "hl": {"CHE": (R, 255)}}),
    ("In the north and east, most people speak German. That's about six in ten Swiss.",
     {"cam": (8.2, 46.8, 16.0), "hl": {"CHE": (R, 200), "DEU": (Y, 230), "AUT": (Y, 230)}, "text": [("big", "~62%", 0.8, Y), ("sub", "German", 1.1, None)]}),
    ("In the west, it's French, next to France. In the south, it's Italian, next to Italy.",
     {"cam": (8.2, 46.6, 16.0), "hl": {"CHE": (R, 200), "FRA": (B, 230), "ITA": (G, 230)}, "text": [("pill", "FRENCH ~23%", 0.6, B), ("pill", "ITALIAN ~8%", 3.0, G)]}),
    ("And in the mountains of the east, a small number of people speak Romansh, a language that grew out of Latin.",
     {"cam": (9.6, 46.7, 26.0), "hl": {"CHE": (R, 230)}, "dots": [(9.5, 46.7, O, 0.6)], "text": [("pill", "ROMANSH ~0.5%", 1.6, O)]}),
    ("All four are national languages. Even banknotes and passports carry several of them.",
     {"cam": (8.2, 46.8, 14.0), "hl": {"CHE": (R, 255)}, "text": [("big", "4", 0.6, Y), ("sub", "national languages", 0.9, None)]}),
    ("How many languages do you speak?",
     {"cam": [(8.2, 46.8, 14.0), (8, 47, 2.0)], "move": 2.0, "hl": {"CHE": (R, 255)}, "text": [("title", "4 LANGUAGES, 1 COUNTRY", 0.2, Y)]}),
]
META = {"title": "Switzerland Has Four National Languages",
        "desc": "There is no single Swiss language. German is the main language of about 62% of people, French about 23%, Italian about 8% and Romansh about 0.5%. Each region speaks the language of the neighbour beside it.",
        "sources": "Swiss Federal Statistical Office (languages); Britannica ('Switzerland').",
        "tags": ["switzerland", "languages", "romansh", "swiss german", "europe", "geography"],
        "cover": {"line": 0, "off": 2.4, "text": ["1 COUNTRY", "4 LANGUAGES"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Suiza tiene cuatro idiomas nacionales", "desc": "En Suiza se hablan alemán, francés, italiano y romanche.",
        "lines": ["No existe el idioma suizo. Suiza tiene cuatro.", "En el norte y el este, la mayoría habla alemán. Son unos seis de cada diez suizos.", "En el oeste se habla francés, junto a Francia. En el sur, italiano, junto a Italia.", "Y en las montañas del este, un pequeño número de personas habla romanche, una lengua nacida del latín.", "Los cuatro son idiomas nacionales. Hasta los billetes y los pasaportes llevan varios de ellos.", "¿Cuántos idiomas hablas tú?"]},
 "pt": {"title": "A Suíça tem quatro idiomas nacionais", "desc": "Na Suíça se fala alemão, francês, italiano e romanche.",
        "lines": ["Não existe língua suíça. A Suíça tem quatro.", "No norte e no leste, a maioria fala alemão. São uns seis em cada dez suíços.", "No oeste, é francês, ao lado da França. No sul, é italiano, ao lado da Itália.", "E nas montanhas do leste, um pequeno número de pessoas fala romanche, uma língua que nasceu do latim.", "As quatro são línguas nacionais. Até as notas de dinheiro e os passaportes trazem várias delas.", "Quantas línguas você fala?"]},
 "hi": {"title": "स्विट्ज़रलैंड की चार राष्ट्रीय भाषाएँ हैं", "desc": "स्विट्ज़रलैंड में जर्मन, फ़्रेंच, इतालवी और रोमांश बोली जाती हैं।",
        "lines": ["स्विस भाषा जैसी कोई चीज़ नहीं है। स्विट्ज़रलैंड की चार भाषाएँ हैं।", "उत्तर और पूर्व में ज़्यादातर लोग जर्मन बोलते हैं। यानी हर दस में से लगभग छह स्विस।", "पश्चिम में, फ़्रांस के पास, फ़्रेंच बोली जाती है। दक्षिण में, इटली के पास, इतालवी।", "और पूर्व के पहाड़ों में कुछ ही लोग रोमांश बोलते हैं, जो लैटिन से निकली एक भाषा है।", "चारों राष्ट्रीय भाषाएँ हैं। नोटों और पासपोर्ट पर भी इनमें से कई भाषाएँ लिखी होती हैं।", "आप कितनी भाषाएँ बोलते हैं?"]},
 "id": {"title": "Swiss Punya Empat Bahasa Nasional", "desc": "Di Swiss digunakan bahasa Jerman, Prancis, Italia, dan Romansh.",
        "lines": ["Tidak ada yang namanya bahasa Swiss. Swiss punya empat.", "Di utara dan timur, kebanyakan orang berbahasa Jerman. Sekitar enam dari sepuluh orang Swiss.", "Di barat, bahasa Prancis, dekat Prancis. Di selatan, bahasa Italia, dekat Italia.", "Dan di pegunungan timur, sejumlah kecil orang berbahasa Romansh, bahasa yang tumbuh dari bahasa Latin.", "Keempatnya bahasa nasional. Bahkan uang kertas dan paspornya memuat beberapa bahasa itu.", "Berapa bahasa yang kamu kuasai?"]},
 "fr": {"title": "La Suisse a quatre langues nationales", "desc": "En Suisse, on parle allemand, français, italien et romanche."},
 "de": {"title": "Die Schweiz hat vier Landessprachen", "desc": "In der Schweiz spricht man Deutsch, Französisch, Italienisch und Rätoromanisch."},
 "ar": {"title": "لسويسرا أربع لغات وطنية", "desc": "يتحدث السويسريون الألمانية والفرنسية والإيطالية والرومانشية."},
 "ja": {"title": "スイスには国語が4つある", "desc": "スイスではドイツ語、フランス語、イタリア語、ロマンシュ語が話される。"}}
setup(globals(), slug="atlas-060-swiss-languages", title=META["title"], seed=260, music=[(0, "curious"), (3, "wonder")], emphasis={"Switzerland", "four", "German", "Romansh"})
