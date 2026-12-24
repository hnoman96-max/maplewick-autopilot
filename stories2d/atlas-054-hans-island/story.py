"""THE 'WHISKY WAR' OVER HANS ISLAND. Atlas of Why (Short).

Facts: Hans Island (Tartupaluk), ~1.3 km2, lies in the Nares Strait between Ellesmere Island (Canada) and Greenland
(Denmark); both claimed it after the 1973 boundary treaty left it out; from 1984 officials from each side visited,
planted flags and left bottles (Canadian whisky, Danish schnapps), nicknamed the 'Whisky War'; on 14 June 2022 the
two countries agreed to split the island roughly in half, giving Canada and Denmark a land border (Government of
Canada; Wikipedia 'Hans Island').
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas"))
from maps import PAL  # noqa: E402
from short_kit import setup  # noqa: E402

O, Y, B, G, R = PAL["hl"], PAL["hl2"], "#4fb3ff", "#7bd88f", "#ff6b6b"
W = "#ffffff"
HANS = (-66.46, 80.83)
S = [
    ("For almost forty years, Canada and Denmark fought over an island. With whisky.",
     {"cam": [(-50, 70, 1.2), (-66.5, 80.8, 6.0)], "move": 2.4, "hl": {"CAN": (R, 230), "GRL": (B, 230)}, "dots": [(*HANS, Y, 2.0)], "snow": True}),
    ("It's Hans Island, a bare rock between Canada and Greenland, smaller than one and a half square kilometers.",
     {"cam": (-66.5, 80.8, 16.0), "hl": {"CAN": (R, 230), "GRL": (B, 230)}, "dots": [(*HANS, Y, 0.0)], "labels": [(-66.46, 81.0, "Hans Island", 0.6)], "snow": True}),
    ("Both countries claimed it. So from 1984, each side took turns landing there, raising its flag, and leaving a bottle behind.",
     {"cam": (-66.5, 80.8, 16.0), "hl": {"CAN": (R, 230), "GRL": (B, 230)}, "dots": [(*HANS, Y, 0.0)], "snow": True, "text": [("big", "1984", 1.6, None)]}),
    ("Canada left Canadian whisky. Denmark left Danish schnapps. People called it the Whisky War.",
     {"cam": (-66.5, 80.8, 20.0), "hl": {"CAN": (R, 230), "GRL": (B, 230)}, "dots": [(*HANS, Y, 0.0)], "snow": True, "text": [("pill", "WHISKY", 0.6, R), ("pill", "SCHNAPPS", 2.4, B)]}),
    ("In 2022, they finally agreed to split the island down the middle. Now Canada and Denmark share a land border.",
     {"cam": (-66.5, 80.8, 24.0), "hl": {"CAN": (R, 230), "GRL": (B, 230)}, "lines": [([(-66.48, 80.86), (-66.44, 80.80)], Y, 7, 2.0, 1.2)], "snow": True, "text": [("big", "2022", 0.8, None)]}),
    ("Whisky or schnapps: which would you have left?",
     {"cam": [(-66.5, 80.8, 8.0), (-50, 70, 1.2)], "move": 2.0, "hl": {"CAN": (R, 230), "GRL": (B, 230)}, "snow": True, "text": [("title", "THE WHISKY WAR", 0.2, Y)]}),
]
META = {"title": "The Whisky War Over a Tiny Island",
        "desc": "Canada and Denmark both claimed Hans Island, a bare rock between Ellesmere Island and Greenland. From 1984 each side planted flags and left bottles of whisky or schnapps. In 2022 they split the island, giving the two countries a land border.",
        "sources": "Government of Canada (2022 agreement); Wikipedia ('Hans Island', 'Whisky War').",
        "tags": ["hans island", "whisky war", "canada", "denmark", "greenland", "borders", "geography"],
        "cover": {"line": 3, "off": 3.0, "text": ["A WAR FOUGHT", "WITH WHISKY"], "red": 1, "hl_color": "#ffd166", "clean": True}}
I18N = {
 "es": {"title": "La 'guerra del whisky' por una isla diminuta", "desc": "Canadá y Dinamarca se disputaron la isla Hans durante casi 40 años.",
        "lines": ["Durante casi cuarenta años, Canadá y Dinamarca se pelearon por una isla. Con whisky.", "Es la isla Hans, una roca pelada entre Canadá y Groenlandia, de menos de un kilómetro y medio cuadrado.", "Los dos países la reclamaban. Así que desde 1984, cada uno desembarcaba por turnos, izaba su bandera y dejaba una botella.", "Canadá dejaba whisky canadiense. Dinamarca dejaba aguardiente danés. Lo llamaron la guerra del whisky.", "En 2022 por fin acordaron partir la isla por la mitad. Ahora Canadá y Dinamarca comparten una frontera terrestre.", "¿Whisky o aguardiente? ¿Qué habrías dejado tú?"]},
 "pt": {"title": "A 'guerra do uísque' por uma ilha minúscula", "desc": "Canadá e Dinamarca disputaram a Ilha Hans por quase 40 anos.",
        "lines": ["Por quase quarenta anos, o Canadá e a Dinamarca brigaram por uma ilha. Com uísque.", "É a Ilha Hans, uma rocha pelada entre o Canadá e a Groenlândia, com menos de um quilômetro e meio quadrado.", "Os dois países a reivindicavam. Então, desde 1984, cada lado desembarcava por sua vez, hasteava a bandeira e deixava uma garrafa.", "O Canadá deixava uísque canadense. A Dinamarca deixava aguardente dinamarquesa. Chamaram isso de guerra do uísque.", "Em 2022, finalmente concordaram em dividir a ilha ao meio. Agora o Canadá e a Dinamarca têm uma fronteira terrestre.", "Uísque ou aguardente: o que você teria deixado?"]},
 "hi": {"title": "एक छोटे से द्वीप पर 'व्हिस्की युद्ध'", "desc": "कनाडा और डेनमार्क लगभग 40 साल तक हैंस द्वीप पर दावा करते रहे।",
        "lines": ["लगभग चालीस साल तक कनाडा और डेनमार्क एक द्वीप के लिए लड़ते रहे। व्हिस्की से।", "यह है हैंस द्वीप, कनाडा और ग्रीनलैंड के बीच एक नंगी चट्टान, डेढ़ वर्ग किलोमीटर से भी छोटी।", "दोनों देश इस पर दावा करते थे। इसलिए उन्नीस सौ चौरासी से दोनों बारी-बारी से वहाँ उतरते, अपना झंडा गाड़ते और एक बोतल छोड़ आते।", "कनाडा कनाडाई व्हिस्की छोड़ता था। डेनमार्क डेनिश श्नैप्स छोड़ता था। लोगों ने इसे व्हिस्की युद्ध कहा।", "दो हज़ार बाईस में आख़िरकार उन्होंने द्वीप को बीच से बाँटने पर सहमति की। अब कनाडा और डेनमार्क की एक ज़मीनी सीमा है।", "व्हिस्की या श्नैप्स: आप क्या छोड़कर आते?"]},
 "id": {"title": "Perang Wiski demi Pulau Kecil", "desc": "Kanada dan Denmark memperebutkan Pulau Hans selama hampir 40 tahun.",
        "lines": ["Selama hampir empat puluh tahun, Kanada dan Denmark berebut sebuah pulau. Dengan wiski.", "Itulah Pulau Hans, batu gundul di antara Kanada dan Greenland, luasnya kurang dari satu setengah kilometer persegi.", "Kedua negara mengklaimnya. Jadi sejak 1984, mereka bergantian mendarat di sana, mengibarkan bendera, dan meninggalkan sebotol minuman.", "Kanada meninggalkan wiski Kanada. Denmark meninggalkan schnapps Denmark. Orang menyebutnya Perang Wiski.", "Pada 2022, mereka akhirnya sepakat membelah pulau itu di tengah. Kini Kanada dan Denmark punya perbatasan darat.", "Wiski atau schnapps: mana yang akan kamu tinggalkan?"]},
 "fr": {"title": "La « guerre du whisky » pour une île minuscule", "desc": "Le Canada et le Danemark se sont disputé l'île Hans pendant près de 40 ans."},
 "de": {"title": "Der Whisky-Krieg um eine winzige Insel", "desc": "Kanada und Dänemark stritten fast 40 Jahre um die Hans-Insel."},
 "ar": {"title": "«حرب الويسكي» على جزيرة صغيرة", "desc": "تنازعت كندا والدنمارك على جزيرة هانز قرابة 40 عامًا."},
 "ja": {"title": "小さな島をめぐる「ウイスキー戦争」", "desc": "カナダとデンマークは約40年間ハンス島の領有を争った。"}}
NARRATOR = "eric"  # voice A/B test
setup(globals(), slug="atlas-054-hans-island", title=META["title"], seed=254, music=[(0, "curious"), (4, "drive")], emphasis={"whisky", "Hans", "Canada", "Denmark"})
