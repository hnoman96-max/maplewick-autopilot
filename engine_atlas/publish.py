"""Publish an Atlas of Why video: upload (with 8 localized titles/descriptions), subtitle tracks,
playlist, verification, and an API-unit ledger so the channel never exceeds the 10,000/day quota.

    python3 engine_atlas/publish.py stories_atlas/<slug> [--publish-at ISO] [--dry-run]

Unit costs (YouTube Data API docs, checked 2026-12-26): videos.insert has its own bucket (100 uploads a day) and
no longer draws on the 10,000 units; captions.insert 400, thumbnails.set 50, playlistItems.insert 50, lists 1.
--no-captions uploads without subtitle tracks; engine_atlas/caption_queue.py adds them later.
"""
import argparse
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "engine2d"))
import i18n  # noqa: E402
import upload as up  # noqa: E402

LEDGER = os.path.join(ROOT, "quota.jsonl")
DAILY = 10000
RESERVE = 600  # keep headroom for listing/verification/analytics


def pt_day():
    """quota resets at midnight Pacific time"""
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=8)).date().isoformat()


def used_today():
    if not os.path.exists(LEDGER):
        return 0
    d = pt_day()
    return sum(json.loads(l)["units"] for l in open(LEDGER) if l.strip() and json.loads(l)["day"] == d)


def spend(units, what):
    with open(LEDGER, "a") as fh:
        fh.write(json.dumps({"day": pt_day(), "units": units, "what": what,
                             "ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story_dir")
    ap.add_argument("--publish-at")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-captions", action="store_true")
    a = ap.parse_args()
    meta = json.load(open(os.path.join(a.story_dir, "meta.json"), encoding="utf-8"))
    tr = json.load(open(os.path.join(a.story_dir, "i18n.json"), encoding="utf-8")) if os.path.exists(os.path.join(a.story_dir, "i18n.json")) else {}
    slug = meta["slug"]
    mp4 = os.path.join(ROOT, "output", f"{slug}.mp4")
    langs = [l for l in meta.get("caption_langs", ["en"]) if l == "en" or tr.get(l, {}).get("lines")]
    if a.no_captions:
        langs = []
    need = 50 + 50 + 400 * len(langs) + 5
    have = DAILY - RESERVE - used_today()
    if need > have:
        # drop caption tracks until it fits; captions can be added on a later day
        while langs and need > have:
            langs.pop()
            need -= 400
        if need > have:
            sys.exit(f"QUOTA: need {need} units, {have} left today ({pt_day()} PT). Try after midnight Pacific.")
    print(f"quota: using ~{need} of {have} left today; caption tracks: {langs}")
    if a.dry_run:
        return
    rec = up.upload(meta, mp4, publish_at=a.publish_at)
    spend(50 + 50 + 1 + 1, f"upload {slug}")
    tok = up.access_token()
    vid = rec["video_id"]
    # subtitle tracks: English from the script, others from i18n.json
    sys.path.insert(0, os.path.join(ROOT, "engine2d"))
    from produce import load_story
    story = load_story(os.path.join(a.story_dir, "story.py"))
    tl = json.load(open(os.path.join(ROOT, "work2d", slug, "timeline.json")))
    done = []
    scopes = ""
    try:
        scopes = json.load(open(os.path.expanduser("~/.config/maplewick/yt_token.json"))).get("scope", "")
    except Exception:
        pass
    if "youtube.force-ssl" not in scopes:
        print("captions: skipped (token lacks youtube.force-ssl scope; run engine/reauth.py, then add them later "
              "with engine_atlas/add_captions.py)")
        langs = []
    for lang in langs:
        lines = [ln["text"] for ln in story.LINES] if lang == "en" else tr[lang]["lines"]
        code, res = i18n.upload_caption(tok, vid, lang, i18n.srt(tl, lines))
        spend(400 if code == 200 else 1, f"caption {lang} {slug}" + ("" if code == 200 else f" FAILED {code}"))
        done.append((lang, code))
    print("captions:", done)


if __name__ == "__main__":
    main()
