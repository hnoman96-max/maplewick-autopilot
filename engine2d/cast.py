"""Recurring character reference designs. Every story picks from or adds to this sheet, so a
character always looks the same across scenes and episodes."""
from rig import Character
from sets import Dog

DESIGNS = {
    "maya": {"skin": "#a8714f", "hair": "#1d1410", "hair_style": "bun", "top": "#6b7a73", "top_style": "hoodie",
             "bottom": "#283244", "female": True, "eyes": "#3b2a20", "lips": "#7a4038"},
    "dan": {"skin": "#e0b394", "hair": "#6b4a2e", "hair_style": "messy", "top": "#2f3e52", "top_style": "uniform",
            "bottom": "#2a2a2c", "beard": True, "build": 1.08, "eyes": "#4a5a6a"},
    # the pale man: almost human, one detail wrong (too tall, too thin, never blinks)
    "pale": {"skin": "#c9c4bb", "hair": "#141414", "hair_style": "short", "top": "#1b1d21", "top_style": "coat",
             "bottom": "#151619", "build": 0.86, "height": 8.3, "eyes": "#111111"},
}
VOICES = {  # ElevenLabs premade voices (licensed for commercial use on paid plans)
    "maya": "EXAVITQu4vr4xnSDxMaL",   # Sarah: mature, reassuring American female
    "dan": "MFZUKuGQUsGJPQjTS4wC",    # Jon: warm, grounded American storyteller
}


def get(name):
    return Character(name, DESIGNS[name])


def juno():
    return Dog(coat="#7a4e2c", belly="#d9b98e", ear="#4e3018")
