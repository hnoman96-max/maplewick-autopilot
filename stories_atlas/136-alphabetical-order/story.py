"""Common English country names in alphabetical order: Australia-Austria; Fiji-Finland-France; Iceland-India-Indonesia; Iran-Iraq (real neighbours); Niger-Nigeria and Zambia-Zimbabwe (real neighbours); United Arab Emirates-United Kingdom-United States-Uruguay.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("What if every country had to live in alphabetical order?", one("USA", "MOVE WHERE?!", "shock", w=1000, say_at=-0.35)),
 line("America gets two new neighbors. Uruguay on one side, and the United Kingdom on the other.", trio(ch("URY", "HI!", at="@uruguay", say_at="@on one", h=300), ch("USA", mood="shock"), ch("GBR", "HELLO\nAGAIN.", "smug", at="@united", say_at="@on the"), row=True)),
 line("Australia finally lives next to Austria. The mailman is crying.", duo(ch("AUS", "WRONG HOUSE!", at=0, say_at="@mailman"), ch("AUT", mood="shock", at="@austria")), pill("AUSTRALIA + AUSTRIA", "@austria")),
 line("India lands between Iceland and Indonesia. Iceland is already melting.", trio(ch("ISL", "SO HOT!", "shock", at="@iceland", say_at="@melting"), ch("IND"), ch("IDN", mood="smug", at="@indonesia"), row=True)),
 line("Finland gets Fiji on one side, and France on the other.", trio(ch("FJI", at="@fiji"), ch("FIN", "BEACH AND\nCHEESE!", "happy", say_at="@other"), ch("FRA", mood="smug", at="@france"), row=True)),
 line("Iran and Iraq check the list. Nothing changed. They're still neighbors.", duo(ch("IRN", "OH.", "sad", say_at="@nothing"), ch("IRQ", "HI. AGAIN.", "smug", say_at="@they're"))),
 line("And Zimbabwe lives at the very end of the street, right after Zambia. As always.", duo(ch("ZMB", at="@zambia"), ch("ZWE", "LAST AGAIN?!", "angry", say_at="@as always"))),
 line("So who are your two new neighbors? Check the alphabet, and tell us.", trio(ch("CAN", at=0.1), ch("BRA", at=0.3), ch("DEU", at=0.5)), title("WHO'S NEXT TO YOU?"), cam(10, 25, 500)),
]
HOOK = ["COUNTRIES IN", "A TO Z ORDER"]
META = meta("What If Countries Lived in ALPHABETICAL Order?", "The USA gets the United Kingdom and Uruguay as neighbors, Australia finally lives next to Austria, and Iceland starts melting. Who would live next to you? Order by common English names.", "UN member list, common English names.", ["alphabetical order", "what if", "every country", "country names", "funny geography", "country characters"], ["COUNTRIES", "A TO Z"], (2, 3.2))
I18N = names(es=("¿Y si los países vivieran en orden ALFABÉTICO?", "Australia por fin vive al lado de Austria. (Nombres en inglés)"), pt=("E se os países vivessem em ordem ALFABÉTICA?", "A Austrália finalmente mora ao lado da Áustria. (Nomes em inglês)"), hi=("अगर देश वर्णमाला के क्रम में रहते तो?", "ऑस्ट्रेलिया आखिरकार ऑस्ट्रिया के बगल में। (नाम अंग्रेज़ी में)"), id=("Bagaimana Jika Negara Urut ABJAD?", "Australia akhirnya bertetangga dengan Austria. (Nama Inggris)"), fr=("Et si les pays vivaient par ordre ALPHABÉTIQUE ?", "L'Australie habite enfin à côté de l'Autriche. (Noms en anglais)"), de=("Was, wenn Länder ALPHABETISCH wohnen würden?", "Australien wohnt endlich neben Österreich. (Englische Namen)"))
go(globals(), "136-alphabetical-order")
