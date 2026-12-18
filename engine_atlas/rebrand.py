"""Apply the Atlas of Why channel branding through the YouTube Data API (what the API allows):
banner image, channel description, keywords, default language, country, and hiding old playlists.
The channel NAME, handle and profile picture can only be changed in YouTube Studio.

    python3 engine_atlas/rebrand.py [--dry-run]
"""
import json
import os
import sys

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, HERE)
from upload import access_token, verify_channel  # noqa: E402
from publish import spend  # noqa: E402

API = "https://www.googleapis.com"
DESCRIPTION = (
    "Why does almost everyone in Egypt live next to one river? Why is Canada so empty? Why does half of Mongolia live in one city?\n\n"
    "Atlas of Why explains how the world works with animated maps and data: geography, borders, people, money and the planet itself. "
    "Short explainers every day, deep dives every week.\n\n"
    "Every fact is sourced (CIA World Factbook, UN, national statistics offices) and listed in the description of each video. "
    "Maps: Natural Earth (public domain).\n\n"
    "Subtitles and titles in English, Español, Português, हिन्दी, العربية, Français, Deutsch, Bahasa Indonesia and 日本語."
)
KEYWORDS = ('"atlas of why" geography maps "map explained" "animated maps" population "world map" "geography facts" '
            'education explainer "why countries" borders')


def main():
    dry = "--dry-run" in sys.argv
    tok = access_token()
    ch = verify_channel(tok)[0]
    h = {"Authorization": f"Bearer {tok}"}
    cur = requests.get(f"{API}/youtube/v3/channels", params={"part": "brandingSettings,snippet", "id": ch}, headers=h).json()["items"][0]
    spend(3, "rebrand read")
    bs = cur.get("brandingSettings", {})
    chs = bs.get("channel", {})
    print("current title:", cur["snippet"]["title"])
    chs.update({"description": DESCRIPTION, "keywords": KEYWORDS, "defaultLanguage": "en", "country": chs.get("country") or "US"})
    if dry:
        print(json.dumps(chs, ensure_ascii=False, indent=1)[:800])
        return
    # 1) banner (skip with --no-banner when it was already set in Studio)
    url = None
    if "--no-banner" not in sys.argv:
        banner = os.path.join(ROOT, "brand", "banner.jpg")
        r = requests.post(f"{API}/upload/youtube/v3/channelBanners/insert", headers={**h, "Content-Type": "image/jpeg"},
                          data=open(banner, "rb").read(), timeout=120)
        spend(50, "banner upload")
        url = r.json().get("url") if r.status_code == 200 else None
        print("banner:", r.status_code, "ok" if url else r.text[:200])
    body = {"id": ch, "brandingSettings": {"channel": chs}}
    if url:
        body["brandingSettings"]["image"] = {"bannerExternalUrl": url}
    r = requests.put(f"{API}/youtube/v3/channels?part=brandingSettings", headers=h, json=body, timeout=60)
    spend(50, "channel branding update")
    print("branding:", r.status_code, "ok" if r.status_code == 200 else r.text[:300])
    # 2) hide every old public playlist that is not part of Atlas of Why
    pls = requests.get(f"{API}/youtube/v3/playlists", params={"part": "snippet,status", "mine": "true", "maxResults": 50}, headers=h).json()
    spend(1, "playlists list")
    for p in pls.get("items", []):
        title = p["snippet"]["title"]
        if "Atlas" not in title and p["status"]["privacyStatus"] != "private":
            r = requests.put(f"{API}/youtube/v3/playlists?part=snippet,status", headers=h,
                             json={"id": p["id"], "snippet": {"title": title, "description": p["snippet"].get("description", "")},
                                   "status": {"privacyStatus": "private"}}, timeout=60)
            spend(50, "playlist private")
            print("playlist private:", title, r.status_code)


if __name__ == "__main__":
    main()
