"""CANADA HAS MOST OF THE WORLD'S LAKES. Atlas of Why (Short).

Facts: the HydroLAKES global database (Messager et al., Nature Communications, 2016) mapped about 1.42 million lakes
of 10 hectares or more; about 62% of them are in Canada (~880,000); the cause is the last ice age, when ice sheets
scoured hollows into the Canadian Shield; Canada's largest lake entirely within the country is Great Bear Lake.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
S = [
    ("More than half of all the lakes on Earth are in one country. Canada.",
     {"cam": [(-100, 50, 1.0), (-95, 58, 1.8)], "move": 2.2, "hl": {"CAN": (R, 230)}}),
    ("A global study counted every lake bigger than about fourteen football fields, and found around one point four million.",
     {"cam": (-95, 58, 1.8), "hl": {"CAN": (R, 230)}, "text": [("big", "~1.4M", 2.4, B), ("sub", "lakes on Earth", 2.7, None)]}),
    ("About sixty-two percent of them are in Canada. Nearly nine hundred thousand lakes.",
     {"cam": (-95, 58, 1.8), "hl": {"CAN": (R, 230)}, "text": [("big", "~62%", 0.8, Y), ("sub", "in Canada", 1.1, None)]}),
    ("Why? The last ice age. Giant ice sheets ground across the land, scraping out millions of hollows in the hard rock.",
     {"cam": (-85, 58, 2.4), "hl": {"CAN": (W, 230)}, "snow": True, "text": [("pill", "CARVED BY ICE", 1.4, B)]}),
    ("When the ice melted, those hollows filled with water, and stayed that way.",
     {"cam": (-95, 60, 2.8), "hl": {"CAN": (R, 230)}, "text": [("pill", "MELTWATER LAKES", 1.2, B)]}),
    ("How many lakes have you swum in?",
     {"cam": [(-95, 58, 1.8), (-100, 50, 1.0)], "move": 2.0, "hl": {"CAN": (R, 230)}, "text": [("title", "THE LAND OF LAKES", 0.2, Y)]}),
]
META = {"title": "Canada Has Most of the World's Lakes",
        "desc": "A global survey of lakes larger than 10 hectares counted about 1.42 million, and roughly 62% of them are in Canada. Ice-age glaciers scraped hollows into the rock, and meltwater filled them.",
        "sources": "Messager et al., 'Estimating the volume and age of water stored in global lakes', Nature Communications (2016) - HydroLAKES; Natural Resources Canada.",
        "tags": ["canada", "lakes", "canada lakes", "ice age", "canadian shield", "geography"],
        "cover": {"line": 2, "off": 1.6, "text": ["62% OF ALL LAKES", "ARE HERE"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "Canadá tiene la mayoría de los lagos del mundo", "desc": "Cerca del 62 % de los lagos de más de 10 hectáreas están en Canadá.",
        "lines": ["Más de la mitad de los lagos de la Tierra están en un solo país. Canadá.", "Un estudio global contó todos los lagos de más de unos catorce campos de fútbol, y encontró alrededor de un millón cuatrocientos mil.", "Cerca del sesenta y dos por ciento están en Canadá. Casi novecientos mil lagos.", "¿Por qué? La última edad de hielo. Enormes capas de hielo arrasaron la tierra y excavaron millones de huecos en la roca dura.", "Cuando el hielo se derritió, esos huecos se llenaron de agua, y así se quedaron.", "¿En cuántos lagos has nadado?"]},
 "pt": {"title": "O Canadá tem a maioria dos lagos do mundo", "desc": "Cerca de 62% dos lagos com mais de 10 hectares ficam no Canadá.",
        "lines": ["Mais da metade dos lagos da Terra fica em um só país. O Canadá.", "Um estudo global contou todos os lagos maiores que uns catorze campos de futebol, e achou cerca de um milhão e quatrocentos mil.", "Cerca de sessenta e dois por cento deles estão no Canadá. Quase novecentos mil lagos.", "Por quê? A última era do gelo. Enormes camadas de gelo rasparam a terra e cavaram milhões de buracos na rocha dura.", "Quando o gelo derreteu, esses buracos se encheram de água, e ficaram assim.", "Em quantos lagos você já nadou?"]},
 "hi": {"title": "दुनिया की ज़्यादातर झीलें कनाडा में हैं", "desc": "10 हेक्टेयर से बड़ी झीलों में से लगभग 62% कनाडा में हैं।",
        "lines": ["धरती की आधी से ज़्यादा झीलें एक ही देश में हैं। कनाडा में।", "एक वैश्विक अध्ययन ने लगभग चौदह फ़ुटबॉल मैदानों से बड़ी हर झील गिनी, और लगभग चौदह लाख झीलें पाईं।", "इनमें से लगभग बासठ प्रतिशत कनाडा में हैं। लगभग नौ लाख झीलें।", "क्यों? पिछला हिमयुग। विशाल बर्फ़ की चादरें ज़मीन पर घिसटती गईं और कठोर चट्टानों में लाखों गड्ढे खोद दिए।", "जब बर्फ़ पिघली, तो ये गड्ढे पानी से भर गए, और वैसे ही रह गए।", "आपने कितनी झीलों में तैराकी की है?"]},
 "id": {"title": "Kanada Punya Sebagian Besar Danau di Dunia", "desc": "Sekitar 62% danau berukuran lebih dari 10 hektare ada di Kanada.",
        "lines": ["Lebih dari separuh danau di Bumi ada di satu negara. Kanada.", "Sebuah studi global menghitung semua danau yang lebih besar dari sekitar empat belas lapangan sepak bola, dan menemukan sekitar satu koma empat juta.", "Sekitar enam puluh dua persennya ada di Kanada. Hampir sembilan ratus ribu danau.", "Kenapa? Zaman es terakhir. Lapisan es raksasa menggerus daratan dan mengeruk jutaan cekungan di batuan keras.", "Saat es mencair, cekungan itu terisi air, dan tetap begitu sampai sekarang.", "Sudah berapa danau yang pernah kamu renangi?"]},
 "fr": {"title": "Le Canada possède la plupart des lacs du monde", "desc": "Environ 62 % des lacs de plus de 10 hectares se trouvent au Canada."},
 "de": {"title": "Kanada hat die meisten Seen der Welt", "desc": "Rund 62 % aller Seen über 10 Hektar liegen in Kanada."},
 "ar": {"title": "كندا تضم معظم بحيرات العالم", "desc": "نحو 62% من البحيرات التي تزيد على 10 هكتارات تقع في كندا."},
 "ja": {"title": "世界の湖の大半はカナダにある", "desc": "10ヘクタール以上の湖の約62%がカナダにある。"}}
NARRATOR = "eric"  # recorded in the original channel voice
setup(globals(), slug="atlas-046-canada-lakes", title=META["title"], seed=246, music=[(0, "wonder"), (3, "curious")], emphasis={"Canada", "lakes", "ice", "percent"})
