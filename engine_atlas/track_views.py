"""Log public view counts daily and report the narrator A/B test.

usage: python3 engine_atlas/track_views.py            log every public Atlas video to views.jsonl
       python3 engine_atlas/track_views.py --ab       compare narrators: first reading taken 48-96 h after publishing
Owner's rule (2026-12-24): if views drop with the new voice, change back to the original one (NARRATOR = "eric").
"""
import datetime as dt
import glob
import json
import os
import statistics
import sys

import requests

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "engine"))
LOG = os.path.join(ROOT, "views.jsonl")
NEW, OLD = {51, 52, 55, 56, 59, 60, 63, 64}, {53, 54, 57, 58, 61, 62}


def log():
    from upload import access_token
    ids = {}
    for line in open(os.path.join(ROOT, "posts.jsonl")):
        j = json.loads(line)
        if j.get("slug", "").startswith("atlas-") and j.get("video_id"):
            ids[j["video_id"]] = j["slug"]
    h, now, keys = {"Authorization": "Bearer " + access_token()}, dt.datetime.now(dt.timezone.utc), list(ids)
    rows = []
    for i in range(0, len(keys), 50):
        r = requests.get("https://www.googleapis.com/youtube/v3/videos", headers=h, timeout=30,
                         params={"part": "statistics,status,snippet", "id": ",".join(keys[i:i + 50])})
        r.raise_for_status()
        for v in r.json()["items"]:
            if v["status"]["privacyStatus"] != "public":
                continue
            age = (now - dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 3600
            st = v["statistics"]
            rows.append({"ts": now.isoformat(timespec="seconds"), "slug": ids[v["id"]], "age_h": round(age, 1),
                         "views": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0)), "comments": int(st.get("commentCount", 0))})
    with open(LOG, "a") as f:
        for x in rows:
            f.write(json.dumps(x) + "\n")
    for x in sorted(rows, key=lambda x: -x["views"]):
        print(x["views"], x["likes"], x["comments"], f'{x["age_h"]:.0f}h', x["slug"])


def ab():
    first = {}
    for line in open(LOG):
        x = json.loads(line)
        if 48 <= x["age_h"] <= 96 and x["slug"] not in first:
            first[x["slug"]] = x["views"]
    num = lambda s: int(s[6:9]) if s[6:9].isdigit() else -1
    a, b = [v for s, v in first.items() if num(s) in NEW], [v for s, v in first.items() if num(s) in OLD]
    print("new voice:", sorted(a), "| original voice:", sorted(b))
    if len(a) < 6 or len(b) < 5:
        return print("NOT ENOUGH DATA yet (need 6 new and 5 original readings)")
    ma, mb = statistics.median(a), statistics.median(b)
    print(f"median new {ma:.0f} vs original {mb:.0f}")
    print("VERDICT:", "REVERT to original voice" if ma < 0.8 * mb else "KEEP new voice" if ma > 1.2 * mb else "NO CLEAR DIFFERENCE")


if __name__ == "__main__":
    ab() if "--ab" in sys.argv else log()
