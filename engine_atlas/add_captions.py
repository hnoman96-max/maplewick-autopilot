"""Add subtitle tracks to an already-uploaded Atlas video (needs the youtube.force-ssl scope).

usage: python3 engine_atlas/add_captions.py stories_atlas/<dir> <video_id> [lang ...]
Languages default to meta.json caption_langs. 400 units per track.
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "engine"), os.path.join(ROOT, "engine_atlas"), os.path.join(ROOT, "engine2d")]
import upload as up  # noqa: E402
import i18n  # noqa: E402
from publish import spend  # noqa: E402
from produce import load_story  # noqa: E402


def main():
    d, vid = sys.argv[1], sys.argv[2]
    meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(d, "i18n.json"), encoding="utf-8"))
    langs = sys.argv[3:] or meta.get("caption_langs", ["en"])
    story = load_story(os.path.join(d, "story.py"))
    tl = json.load(open(os.path.join(ROOT, "work2d", meta["slug"], "timeline.json")))
    tok = up.access_token()
    for lang in langs:
        lines = [ln["text"] for ln in story.LINES] if lang == "en" else tr.get(lang, {}).get("lines")
        if not lines:
            continue
        code, res = i18n.upload_caption(tok, vid, lang, i18n.srt(tl, lines))
        spend(400 if code == 200 else 1, f"caption {lang} {meta['slug']}" + ("" if code == 200 else f" FAILED {code}"))
        print(lang, code, res if code != 200 else "ok")


if __name__ == "__main__":
    main()
