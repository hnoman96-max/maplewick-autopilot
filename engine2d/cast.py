"""Recurring character reference designs. Every story picks from or adds to this sheet, so a
character always looks the same across scenes and episodes."""
from rig import Character
from sets import Dog

DESIGNS = {
    "maya": {"skin": "#a8714f", "hair": "#1d1410", "hair_style": "bun", "top": "#6b7a73", "top_style": "hoodie",
             "bottom": "#283244", "female": True, "eyes": "#3b2a20", "lips": "#7a4038"},
    "dan": {"skin": "#e0b394", "hair": "#6b4a2e", "hair_style": "messy", "top": "#2f3e52", "top_style": "uniform",
            "bottom": "#2a2a2c", "beard": True, "build": 1.08, "eyes": "#4a5a6a"},
    "nora": {"skin": "#e3b598", "hair": "#4a2a1a", "hair_style": "long", "top": "#7a6a8a", "top_style": "hoodie",
             "bottom": "#2e3448", "female": True, "eyes": "#5a7a4a", "lips": "#a0525a"},
    "jess": {"skin": "#c78e6a", "hair": "#14100e", "hair_style": "ponytail", "top": "#8a2f3a", "top_style": "jacket",
             "bottom": "#1e2230", "female": True, "eyes": "#3a2618", "lips": "#8a3a40"},
    "marcus": {"skin": "#6b4430", "hair": "#0e0b0a", "hair_style": "buzz", "top": "#3a4a3e", "top_style": "jacket",
               "bottom": "#24262c", "beard": True, "build": 1.1, "eyes": "#2a1a10"},
    "hider": {"skin": "#b89a88", "hair": "#2a2420", "hair_style": "short", "top": "#1c1e22", "top_style": "hoodie",
              "bottom": "#18191c", "build": 0.95, "eyes": "#1a1a1a"},
    "cop": {"skin": "#d6a888", "hair": "#2a2018", "hair_style": "cap", "cap": "#141c2e", "top": "#1c2840", "top_style": "uniform",
            "bottom": "#141c2e", "build": 1.1, "eyes": "#3a4a5a"},
    "cop2": {"skin": "#8a5a40", "hair": "#120e0c", "hair_style": "cap", "cap": "#141c2e", "top": "#1c2840", "top_style": "uniform",
             "bottom": "#141c2e", "female": True, "eyes": "#2a1a10"},
    # the pale man: almost human, one detail wrong (too tall, too thin, never blinks)
    "pale": {"skin": "#c9c4bb", "hair": "#141414", "hair_style": "short", "top": "#1b1d21", "top_style": "coat",
             "bottom": "#151619", "build": 0.86, "height": 8.3, "eyes": "#111111"},
}
VOICES = {  # ElevenLabs premade voices (licensed for commercial use on paid plans)
    "maya": "EXAVITQu4vr4xnSDxMaL",   # Sarah: mature, reassuring American female
    "dan": "MFZUKuGQUsGJPQjTS4wC",    # Jon: warm, grounded American storyteller
    "nora": "EXAVITQu4vr4xnSDxMaL",   # Sarah
    "jess": "cgSgspJ2msm6clMCkdW9",   # Jessica: young American female
    "marcus": "nPczCjzI2devNBz1zQrb", # Brian: deep, calm American male
}


def get(name):
    return Character(name, DESIGNS[name])


def juno():
    return Dog(coat="#7a4e2c", belly="#d9b98e", ear="#4e3018")
