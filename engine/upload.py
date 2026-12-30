"""Upload a finished Short to YouTube (official Data API, resumable upload) and schedule it.

usage:
  python3 engine/upload.py stories/<slug>/story3d.json output/<slug>.mp4 [--publish-at 2026-12-02T19:00:00Z] [--dry-run] [--hold]
  python3 engine/upload.py --schedule <slug> [--publish-at ...]   # schedule an already-uploaded held video
  python3 engine/upload.py --next-slot          # print the next free posting slot (UTC) honoring max_per_day

Needs env vars YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (set in the cloud environment, never in git).
Safety: never uploads the same slug twice; never schedules more than config.max_per_day on one UTC day.
Hold (--hold, or "hold_uploads": true in config.json): upload PRIVATE with no publishAt, so the video
never goes public by itself. The owner reviews it in YouTube Studio; after approval set hold_uploads to
false (later uploads are scheduled again) and publish or schedule the held video in Studio.
"""
import argparse
import datetime as dt
import io
import json
import os
import sys

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = json.load(open(os.path.join(ROOT, "config.json")))
LOG = os.path.join(ROOT, "posts.jsonl")
API = "https://www.googleapis.com"


def posts():
    if not os.path.exists(LOG):
        return []
    return [json.loads(l) for l in open(LOG) if l.strip()]


def limit_for(day_iso):
    """Daily cap, with a slow ramp for the first weeks so the channel never jumps in volume."""
    one_day = CONFIG.get("max_per_day_on", {})   # single dates the owner asked for by name
    if day_iso in one_day:
        return int(one_day[day_iso])
    ramp = CONFIG.get("ramp")
    if ramp:
        start = dt.date.fromisoformat(ramp["start"])
        if dt.date.fromisoformat(day_iso) < start + dt.timedelta(days=int(ramp["days"])):
            return int(ramp["per_day"])
    return int(CONFIG.get("max_per_day", 2))


