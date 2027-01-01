"""Reply to viewer comments as the channel (50 quota units each). Only after the owner asked for replies.
usage: python3 engine_atlas/reply.py <file.json>    file: [[parent comment id, text], ...]; parents already in replies.jsonl with the same text are skipped"""
import json
import os
import sys

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "engine"), os.path.join(ROOT, "engine_atlas")]
import upload as up  # noqa: E402
from publish import spend  # noqa: E402

LOG = os.path.join(ROOT, "replies.jsonl")

if __name__ == "__main__":
    done = {(x["parent"], x["text"]) for x in map(json.loads, open(LOG))} if os.path.exists(LOG) else set()
    h = {"Authorization": f"Bearer {up.access_token()}"}
    for parent, text in json.load(open(sys.argv[1], encoding="utf-8")):
        if (parent, text) in done:
            continue
        r = requests.post("https://www.googleapis.com/youtube/v3/comments?part=snippet", headers=h, timeout=30, json={"snippet": {"parentId": parent, "textOriginal": text}})
        spend(50 if r.status_code == 200 else 1, "reply")
        print(r.status_code, parent, text[:60] if r.status_code == 200 else r.text[:200])
        if r.status_code == 200:
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(json.dumps({"parent": parent, "id": r.json()["id"], "text": text}, ensure_ascii=False) + "\n")
