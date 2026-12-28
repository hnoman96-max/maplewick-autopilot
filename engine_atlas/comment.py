"""Post the channel's own question comment on public Atlas videos (50 quota units each).

usage: python3 engine_atlas/comment.py            # every public uploaded video in posts.jsonl not yet commented
The comment is the video's closing question (meta 'ending' / last script line) plus a short prompt.
YouTube's API cannot pin comments; pin them in Studio (Comments -> ... -> Pin).
Log: comments.jsonl.
"""
import datetime as dt
import json
import os
import sys

import requests

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "engine"), os.path.join(ROOT, "engine_atlas")]
import upload as up  # noqa: E402
from publish import spend  # noqa: E402

API = "https://www.googleapis.com/youtube/v3"
LOG = os.path.join(ROOT, "comments.jsonl")


def meta_for(slug):
    for d in os.listdir(os.path.join(ROOT, "stories_atlas")):
        p = os.path.join(ROOT, "stories_atlas", d, "meta.json")
        if os.path.exists(p):
            m = json.load(open(p, encoding="utf-8"))
            if m.get("slug") == slug:
                return m
    return None


def main():
    done = set()
    if os.path.exists(LOG):
        done = {json.loads(line)["video_id"] for line in open(LOG) if line.strip()}
    posts = [json.loads(line) for line in open(os.path.join(ROOT, "posts.jsonl")) if line.strip()]
    posts = [p for p in posts if str(p.get("slug", "")).startswith("atlas-") and p.get("video_id") not in done]
    if not posts:
        print("nothing to comment"); return
    tok = up.access_token(); h = {"Authorization": f"Bearer {tok}"}
    public = set()
    for i in range(0, len(posts), 50):   # the API takes at most 50 ids per call
        ids = ",".join(p["video_id"] for p in posts[i:i + 50])
        r = requests.get(f"{API}/videos", params={"part": "status", "id": ids}, headers=h)
        spend(1, "comment status check")
        r.raise_for_status()
        public |= {v["id"] for v in r.json().get("items", []) if v["status"]["privacyStatus"] == "public"}
    for p in posts:
        if p["video_id"] not in public:
            continue
        m = meta_for(p["slug"]) or {}
        q = (m.get("ending") or "What surprised you most?").strip()
        text = f"{q} \U0001F447 Tell us in the comments. And which country should we explain next?"
        r = requests.post(f"{API}/commentThreads?part=snippet", headers=h,
                          json={"snippet": {"videoId": p["video_id"], "topLevelComment": {"snippet": {"textOriginal": text}}}})
        spend(50 if r.status_code == 200 else 1, f"comment {p['slug']}")
        print(p["slug"], r.status_code, "" if r.status_code == 200 else r.text[:200])
        if r.status_code == 200:
            with open(LOG, "a") as f:
                f.write(json.dumps({"video_id": p["video_id"], "slug": p["slug"], "comment_id": r.json()["id"],
                                    "text": text, "ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}) + "\n")


if __name__ == "__main__":
    main()
