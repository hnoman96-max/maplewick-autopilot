"""Upload a rendered Short to YouTube with the official Data API (resumable upload).

usage: python3 engine/upload.py stories/<slug>/story.json output/<slug>.mp4 [--dry-run]

Reads three environment variables (set them in the cloud environment's settings, never in git):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN

Enforces config.json "max_per_day" using posts.jsonl, so a run can never exceed the daily limit.
"""
import argparse
import datetime as dt
import json
import os
import sys

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = json.load(open(os.path.join(ROOT, "config.json")))
LOG = os.path.join(ROOT, "posts.jsonl")


def posts():
    if not os.path.exists(LOG):
        return []
    return [json.loads(l) for l in open(LOG) if l.strip()]


def uploaded_today():
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    return [p for p in posts() if p.get("date", "").startswith(today) and p.get("video_id")]


def access_token():
    missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN") if not os.environ.get(k)]
    if missing:
        sys.exit(f"NOT CONNECTED: missing environment variables {', '.join(missing)}")
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }, timeout=30)
    if r.status_code != 200:
        sys.exit(f"AUTH FAILED {r.status_code}: {r.text[:300]}")
    return r.json()["access_token"]


def upload(story, video_path, dry_run=False):
    done = uploaded_today()
    limit = int(CONFIG.get("max_per_day", 4))
    if len(done) >= limit:
        sys.exit(f"DAILY LIMIT: {len(done)}/{limit} already uploaded today (UTC). Skipping.")
    if any(p.get("slug") == story["slug"] and p.get("video_id") for p in posts()):
        sys.exit(f"ALREADY UPLOADED: {story['slug']}")

    title = story["title"][:100]
    body = {
        "snippet": {
            "title": title,
            "description": story.get("description", "")[:4900],
            "tags": story.get("tags", [])[:15],
            "categoryId": str(CONFIG.get("category_id", "24")),
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": {
            "privacyStatus": CONFIG.get("privacy", "public"),
            "selfDeclaredMadeForKids": bool(CONFIG.get("made_for_kids", False)),
            "embeddable": True,
        },
    }
    if dry_run:
        print(json.dumps(body, indent=2))
        print(f"DRY RUN ok ({len(done)}/{limit} today)")
        return None

    tok = access_token()
    size = os.path.getsize(video_path)
    init = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
        data=json.dumps(body), timeout=60)
    if init.status_code != 200:
        sys.exit(f"UPLOAD INIT FAILED {init.status_code}: {init.text[:500]}")
    url = init.headers["Location"]
    with open(video_path, "rb") as fh:
        r = requests.put(url, headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"},
                         data=fh, timeout=900)
    if r.status_code not in (200, 201):
        sys.exit(f"UPLOAD FAILED {r.status_code}: {r.text[:500]}")
    v = r.json()
    rec = {
        "date": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "slug": story["slug"],
        "title": title,
        "video_id": v["id"],
        "url": f"https://youtube.com/shorts/{v['id']}",
        "privacy": v.get("status", {}).get("privacyStatus"),
        "upload_status": v.get("status", {}).get("uploadStatus"),
    }
    with open(LOG, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print("UPLOADED " + json.dumps(rec))
    if rec["privacy"] != CONFIG.get("privacy", "public"):
        print("NOTE: YouTube set this video to", rec["privacy"],
              "- the API project is probably still unaudited (uploads are locked to private until it passes).")
    return rec


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("video")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    upload(json.load(open(a.story)), a.video, a.dry_run)