def next_slot(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    taken = {}
    for p in posts():
        day = (p.get("publish_at") or p.get("date", ""))[:10]
        taken[day] = taken.get(day, 0) + 1
    for d in range(0, 30):
        day = (now + dt.timedelta(days=d)).date()
        limit = limit_for(day.isoformat())
        if taken.get(day.isoformat(), 0) >= limit:
            continue
        used = sorted(p.get("publish_at", "") for p in posts() if (p.get("publish_at") or "")[:10] == day.isoformat())
        for h in sorted(CONFIG.get("slots_utc", [19, 23]))[:limit]:
            t = dt.datetime(day.year, day.month, day.day, h, 0, tzinfo=dt.timezone.utc)
            iso = t.strftime("%Y-%m-%dT%H:%M:%SZ")
            if t > now + dt.timedelta(minutes=20) and iso not in used:
                return iso
    return None


def access_token():
    missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET") if not os.environ.get(k)]
    if missing:
        sys.exit(f"NOT CONNECTED: missing environment variables {', '.join(missing)}")
    # a freshly re-authorised token (engine/reauth.py) wins over the env var until the env is updated
    tf = os.path.expanduser("~/.config/maplewick/yt_token.json")
    cands = []
    if os.path.exists(tf):
        cands.append(json.load(open(tf)).get("refresh_token"))
    cands.append(os.environ.get("YT_REFRESH_TOKEN"))
    last = None
    for rt in [c for c in cands if c]:
        r = requests.post("https://oauth2.googleapis.com/token", data={
            "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
            "refresh_token": rt, "grant_type": "refresh_token"}, timeout=30)
        if r.status_code == 200:
            return r.json()["access_token"]
        last = r
    sys.exit(f"AUTH FAILED {last.status_code if last is not None else ''}: {last.text[:300] if last is not None else 'no refresh token'}")


def set_thumbnail(tok, video_id, slug):
    from PIL import Image
    src = os.path.join(ROOT, "output", slug + "_thumb.png")
    if not os.path.exists(src):
        return "no thumbnail file"
    im = Image.open(src).convert("RGB")
    buf = io.BytesIO()
    q = 90
    while True:
        buf.seek(0)
        buf.truncate()
        im.save(buf, "JPEG", quality=q)
        if buf.tell() < 1_900_000 or q < 50:
            break
        q -= 8
    r = requests.post(f"{API}/upload/youtube/v3/thumbnails/set?videoId={video_id}",
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"},
                      data=buf.getvalue(), timeout=120)
    return "ok" if r.status_code == 200 else f"thumbnail {r.status_code}: {r.text[:200]}"


def upload(story, video_path, publish_at=None, dry_run=False, hold=False):
    if any(p.get("slug") == story["slug"] and p.get("video_id") for p in posts()):
        sys.exit(f"ALREADY UPLOADED: {story['slug']}")
    if hold:
        publish_at = None
    else:
        publish_at = publish_at or next_slot()
        if not publish_at:
            sys.exit("NO FREE SLOT in the next 30 days")
        day = publish_at[:10]
        limit = limit_for(day)
        if sum(1 for p in posts() if (p.get("publish_at") or "")[:10] == day) >= limit:
            sys.exit(f"DAILY LIMIT: {day} already has {limit} videos scheduled")
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": bool(CONFIG.get("made_for_kids", False)),
              "containsSyntheticMedia": False, "embeddable": True}
    if publish_at:
        status["publishAt"] = publish_at
    body = {
        "snippet": {"title": story["title"][:100], "description": story.get("description", "")[:4900],
                    "tags": story.get("tags", [])[:15], "categoryId": str(story.get("category_id", CONFIG.get("category_id", "24"))),
                    "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": status,
    }
    if story.get("localizations"):
        body["localizations"] = story["localizations"]
    if dry_run:
        print(json.dumps(body, indent=2))
        print("DRY RUN ok, " + (f"would publish at {publish_at}" if publish_at else "HELD: private, no publish time"))
        return None
    tok = access_token()
    verify_channel(tok)
    size = os.path.getsize(video_path)
    parts = "snippet,status,localizations" if body.get("localizations") else "snippet,status"
    init = requests.post(f"{API}/upload/youtube/v3/videos?uploadType=resumable&part={parts}",
                         headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                                  "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                         data=json.dumps(body), timeout=60)
    if init.status_code != 200:
        sys.exit(f"UPLOAD INIT FAILED {init.status_code}: {init.text[:500]}")
    with open(video_path, "rb") as fh:
        r = requests.put(init.headers["Location"], headers={"Authorization": f"Bearer {tok}",
                                                            "Content-Type": "video/mp4"}, data=fh, timeout=1800)
    if r.status_code not in (200, 201):
        sys.exit(f"UPLOAD FAILED {r.status_code}: {r.text[:500]}")
    v = r.json()
    thumb = set_thumbnail(tok, v["id"], story["slug"])
    rec = {"date": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "slug": story["slug"],
           "title": body["snippet"]["title"], "video_id": v["id"], "url": (f"https://youtube.com/shorts/{v['id']}" if "#shorts" in body["snippet"]["title"].lower()
                   else f"https://youtube.com/watch?v={v['id']}"),
           "publish_at": publish_at, "privacy": v.get("status", {}).get("privacyStatus"), "thumbnail": thumb}
    if hold:
        rec["held"] = True
    rec["playlist"] = add_to_playlist(tok, v["id"])
    rec["verified"] = verify_upload(tok, v["id"], publish_at)
    with open(LOG, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print("UPLOADED " + json.dumps(rec))
    return rec


def verify_channel(tok):
    """refuse to upload unless the authorised account is the Maplewick Stories channel"""
    want = CONFIG.get("channel_id")
    r = requests.get(f"{API}/youtube/v3/channels", params={"part": "id,snippet", "mine": "true"},
                     headers={"Authorization": f"Bearer {tok}"}, timeout=30)
    if r.status_code != 200:
        sys.exit(f"CHANNEL CHECK FAILED {r.status_code}: {r.text[:300]}")
    ids = [c["id"] for c in r.json().get("items", [])]
    if want and want not in ids:
        sys.exit(f"WRONG CHANNEL: token belongs to {ids}, expected {want}. Nothing uploaded.")
    return ids


def add_to_playlist(tok, video_id):
    """add to the horror playlist (created once, id stored in config.json)"""
    name = CONFIG.get("playlist_title")
    if not name:
        return None
    pid = CONFIG.get("playlist_id")
    h = {"Authorization": f"Bearer {tok}"}
    if not pid:
        r = requests.post(f"{API}/youtube/v3/playlists?part=snippet,status", headers=h, json={
            "snippet": {"title": name, "description": CONFIG.get("playlist_description", "")},
            "status": {"privacyStatus": "public"}}, timeout=30)
        if r.status_code not in (200, 201):
            print("playlist create failed", r.status_code, r.text[:200])
            return None
        pid = r.json()["id"]
        CONFIG["playlist_id"] = pid
        json.dump(CONFIG, open(os.path.join(ROOT, "config.json"), "w"), indent=2)
    r = requests.post(f"{API}/youtube/v3/playlistItems?part=snippet", headers=h, json={
        "snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}, timeout=30)
    if r.status_code not in (200, 201):
        print("playlist add failed", r.status_code, r.text[:200])
        return None
    return pid


def verify_upload(tok, video_id, publish_at):
    r = requests.get(f"{API}/youtube/v3/videos", params={"part": "status,processingDetails", "id": video_id},
                     headers={"Authorization": f"Bearer {tok}"}, timeout=30)
    if r.status_code != 200 or not r.json().get("items"):
        print("verify failed", r.status_code, r.text[:200])
        return False
    st = r.json()["items"][0]["status"]
    ok = st.get("privacyStatus") == "private" and (not publish_at or st.get("publishAt", "").startswith(publish_at[:16]))
    print("VERIFY", json.dumps({"privacy": st.get("privacyStatus"), "publishAt": st.get("publishAt"),
                                "uploadStatus": st.get("uploadStatus"), "madeForKids": st.get("madeForKids"), "ok": ok}))
    return ok


def schedule_existing(slug, publish_at=None):
    """Give an already-uploaded (held) video a publish time, and record it in posts.jsonl."""
    rows = posts()
    rec = next((p for p in rows if p.get("slug") == slug and p.get("video_id")), None)
    if not rec:
        sys.exit(f"NOT UPLOADED: {slug}")
    publish_at = publish_at or next_slot()
    if not publish_at:
        sys.exit("NO FREE SLOT in the next 30 days")
    day = publish_at[:10]
    if sum(1 for p in rows if (p.get("publish_at") or "")[:10] == day) >= limit_for(day):
        sys.exit(f"DAILY LIMIT: {day} is full")
    tok = access_token()
    status = {"privacyStatus": "private", "publishAt": publish_at,
              "selfDeclaredMadeForKids": bool(CONFIG.get("made_for_kids", False)),
              "containsSyntheticMedia": False, "embeddable": True}
    r = requests.put(f"{API}/youtube/v3/videos?part=status",
                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                     data=json.dumps({"id": rec["video_id"], "status": status}), timeout=60)
    if r.status_code != 200:
        sys.exit(f"SCHEDULE FAILED {r.status_code}: {r.text[:500]}")
    rec["publish_at"] = publish_at
    rec.pop("held", None)
    with open(LOG, "w") as fh:
        for p in rows:
            fh.write(json.dumps(p) + "\n")
    print("SCHEDULED " + json.dumps(rec))
    return rec


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("story", nargs="?")
    ap.add_argument("video", nargs="?")
    ap.add_argument("--publish-at")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--next-slot", action="store_true")
    ap.add_argument("--hold", action="store_true", help="private, no publish time (also config hold_uploads)")
    ap.add_argument("--schedule", metavar="SLUG", help="give an already-uploaded held video a publish time")
    a = ap.parse_args()
    if a.schedule:
        schedule_existing(a.schedule, a.publish_at)
    elif a.next_slot:
        print(next_slot())
    else:
        upload(json.load(open(a.story)), a.video, a.publish_at, a.dry_run, a.hold or bool(CONFIG.get("hold_uploads")))
