"""Own-language names: Deutschland, Suomi, Nihon/Nippon (origin of the sun), Magyarorszag, Misr, Sakartvelo; Constitution of India, article 1: "India, that is Bharat".
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("Germany doesn't call itself Germany. You've been using the wrong name.", one("DEU", "WHO'S\nGERMANY?", "shock", h=860, y=1090, say_at=-0.35)),
 line("At home, it's Deutschland. And Finland? It's Suomi.", duo(ch("DEU", "DEUTSCHLAND!", say_at="@deutschland"), ch("FIN", "SUOMI!", at="@and finland", say_at="@suomi"))),
 line("Japan calls itself Nihon. It means, origin of the sun.", one("JPN", "\u65e5\u672c", "happy", h=740, y=1100, say_at="@nihon"), big("NIHON", "@nihon", "origin of the sun")),
 line("Hungary's real name looks like this. No, I'm not going to try to say it.", one("HUN", "COWARD.", "smug", w=960, say_at="@no, i'm"), title("MAGYARORSZ\u00c1G", "@looks")),
 line("The country of Georgia is Sakartvelo. It's tired of being mixed up with the American state.", one("GEO", "NO PEACHES\nHERE.", "angry", w=960, say_at="@tired"), title("SAKARTVELO", "@sakartvelo")),
 line("And India has two names, right in its constitution. India, and Bharat.", one("IND", "BOTH ARE\nFINE.", "smug", h=740, y=1110, say_at="@and bharat"), big("BHARAT", "@and bharat")),
 line("What do you call your country in your own language? Write it below.", trio(ch("EGY", "MISR!", at=0.1, say_at=1.0), ch("CHN", at=0.3), ch("BRA", "BRASIL!", at=0.5, say_at=1.8)), title("IN YOUR LANGUAGE?"), cam(30, 22, 480)),
]
HOOK = ["YOU SAY THESE", "NAMES WRONG"]
META = meta("Germany Isn't Called GERMANY", "Germany is Deutschland, Finland is Suomi and Japan is Nihon. What do you call your country in your own language? Write it in the comments.", "UNGEGN list of country names; Constitution of India, article 1.", ["country names", "endonyms", "deutschland", "suomi", "nihon", "bharat", "country characters"], ["WHO'S", "GERMANY?"], (0, 1.8))
I18N = names(es=("Alemania no se llama ALEMANIA", "¿Cómo se llama tu país en tu idioma?"), pt=("A Alemanha não se chama ALEMANHA", "Como se chama o seu país na sua língua?"), hi=("जर्मनी का असली नाम जर्मनी नहीं है", "आप अपनी भाषा में अपने देश को क्या कहते हैं?"), id=("Jerman Tidak Menyebut Dirinya JERMAN", "Apa nama negaramu dalam bahasamu?"), fr=("L'Allemagne ne s'appelle pas ALLEMAGNE", "Comment s'appelle ton pays dans ta langue ?"), de=("Deutschland heißt nicht GERMANY", "Wie heißt dein Land in deiner Sprache?"))
go(globals(), "144-what-countries-call-themselves")
