"""Add missing subtitle tracks to uploaded videos, earliest release first, within today's units.

usage: python3 engine_atlas/caption_queue.py [--max TRACKS] [--keep UNITS] [--dry-run]
A track counts as done when quota.jsonl has a successful `caption <lang> <slug>` entry.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "engine"), os.path.join(ROOT, "engine2d")]
from publish import DAILY, LEDGER, RESERVE, used_today  # noqa: E402
import upload as up  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=99)
    ap.add_argument("--keep", type=int, default=0, help="extra units to leave unused (e.g. for uploads)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    done = set()
    for l in open(LEDGER):
        w = json.loads(l)["what"]
        m = re.fullmatch(r"caption (\S+) (\S+)", w)
        if m:
            done.add(m.groups())
    dirs = {json.load(open(f))["slug"]: os.path.dirname(f) for f in glob.glob(os.path.join(ROOT, "stories_atlas/*/meta.json"))}
    import datetime as dt
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    todo = []
    for p in sorted(up.posts(), key=lambda p: p.get("publish_at") or ""):
        d = dirs.get(p["slug"])
        if not d or (p.get("publish_at") or "") < now[:16]:
            continue
        meta = json.load(open(os.path.join(d, "meta.json")))
        f = os.path.join(d, "i18n.json")
        tr = json.load(open(f)) if os.path.exists(f) else {}
        for lang in meta.get("caption_langs", ["en"]):
            if (lang, p["slug"]) not in done and (lang == "en" or tr.get(lang, {}).get("lines")):
                todo.append((d, p["video_id"], lang))
    room = (DAILY - RESERVE - a.keep - used_today()) // 400
    n = max(0, min(room, a.max, len(todo)))
    print(f"{len(todo)} tracks missing, doing {n} now")
    for d, vid, lang in todo[:n]:
        if a.dry_run:
            print(os.path.basename(d), lang)
            continue
        r = subprocess.run([sys.executable, os.path.join(HERE, "add_captions.py"), d, vid, lang], capture_output=True, text=True)
        out = r.stdout.strip()
        print(os.path.basename(d), out[:200], flush=True)
        if not out.endswith("ok"):
            sys.exit("STOP: " + (out + r.stderr)[-300:])


if __name__ == "__main__":
    main()
