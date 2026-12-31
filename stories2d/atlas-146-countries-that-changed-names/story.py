"""Turkiye: UN registered the new name in June 2022; the state broadcaster TRT World gave the bird as one reason. Siam became Thailand in 1939. Ceylon became Sri Lanka in 1972. Swaziland became Eswatini in April 2018, announced by King Mswati III on his 50th birthday, who said people mixed it up with Switzerland. Upper Volta became Burkina Faso (land of honest/upright people) in 1984.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("This country changed its name, partly because of a bird.", one("TUR", "I'M NOT\nA TURKEY!", "angry", w=1040, say_at=-0.35)),
 line("In twenty twenty-two, Turkey asked the world to call it T\u00fcrkiye.", one("TUR", "MUCH BETTER.", "smug", w=980, say_at="@world"), big("2022", "@twenty")),
 line("Thailand used to be Siam. Yes, like the cats.", one("THA", "MEOW?", "shock", h=800, y=1110, say_at="@like the"), title("SIAM", "@siam")),
 line("Sri Lanka was Ceylon until nineteen seventy-two. The tea never got the message.", one("LKA", "TELL THE TEA!", "happy", h=700, y=1120, say_at="@the tea"), big("CEYLON", "@ceylon", "until 1972")),
 line("Swaziland became Eswatini. The king said people kept mixing it up with Switzerland.", duo(ch("SWZ", "DO YOU SEE\nANY ALPS?!", "angry", say_at="@people"), ch("CHE", "HI!", "shock", at="@switzerland", say_at="@switzerland")), cam(20, 10, 480)),
 line("And Upper Volta became Burkina Faso. It means, land of honest people.", one("BFA", "TRUST ME.", "happy", w=940, y=1080, say_at="@land"), title("HONEST PEOPLE", "@honest")),
 line("If you could rename your country, what would you call it?", trio(ch("USA", at=0.1), ch("GBR", at=0.3, mood="smug"), ch("IND", at=0.5)), title("NEW NAME?"), cam(20, 25, 480)),
]
HOOK = ["COUNTRIES THAT", "CHANGED NAMES"]
META = meta("Countries That CHANGED Their Name", "Turkey became Türkiye, Siam became Thailand, and Swaziland was tired of being mixed up with Switzerland. What would you rename your country?", "United Nations; TRT World; BBC News; Encyclopaedia Britannica.", ["countries that changed names", "turkiye", "eswatini", "siam", "ceylon", "country characters"], ["NOT A", "TURKEY!"], (0, 1.8))
I18N = names(es=("Países que CAMBIARON de nombre", "Turquía, Siam, Ceilán y Suazilandia."), pt=("Países que MUDARAM de nome", "Turquia, Sião, Ceilão e Suazilândia."), hi=("देश जिन्होंने अपना नाम बदला", "तुर्की, सियाम, सीलोन और स्वाज़ीलैंड।"), id=("Negara yang GANTI Nama", "Turki, Siam, Ceylon, dan Swaziland."), fr=("Ces pays ont CHANGÉ de nom", "La Turquie, le Siam, Ceylan et le Swaziland."), de=("Länder, die ihren Namen GEÄNDERT haben", "Die Türkei, Siam, Ceylon und Swasiland."))
go(globals(), "146-countries-that-changed-names")
