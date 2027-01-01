"""Views and likes of the newest 15 videos from YouTube's public feed; works without the YouTube sign-in. usage: python3 engine_atlas/stats_public.py"""
import datetime as d
import re

import requests

s = requests.get("https://www.youtube.com/feeds/videos.xml?channel_id=UCuKGjBZCQPHlf1iKFh-iNAw", timeout=30).text
if "<entry>" not in s:  # the feed returned 503 on 2027-01-01: the channel page has rounded counts
    h = requests.get("https://www.youtube.com/@atlasofwhyyy/shorts", headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en"}, timeout=40).text
    for t in re.findall(r'"accessibilityText":"([^"]+) - play Short"', h)[:20]:
        print(t)
n = d.datetime.now(d.timezone.utc)
for e in s.split("<entry>")[1:]:
    def g(p):
        return (re.search(p, e) or [0, "?"])[1]
    age = (n - d.datetime.fromisoformat(g(r"<published>(.*?)<"))).total_seconds() / 3600
    print(f"{age:6.1f}h {g(r'views=.(\d+)'):>6} views {g(r'count=.(\d+)'):>4} likes  {g(r'videoId>(.*?)<')}  {g(r'<title>(.*?)<')}")
