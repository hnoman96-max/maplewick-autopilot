"""Print current public views of the newest videos (3-4 quota units). usage: python3 engine_atlas/stats.py [how many]"""
import datetime as d
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "engine"))
import requests  # noqa: E402
from upload import access_token  # noqa: E402

H = {"Authorization": "Bearer " + access_token()}
n = d.datetime.now(d.timezone.utc)


def g(p, **k):
    r = requests.get("https://www.googleapis.com/youtube/v3/" + p, params=k, headers=H, timeout=30)
    r.raise_for_status()
    return r.json()


c = g("channels", part="statistics,contentDetails", mine="true")["items"][0]
r = g("playlistItems", part="contentDetails", playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50)
ids = [i["contentDetails"]["videoId"] for i in r["items"]]
r2 = g("playlistItems", part="contentDetails", playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50, pageToken=r["nextPageToken"])
ids += [i["contentDetails"]["videoId"] for i in r2["items"]]
import re  # noqa: E402
ids = list(dict.fromkeys(ids + re.findall(r"\(video ([\w-]{11})\)", open(os.path.join(ROOT, "SCHEDULE_ATLAS.md")).read())))
V = []
for k in range(0, len(ids), 50):
    V += g("videos", part="snippet,status,statistics,contentDetails", id=",".join(ids[k:k + 50]))["items"]
P = sorted((v for v in V if v["status"]["privacyStatus"] == "public"), key=lambda v: v["snippet"]["publishedAt"], reverse=True)
print(n.isoformat(timespec="minutes"), {k: c["statistics"][k] for k in ("viewCount", "subscriberCount", "videoCount")})
for v in P[:int(sys.argv[1]) if len(sys.argv) > 1 else 16]:
    s, h = v["statistics"], (n - d.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))).total_seconds() / 3600
    print(f"{h:6.1f}h {s.get('viewCount'):>6} views {s.get('likeCount'):>3} likes {s.get('commentCount'):>2} com {v['contentDetails']['duration']:8} {v['id']} {v['snippet']['title'][:64]}")
units = 3 + (len(ids) + 49) // 50
open(os.path.join(ROOT, "quota.jsonl"), "a").write(json.dumps({"day": (n - d.timedelta(hours=8)).date().isoformat(), "units": units, "what": "stats check", "ts": n.isoformat(timespec="seconds")}) + "\n")
