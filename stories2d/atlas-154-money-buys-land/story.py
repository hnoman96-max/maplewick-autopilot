"""All land without Antarctica (135.3 million km2 on this map) shared out by GDP 2024 in current US dollars (World Bank, 198 economies). USA 26.4% = 35.8 million km2, Africa today 30.3. China 22.9. Germany 5.80 > India 4.59. Italy 2.92 > Russia 2.67 (84% less than today). Singapore x1,257 = 699,000 km2, Texas 696,000. Singapore today 736 km2, New York City 778 km2 of land. Mongolia 29,000 km2 (98% less), Belgium 30,500. All of Africa together: GDP about 2.9 trillion dollars, Germany 4.75. New opening 2027-01-02: United Arab Emirates 26th of 198 economies, x10.
Free Kokoro voice (queue mode short-free)."""
import json
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from rulekit import *  # noqa: E402,F401,F403

D = json.load(open(os.path.join(GEO_DIR, "scores.json")))
K = shares(D["gdp"])
S = [
 line("What if land belonged to whoever had the most money?", rule(K, 0.1, 2.6), one("SGP", "I'LL TAKE IT!", "smug", w=860, h=620, y=1080, say_at=-0.35), cam(40, 20, 430, 460)),
 line("Dubai is full of gold and supercars. So the Emirates win, right? Not even close. They come twenty-sixth.", one("ARE", "KEEP THE CHANGE.", "smug", w=900, h=740, y=1080, say_at="@so the", mood2=("shock", "@not even"), say2=("26TH?!", "@twenty")), cam(54, 24, 1100), big("26th", "@twenty", col=R)),
 line("Russia shrinks so much, it's smaller than Italy.", sized({"RUS": (290, 1130), "ITA": (790, 1100)}, {"RUS": 2.67, "ITA": 2.92}, 180, RUS=dict(say="NO WAY!", say_at="@smaller", mood="angry"), ITA=dict(mood="happy")), cam(40, 42, 560), big("-84%", "@shrinks", "Russia", R)),
 line("Mongolia loses ninety-eight percent. Now it's about as big as Belgium.", one("MNG", "MY HORSES!", "sad", w=960, h=600, to=(0.16, "@loses", 1.4), say_at="@now"), cam(103, 46, 1300), big("-98%", "@ninety", col=R)),
 line("America gets more than a quarter of the planet. That's bigger than all of Africa.", rule(K, 0.1, 2.0, ["USA"], B), go_to((-98, 38, 620), (-86, 26, 430), 2.6), big("26%", "@quarter", "of all land")),
 line("And all of Africa together gets less land than Germany.", sized({"DEU": (540, 1080)}, {"DEU": 5.8}, 240, DEU=dict(say="UM... SORRY?", say_at="@less", mood="shock")), cam(15, 10, 560), pill("GERMANY > AFRICA", "@less")),
 line("But the craziest one is Singapore. It's smaller than New York City. Now it grows twelve hundred times, and it's as big as Texas.", one("SGP", "YEEHAW!", "happy", w=940, h=640, scale=0.24, to=(4.1, "@grows", 1.3), say_at="@texas"), cam(104, 2, 1500), big("x1,200", "@twelve")),
 line("So is your country rich enough to grow?", rule(K), cam(30, 20, 470, 430), title("GROW OR SHRINK?")),
]
HOOK = ["MONEY", "BUYS LAND"]
META = meta("What If MONEY Bought Land?", "All the land on Earth shared out by money: the bigger the economy, the bigger the country. Russia ends up smaller than Italy, Germany gets more than all of Africa, and Singapore becomes as big as Texas. Does your country grow or shrink?", "World Bank GDP 2024 (current US dollars); own calculation with Natural Earth map data.", ["what if", "money", "gdp", "world map", "singapore", "richest countries", "country characters"], ["MONEY", "= LAND"], (0, 2.0))
I18N = names(es=("¿Y si el DINERO comprara tierra?", "¿Tu país crecería o se encogería?"), pt=("E se o DINHEIRO comprasse terra?", "O seu país cresceria ou encolheria?"), hi=("अगर पैसे से ज़मीन मिलती?", "आपका देश बढ़ता या सिकुड़ता?"), id=("Bagaimana Jika UANG Bisa Membeli Tanah?", "Negaramu membesar atau mengecil?"), fr=("Et si l'ARGENT achetait des terres ?", "Ton pays grandirait-il ou rétrécirait-il ?"), de=("Was, wenn GELD Land kaufen könnte?", "Würde dein Land wachsen oder schrumpfen?"))
go(globals(), "154-money-buys-land", emphasis=('money', 'twenty-sixth', 'Italy', 'ninety-eight', 'Africa', 'Germany', 'Texas', 'rich'))
