"""Pull YouTube stats for every uploaded Short and print a ranked performance report (JSON lines).

usage: python3 engine/stats.py            -> writes stats.json and prints a summary
Each scheduled run feeds the summary into its next story choice: which rules, moods and hooks
earned the most views per hour, so future scripts lean toward what this audience actually watches.
"""
import datetime as dt
import json
import os
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upload import ROOT, access_token, posts  # noqa: E402


def main():
    ps = [p for p in posts() if p.get("video_id")]
    if not ps:
        print("no uploads yet")
        return
    tok = access_token()
    out = []
    for i in range(0, len(ps), 50):
        ids = ",".join(p["video_id"] for p in ps[i:i + 50])
        r = requests.get("https://www.googleapis.com/youtube/v3/videos",
                         params={"part": "statistics,status,snippet", "id": ids},
                         headers={"Authorization": f"Bearer {tok}"}, timeout=30)
        r.raise_for_status()
        for v in r.json().get("items", []):
            s = v.get("statistics", {})
            pub = v["snippet"].get("publishedAt")
            hours = max(1.0, (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(
                pub.replace("Z", "+00:00"))).total_seconds() / 3600) if pub else None
            p = next(x for x in ps if x["video_id"] == v["id"])
            views = int(s.get("viewCount", 0))
            out.append({"slug": p["slug"], "video_id": v["id"], "title": v["snippet"]["title"],
                        "privacy": v["status"]["privacyStatus"], "views": views,
                        "likes": int(s.get("likeCount", 0)), "comments": int(s.get("commentCount", 0)),
                        "views_per_hour": round(views / hours, 1) if hours else None})
    out.sort(key=lambda x: -(x["views_per_hour"] or 0))
    json.dump(out, open(os.path.join(ROOT, "stats.json"), "w"), indent=1)
    for o in out:
        print(json.dumps(o))


if __name__ == "__main__":
    main()
