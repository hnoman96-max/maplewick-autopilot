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
    "kai": {"skin": "#d9a07a", "hair": "#1e1612", "hair_style": "cap", "cap": "#b02a2a", "top": "#a8352c", "top_style": "jacket",
            "bottom": "#2a2e38", "build": 1.0, "eyes": "#3a2a1a"},
    "vale": {"skin": "#e6c3a8", "hair": "#cfcac4", "hair_style": "bun", "top": "#6a5a7a", "top_style": "jacket",
             "bottom": "#4a3a40", "female": True, "build": 0.92, "height": 7.0, "eyes": "#4a4a5a", "lips": "#a0706a"},
    "walt": {"skin": "#e2bca2", "hair": "#d8d4ce", "hair_style": "buzz", "top": "#6a5040", "top_style": "jacket",
             "bottom": "#4a4038", "build": 1.0, "height": 7.1, "eyes": "#4a5060"},
    "mia": {"skin": "#f0c8a8", "hair": "#c8752e", "hair_style": "long", "top": "#2c2c34", "top_style": "hoodie",
            "bottom": "#1e2230", "female": True, "eyes": "#4a6a3a", "lips": "#b05a60"},
    "ella": {"skin": "#8a5a40", "hair": "#120e0c", "hair_style": "long", "top": "#5a6a8a", "top_style": "hoodie",
             "bottom": "#2a2e3a", "female": True, "eyes": "#2a1a10", "lips": "#7a3a3a"},
    "ava": {"skin": "#f2cdb0", "hair": "#d8b060", "hair_style": "ponytail", "top": "#4a7a6a", "top_style": "hoodie",
            "bottom": "#2a2e3a", "female": True, "eyes": "#3a5a7a", "lips": "#b06a6a"},
    "leo": {"skin": "#e8c0a0", "hair": "#5a3a22", "hair_style": "messy", "top": "#c8a040", "top_style": "hoodie",
            "bottom": "#3a4a6a", "build": 0.82, "height": 5.3, "eyes": "#3a2a1a"},
    "mom": {"skin": "#d8c8bc", "hair": "#3a2a20", "hair_style": "long", "top": "#8a5a6a", "top_style": "jacket",
            "bottom": "#2c2a30", "female": True, "eyes": "#1a1a1a", "lips": "#8a5a5a"},
    "dad": {"skin": "#d4c4b8", "hair": "#2a2420", "hair_style": "short", "top": "#3a4a5a", "top_style": "jacket",
            "bottom": "#24262c", "build": 1.06, "eyes": "#1a1a1a"},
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
    "kai": "iP95p4xoKVk53GoZ742B",    # Chris: down-to-earth American male
    "vale": "pFZP5JQG7iQjIQuC4Bku",   # Lily: velvety older-sounding female (dialogue only)
    "mia": "FGY2WhTYpPnrIDTdsKH5",    # Laura: young American female
    "ella": "XrExE9yKIg1WjnnlVkGX",   # Matilda: American female
    "ava": "cgSgspJ2msm6clMCkdW9",    # Jessica: young American female
    "mom": "EXAVITQu4vr4xnSDxMaL",    # Sarah (sweet, slightly wrong delivery via tags)
}


def get(name):
    return Character(name, DESIGNS[name])


def juno():
    return Dog(coat="#7a4e2c", belly="#d9b98e", ear="#4e3018")
