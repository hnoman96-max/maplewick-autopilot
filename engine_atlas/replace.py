"""Swap an uploaded but NOT YET PUBLIC Short for a re-made one: upload the new file at the same time slot, then delete the old video.

    python3 engine_atlas/replace.py <dir> [--go]        (without --go it only checks)

Only with the owner's yes for these videos. Order: check the old one is still private -> archive its record (replaced.jsonl)
-> upload the new one through upload_all.py -> only when that is verified, delete the old one. A failed upload puts everything back.
"""
import json
import os
import re
import subprocess
import sys

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
sys.path[:0] = [HERE, "engine", "engine2d"]
import publish  # noqa: E402
import upload as up  # noqa: E402

SCHED = "SCHEDULE_ATLAS.md"


def main():
    d, go = sys.argv[1], "--go" in sys.argv
    slug = "atlas-" + d
    rows = up.posts()
    old = next((p for p in rows if p["slug"] == slug), None) or sys.exit(f"NOT UPLOADED: {slug}")
    mp4 = f"output/{slug}.mp4"
    if os.path.getmtime(mp4) < os.path.getmtime(f"stories_atlas/{d}/story.py"):
        sys.exit("STOP: the video is older than its story.py, render first")
    left = publish.DAILY - publish.RESERVE - publish.used_today()
    if left < 160:
        sys.exit(f"QUOTA: {left} units left, need 160")
    tok = up.access_token()
    H = {"Authorization": f"Bearer {tok}"}
    r = requests.get(f"{up.API}/youtube/v3/videos", params={"part": "status,snippet,statistics", "id": old["video_id"]}, headers=H, timeout=30)
    it = r.json()["items"][0]
    print("OLD", old["video_id"], it["snippet"]["title"], it["status"].get("privacyStatus"), it["status"].get("publishAt"), it["statistics"].get("viewCount"))
    if it["status"]["privacyStatus"] != "private" or it["snippet"]["title"] != old["title"]:
        sys.exit("STOP: the old video is public or is not the one on record")
    sched = open(SCHED, encoding="utf-8").read()
    row = next(x for x in sched.splitlines() if f"| {d} |" in x)
    if old["video_id"] not in row:
        sys.exit("STOP: schedule row names another video")
    if not go:
        return print("CHECK ok:", row)
    keep = open(up.LOG, encoding="utf-8").read()
    with open(up.LOG, "w", encoding="utf-8") as fh:
        fh.writelines(x + "\n" for x in keep.splitlines() if x.strip() and json.loads(x)["slug"] != slug)
    c = row.split("|")
    c[4] = " ready "
    open(SCHED, "w", encoding="utf-8").write(sched.replace(row, "|".join(c)))
    others = [x.split("|")[3].strip() for x in sched.splitlines() if x.startswith("| 20") and x.split("|")[4].strip().startswith("ready")]
    q = subprocess.run([sys.executable, "engine_atlas/upload_all.py", "--max", "1", "--skip", ",".join(others)], capture_output=True, text=True)
    print(q.stdout[-400:], q.stderr[-400:])
    new = next((p for p in up.posts() if p["slug"] == slug), None)
    if not new:
        open(up.LOG, "w", encoding="utf-8").write(keep)
        open(SCHED, "w", encoding="utf-8").write(sched)
        sys.exit("STOP: new upload failed, old one kept")
    if q.returncode or not new["verified"] or new["publish_at"] != old["publish_at"]:
        sys.exit("STOP: new upload needs a look; the old video is NOT deleted yet")
    # captions of the old video do not count for the new one
    led = open(publish.LEDGER, encoding="utf-8").read()
    open(publish.LEDGER, "w", encoding="utf-8").write(re.sub(rf'("what": "caption \S+ ){re.escape(slug)}"', rf'\1old-{slug}"', led))
    r = requests.delete(f"{up.API}/youtube/v3/videos", params={"id": old["video_id"]}, headers=H, timeout=60)
    publish.spend(50, f"delete old {slug}")
    with open("replaced.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps({**old, "replaced_by": new["video_id"], "delete_status": r.status_code}) + "\n")
    print("REPLACED", d, old["video_id"], "->", new["video_id"], "delete", r.status_code, r.text[:200])


if __name__ == "__main__":
    main()
