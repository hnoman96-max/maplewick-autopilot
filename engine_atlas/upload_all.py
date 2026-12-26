"""Upload every `ready` row of SCHEDULE_ATLAS.md in date order, each scheduled for its own row's time.

usage: python3 engine_atlas/upload_all.py [--max N] [--skip dir,dir]
Captions are added afterwards by caption_queue.py. Stops at the first failure or when today's units run out.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "SCHEDULE_ATLAS.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=90)
    ap.add_argument("--skip", default="")
    a = ap.parse_args()
    skip = set(a.skip.split(","))
    rows = []
    for ln in open(S, encoding="utf-8").read().splitlines():
        c = [x.strip() for x in ln.split("|")[1:-1]]
        if len(c) >= 4 and c[0].startswith("20") and c[3].startswith("ready") and c[2] not in skip:
            rows.append((c[0], c[1], c[2], ln))
    n = 0
    for day, hm, d, ln in sorted(rows)[:a.max]:
        at = f"{day}T{hm}:00Z"
        if dt.datetime.fromisoformat(at.replace("Z", "+00:00")) < dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=30):
            sys.exit(f"STOP: {d} is due too soon or in the past ({at})")
        r = subprocess.run([sys.executable, "engine_atlas/publish.py", f"stories_atlas/{d}", "--publish-at", at, "--no-captions"],
                           cwd=ROOT, capture_output=True, text=True)
        up = [x for x in r.stdout.splitlines() if x.startswith("UPLOADED ")]
        if r.returncode or not up:
            sys.exit(f"STOP at {d}: {(r.stdout + r.stderr)[-500:]}")
        rec = json.loads(up[0][9:])
        ok = rec["verified"] and rec["thumbnail"] == "ok" and rec["playlist"]
        note = f"uploaded (video {rec['video_id']}), scheduled, " + ("verified" if ok else f"CHECK {rec['verified']} {rec['thumbnail']} {rec['playlist']}")
        txt = open(S, encoding="utf-8").read()
        cells = ln.split("|")
        cells[4] = f" {note}, captions queued "
        open(S, "w", encoding="utf-8").write(txt.replace(ln, "|".join(cells)))
        n += 1
        print(at, d, rec["video_id"], "ok" if ok else note, flush=True)
        if not ok:
            sys.exit("STOP: upload needs a look")
    print("UPLOADED_TOTAL", n)


if __name__ == "__main__":
    main()
