"""Kiribati (UTC+14) starts each day first. Russia has 11 time zones. Nepal is UTC+5:45. Very few North Koreans can use the global internet. UN 2025: India 1.46 + China 1.42 = about 2.9 billion.
Free Kokoro voice (queue mode short-free). Written 2026-12-31.
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "engine_atlas")]
from charkit import *  # noqa: E402,F403

S = [
 line("What if every country was in one group chat?", one("USA", "WHO ADDED\nEVERYONE?!", "shock", w=1040, say_at=-0.35)),
 line("Kiribati always says good morning first. It's the first country to start every new day.", one("KIR", "GOOD MORNING!", "happy", w=820, h=560, y=1080, say_at="@good"), pill("FIRST TO WAKE UP", "@first country")),
 line("Russia says good morning, good evening and good night. All at once. It has eleven time zones.", one("RUS", "GOOD EVERYTHING!", "smug", w=980, say_at="@all at"), big("11", "@eleven", "time zones")),
 line("Nepal is always fifteen minutes off. Its clock really is five hours and forty-five minutes ahead of London in winter.", one("NPL", "I'M ON TIME.\nYOU'RE NOT.", "smug", w=960, y=1110, say_at="@its clock"), big("+5:45", "@five", "hours")),
 line("India and China are almost three billion people together. Their phones never stop.", duo(ch("IND", "2,000,000\nUNREAD", "shock", say_at="@never"), ch("CHN", "SAME.", "sad", say_at="@stop")), cam(90, 27, 640)),
 line("North Korea never answers. Almost nobody there is allowed on the internet.", one("PRK", "...", "angry", h=760, y=1100, say_at="@never"), pill("LAST SEEN: NEVER", "@almost")),
 line("And Canada says sorry for replying late.", one("CAN", "SORRY!", "sad", w=900, y=1090, say_at="@sorry")),
 line("So what would your country text first?", trio(ch("GBR", "TEA?", at=0.1, say_at=0.9), ch("BRA", "FOOTBALL!", at=0.3, say_at=1.3), ch("ITA", "LUNCH?", at=0.5, say_at=1.7)), title("TYPE IT BELOW"), cam(0, 20, 480)),
]
HOOK = ["EVERY COUNTRY IN", "ONE GROUP CHAT"]
META = meta("If Every Country Was in ONE Group Chat", "Kiribati says good morning first, Russia says it eleven times, and Nepal is fifteen minutes off. What would your country text first? The chat is made up, the facts are real.", "timeanddate.com; UN World Population Prospects 2024; Freedom House.", ["group chat", "countries as people", "time zones", "funny geography", "nepal time", "country characters"], ["WHO ADDED", "EVERYONE?"], (0, 1.8))
I18N = names(es=("Si todos los países tuvieran UN chat grupal", "¿Qué escribiría primero tu país?"), pt=("Se todos os países tivessem UM grupo", "O que o seu país escreveria primeiro?"), hi=("अगर सारे देश एक ग्रुप चैट में होते", "आपका देश सबसे पहले क्या लिखता?"), id=("Jika Semua Negara di SATU Grup Chat", "Apa pesan pertama negaramu?"), fr=("Si tous les pays avaient UN groupe de discussion", "Quel serait le premier message de ton pays ?"), de=("Wenn alle Länder in EINEM Gruppenchat wären", "Was würde dein Land zuerst schreiben?"))
go(globals(), "148-world-group-chat")
