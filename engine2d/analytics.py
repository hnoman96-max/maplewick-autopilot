"""Collect 24h / 72h / 7d analytics for every scheduled horror Short (YouTube Analytics API v2).

    python3 engine2d/analytics.py          -> fetches due checkpoints, stores them in studio.db, prints a table
Only metrics the API returns are stored. Studio-only Shorts metrics (shown in feed, stayed to watch
vs swiped away) are not in the public API and are recorded as unavailable, never estimated.
"""
import datetime as dt
import json
import os
import sys

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "engine"))
import db  # noqa: E402
from upload import access_token, posts  # noqa: E402

METRICS = ["views", "engagedViews", "estimatedMinutesWatched", "averageViewDuration", "averageViewPercentage",
           "likes", "comments", "shares", "subscribersGained"]
CHECKPOINTS = {"24h": 24, "72h": 72, "7d": 168}


def fetch(tok, vid, start, end, metrics):
    r = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", params={
        "ids": "channel==MINE", "startDate": start, "endDate": end, "metrics": ",".join(metrics),
        "filters": f"video=={vid}"}, headers={"Authorization": f"Bearer {tok}"}, timeout=30)
    return r


def main():
    tok = access_token()
    now = dt.datetime.now(dt.timezone.utc)
    c = db.conn()
    done = {(r[0], r[1]) for r in c.execute("select video_id, checkpoint from analytics")}
    for p in posts():
        if not p.get("video_id") or not p.get("publish_at") or not p["slug"][:3].isdigit() or "stories2d" not in p.get("source", "stories2d"):
            continue
        pub = dt.datetime.fromisoformat(p["publish_at"].replace("Z", "+00:00"))
        for name, hrs in CHECKPOINTS.items():
            if now < pub + dt.timedelta(hours=hrs) or (p["video_id"], name) in done:
                continue
            ms = list(METRICS)
            r = fetch(tok, p["video_id"], pub.date().isoformat(), now.date().isoformat(), ms)
            if r.status_code == 400 and "engagedViews" in r.text:
                ms.remove("engagedViews")
                r = fetch(tok, p["video_id"], pub.date().isoformat(), now.date().isoformat(), ms)
            if r.status_code != 200:
                print("analytics failed", p["slug"], r.status_code, r.text[:200])
                db.add("errors", ts=db.now(), stage="analytics", slug=p["slug"], msg=r.text[:300])
                continue
            d = r.json()
            row = (d.get("rows") or [[0] * len(ms)])[0]
            m = dict(zip([h["name"] for h in d.get("columnHeaders", [])] or ms, row))
            m["unavailable_via_api"] = ["shownInFeed", "stayedToWatch"]
            db.add("analytics", video_id=p["video_id"], checkpoint=name, metrics=json.dumps(m), fetched=db.now())
            print(p["slug"], name, json.dumps(m))
    print("analytics: done")


if __name__ == "__main__":
    main()
