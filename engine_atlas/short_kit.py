"""Shared setup for Atlas Shorts so each story file only holds its facts, script (S), META and I18N.

In a story.py:
    from short_kit import setup
    S = [(text, spec), ...]
    META = {...}; I18N = {...}
    setup(globals(), slug=..., title=..., music=[(line, track), ...], sfx=[...], inserts=[(line, at, spec)])
Then `python3 engine_atlas/short_kit.py stories_atlas/<dir>` writes meta.json and i18n.json from META/I18N.
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "engine2d")]

WHOOSH_IN = "el:deep cinematic whoosh zooming down toward earth from space|1.5"
WHOOSH_OUT = "el:whoosh pulling back into space|1.5"


def setup(g, slug, title, music, sfx=None, inserts=(), seed=200, emphasis=(), speed=1.0):
    from scenes import render_spec

    def _mk(spec):
        def draw(c, t, T, ctx):
            render_spec(c, spec, t, T, ctx.frame)
        return draw

    if g.get("CUT"):  # drop lines (by original index) to tighten the Short; voice is cached per line, so no re-voicing
        g["S_FULL"] = g["S"]
        g["S"] = [x for i, x in enumerate(g["S"]) if i not in set(g["CUT"])]
        music = [(sum(1 for j in range(li) if j not in set(g["CUT"])), tr) for li, tr in music]
    if g.get("HOOK"):  # headline on screen from the first frame (test on even-numbered Shorts from 048)
        sp0 = dict(g["S"][0][1])
        h = g["HOOK"]
        sp0["text"] = [("title", x, 0.0, "#ffd166" if i == len(h) - 1 else None) for i, x in enumerate(h)]
        g["S"][0] = (g["S"][0][0], sp0)
    S = g["S"]
    g.update(SLUG=slug, TITLE=title, SEED=seed, MODEL="eleven_multilingual_v2",
             VOICE_SETTINGS={"stability": 0.5, "similarity_boost": 0.8, "style": 0.1, "use_speaker_boost": True, "speed": speed},
             VOICES={"nar": "JBFqnCBsd6RMkjVDRZzb"}, CAPTION_STYLE={"y": 1560, "hl": (255, 209, 102)},
             EMPHASIS=set(emphasis), TAIL=0.8, AMBIENCE=[], STINGERS=[], MUSIC=[(0, "mystery")], MUSIC_LIB=list(music))
    if g.get("NARRATOR") == "eric":  # original channel voice (voice A/B test from 2027-01-12, and the rollback setting)
        g.update(MODEL="eleven_turbo_v2_5", VOICES={"nar": "cjVigY5qzO86Huf0OWal"},
                 VOICE_SETTINGS={"stability": 0.5, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.95})
    g["LINES"] = [{"voice": "nar", "text": t, "pause": g.get("PAUSE", 0.2)} for t, _s in S]
    shots = [{"line": i, "draw": _mk(sp), "grain": 4, "vignette": 0.25} for i, (_t, sp) in enumerate(S)]
    for (li, at, sp) in sorted(inserts, key=lambda x: -x[0]):
        shots.insert(li + 1, {"line": li, "at": at, "draw": _mk(sp), "grain": 4, "vignette": 0.25})
    g["SHOTS"] = shots
    n = len(S)
    g["SFX"] = list(sfx) if sfx is not None else [(0, 0.0, WHOOSH_IN, 0.7), (n - 1, 0.0, WHOOSH_OUT, 0.6)]


def write_meta(story_dir):
    spec = importlib.util.spec_from_file_location("story", os.path.join(story_dir, "story.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    M, T = m.META, m.I18N
    n = len(m.S)
    meta = {"slug": m.SLUG, "title": M["title"] + " \U0001F5FA\ufe0f #shorts", "category_id": "27",
            "description": M["desc"] + "\n\nSources: " + M["sources"] + " Maps: Natural Earth (public domain)."
            "\n\nAtlas of Why: the world, explained. New videos every day.\n#geography #maps #shorts",
            "tags": M["tags"] + ["geography", "maps", "map explained", "geography facts", "atlas of why"],
            "category": "maps", "premise": M["title"], "hook": m.S[0][0], "twist": "", "ending": m.S[-1][0],
            "cover": M["cover"], "caption_langs": ["en"] + [k for k, v in T.items() if v.get("lines")], "localizations": {}}
    i18n = {}
    for k, v in T.items():
        meta["localizations"][k] = {"title": v["title"][:95] + " \U0001F5FA\ufe0f", "description": v["desc"] + "\n\n#shorts"}
        i18n[k] = {"title": v["title"], "description": v["desc"]}
        if v.get("lines"):
            lines = v["lines"]
            if getattr(m, "CUT", None):
                lines = [x for i, x in enumerate(lines) if i not in set(m.CUT)]
            assert len(lines) == n, (k, len(lines), n)
            i18n[k]["lines"] = lines
    json.dump(meta, open(os.path.join(story_dir, "meta.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(i18n, open(os.path.join(story_dir, "i18n.json"), "w"), ensure_ascii=False, indent=1)
    print("meta written:", m.SLUG, "captions", meta["caption_langs"])


if __name__ == "__main__":
    write_meta(sys.argv[1])
