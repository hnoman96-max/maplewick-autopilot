"""Refuse a new story whose town rule or title is too close to an existing one.

usage: python3 engine/dupcheck.py stories/<new-slug>/story3d.json   (exit 1 = too similar)
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP = set("in this town the a an you your my i is are of to and for every with so why do does me it on at".split())


def words(s):
    return {w for w in re.findall(r"[a-z]+", s.lower()) if w not in STOP and len(w) > 2}


def rule(story):
    return story.get("hook_text", "") + " " + story["shots"][0]["line"].split(".")[0]


def main(path):
    new = json.load(open(path))
    nw, tw = words(rule(new)), words(new["title"])
    worst = (0, None)
    for p in glob.glob(os.path.join(ROOT, "stories", "*", "story3d.json")):
        if os.path.abspath(p) == os.path.abspath(path):
            continue
        old = json.load(open(p))
        ow = words(rule(old))
        sim = len(nw & ow) / max(1, len(nw | ow))
        tsim = len(tw & words(old["title"])) / max(1, len(tw | words(old["title"])))
        score = max(sim, tsim)
        if score > worst[0]:
            worst = (score, old["slug"])
    print(f"closest: {worst[1]} similarity {worst[0]:.2f}")
    if worst[0] >= 0.45:
        print("TOO SIMILAR - write a different town rule")
        sys.exit(1)
    print("OK unique")


if __name__ == "__main__":
    main(sys.argv[1])
