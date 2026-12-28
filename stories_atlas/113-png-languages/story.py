"""This Country Speaks 840 LANGUAGES. Atlas of Why (Short).

Facts (coordinates and distances calculated from map data 2026-12-28; sources looked up the same day):
840 living languages, more than 10% of the world's 7,000+ (Ethnologue; Guinness; Our World in Data 2025); 8.8-9.1 million people = about one language per 11,000 people; mountains and forest kept groups apart, linguists still debate the causes (Omniglot; Language Log).
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R, W = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b", "#ffffff"


def lat(y, a, b, at=0.3, dur=1.4, col=Y):
    """latitude line from longitude a to b"""
    return ([(a + (b - a) * i / 40, y) for i in range(41)], col, 7, at, dur)


def lon(x, a, b, at=0.3, dur=1.4, col=Y):
    """longitude line from latitude a to b"""
    return ([(x, a + (b - a) * i / 40) for i in range(41)], col, 7, at, dur)


S = [
 ("More than one in ten of the world's languages is spoken in this one country.", {"flat": {"cam": [(146, -10, 900), (147, -6.5, 1900)], "move": 1.8}, "hl": {"PNG": (O, 250)}}),
 ("It's Papua New Guinea. People here speak around eight hundred and forty languages.", {"flat": {"cam": (147.5, -6.5, 2500)}, "hl": {"PNG": (O, 250)}, "text": [("big", "840", 2.2, Y), ("sub", "languages", 2.4, W)]}),
 ("That's about one language for every eleven thousand people.", {"flat": {"cam": [(147, -6.5, 2100), (144, -6, 3400)], "move": 3.2}, "hl": {"PNG": (O, 250)}, "dots": [(141.8, -4.0, B, 0.2), (143.6, -5.6, G, 0.5), (142.9, -7.6, Y, 0.8), (145.2, -5.4, R, 1.1), (144.4, -7.2, B, 1.4), (146.4, -6.6, G, 1.7), (145.9, -7.9, Y, 2.0), (144.2, -4.3, R, 2.3)], "text": [("pill", "1 PER 11,000 PEOPLE", 1.2, Y)]}),
 ("Steep mountains and thick forest kept many groups apart, so their languages grew apart too.", {"cam": [(145, -6, 4.5), (145, -6, 7.0)], "move": 5.0, "hl": {"PNG": (O, 250)}, "text": [("pill", "MOUNTAINS AND FOREST", 0.4, G)]}),
 ("How many languages do you speak?", {"cam": [(146, -6, 3.0), (140, 0, 1.05)], "move": 2.2, "hl": {"PNG": (O, 250)}, "text": [("title", "HOW MANY?", 0.1, Y)]}),
]
META = {'title': 'This Country Speaks 840 LANGUAGES', 'desc': 'Papua New Guinea has around 840 living languages, more than one in ten of all the languages on Earth, for about nine million people. Mountains and forest are a big part of the reason, though linguists still debate the rest. Dots on the map are only an illustration.', 'sources': 'Ethnologue; Guinness World Records; Our World in Data (2025); Omniglot.', 'tags': ['papua new guinea', 'languages', 'linguistics', 'oceania', 'world records'], 'cover': {'line': 0, 'off': 2.4, 'text': ['1 COUNTRY,', '840 LANGUAGES'], 'red': 1, 'hl_color': '#ffd166', 'clean': True}}
I18N = {'es': {'title': 'Este país habla 840 IDIOMAS', 'desc': 'Papúa Nueva Guinea tiene más de uno de cada diez idiomas del mundo.', 'lines': ['Más de uno de cada diez idiomas del mundo se habla en este único país.', 'Es Papúa Nueva Guinea. Aquí se hablan unos ochocientos cuarenta idiomas.', 'Es más o menos un idioma por cada once mil personas.', 'Las montañas y la selva densa mantuvieron separados a muchos grupos, y sus idiomas también se separaron.', '¿Cuántos idiomas hablas tú?']}, 'pt': {'title': 'Este país fala 840 LÍNGUAS', 'desc': 'Papua-Nova Guiné tem mais de uma em cada dez línguas do mundo.', 'lines': ['Mais de uma em cada dez línguas do mundo é falada neste único país.', 'É Papua-Nova Guiné. Aqui se falam cerca de oitocentas e quarenta línguas.', 'É mais ou menos uma língua para cada onze mil pessoas.', 'Montanhas íngremes e mata fechada mantiveram muitos grupos separados, e suas línguas também se separaram.', 'Quantas línguas você fala?']}, 'hi': {'title': 'इस देश में 840 भाषाएँ बोली जाती हैं', 'desc': 'पापुआ न्यू गिनी में दुनिया की दस में से एक से ज़्यादा भाषाएँ हैं।', 'lines': ['दुनिया की हर दस में से एक से ज़्यादा भाषा इसी एक देश में बोली जाती है।', 'यह पापुआ न्यू गिनी है। यहाँ लोग लगभग आठ सौ चालीस भाषाएँ बोलते हैं।', 'यानी लगभग हर ग्यारह हज़ार लोगों पर एक भाषा।', 'खड़े पहाड़ों और घने जंगल ने कई समूहों को अलग रखा, इसलिए उनकी भाषाएँ भी अलग होती गईं।', 'आप कितनी भाषाएँ बोलते हैं?']}, 'id': {'title': 'Negara ini punya 840 BAHASA', 'desc': 'Papua Nugini memiliki lebih dari sepersepuluh bahasa dunia.', 'lines': ['Lebih dari satu dari sepuluh bahasa di dunia dituturkan di satu negara ini.', 'Ini Papua Nugini. Orang di sini memakai sekitar delapan ratus empat puluh bahasa.', 'Itu kira-kira satu bahasa untuk setiap sebelas ribu orang.', 'Pegunungan curam dan hutan lebat memisahkan banyak kelompok, sehingga bahasa mereka pun makin berbeda.', 'Kamu bisa berapa bahasa?']}, 'fr': {'title': 'Ce pays parle 840 LANGUES', 'desc': 'Ce pays parle 840 LANGUES.'}, 'de': {'title': 'In diesem Land spricht man 840 SPRACHEN', 'desc': 'In diesem Land spricht man 840 SPRACHEN.'}, 'ar': {'title': 'هذا البلد يتحدث 840 لغة', 'desc': 'هذا البلد يتحدث 840 لغة.'}, 'ja': {'title': '840の言語が話される国', 'desc': '840の言語が話される国.'}}
NARRATOR = "eric"
HOOK = META["cover"]["text"]
setup(globals(), slug="atlas-113-png-languages", title=META["title"], seed=313, music=[(0, "curious"), (3, "wonder")], emphasis={"one", "ten", "languages", "eleven"})
