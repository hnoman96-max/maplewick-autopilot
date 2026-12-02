"""Research + competitor analysis + own analytics, summarised into one brief for the story writer.

usage: python3 engine/research.py            -> research/latest.md (committed, short)
                                                work/research/*.json (full data, not committed)

Uses ultimate-youtube (pinned in setup.sh). Every source is optional; a missing credential or a
blocked host is reported as SKIPPED with the reason and the run continues. Nothing here writes to
the channel. Settings live in config.json -> "research":
  competitors   channels (@handle / URL / UC id) whose breakout Shorts to study
  trend_seeds   search phrases; each costs 1 search.list call (100/day bucket), so keep it to 3
  suggest_seeds autocomplete phrases (free, no quota)
  region        ISO country for trends (default US)
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ytbridge  # noqa: E402

ROOT = ytbridge.ROOT
MAX_SEARCH_SEEDS = 3


def fmt_rows(rows, keys, n=8):
    out = []
    for r in rows[:n]:
        bits = [f"{k}={r[k]}" for k in keys if r.get(k) not in (None, "")]
        out.append(f"- [{r.get('title', '?')}]({r.get('url', '')}) " + " · ".join(bits))
    return out or ["- (none found)"]


def main():
    cfg = json.load(open(os.path.join(ROOT, "config.json"))).get("research", {})
    region = cfg.get("region", "US")
    ytbridge.write_read_token()
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = [f"# Research brief ({now})", "",
          "Patterns to borrow, never titles or scripts to copy. Numbers come straight from the YouTube APIs.", ""]
    status = {}

    # 1. own channel analytics (read-only token)
    md.append("## Our channel, last 28 days")
    if ytbridge.have_analytics():
        ok, d = ytbridge.uy("yt_analytics.py", "top-videos", "--days", "28", "--max", "10")
        if ok:
            rows = d if isinstance(d, list) else d.get("rows") or d.get("videos") or []
            md += fmt_rows(rows, ("views", "averageViewPercentage", "averageViewDuration", "subscribersGained"))
            status["analytics"] = "ok"
        else:
            md.append(f"- FAILED: {d}")
            status["analytics"] = "failed"
    else:
        md.append("- SKIPPED: no YT_READ_REFRESH_TOKEN (engine/stats.py still reports views per hour).")
        status["analytics"] = "skipped"
    md.append("")

    # 2. competitor breakouts
    md.append("## Competitor breakouts (views far above that channel's normal)")
    comps = cfg.get("competitors", [])
    if not comps:
        md.append("- SKIPPED: config.json research.competitors is empty.")
        status["competitors"] = "skipped"
    elif not ytbridge.have_public():
        md.append("- SKIPPED: no YOUTUBE_API_KEY.")
        status["competitors"] = "skipped"
    else:
        ok, d = ytbridge.uy("yt_competitors.py", "outliers", *comps, "--days", "60", "--top", "10", "--max", "50")
        skipped = [l for l in d.get("_warnings", "").splitlines() if l.startswith("skip ")] if ok else []
        if ok and len(skipped) >= len(set(comps)):
            md.append(f"- FAILED: every channel errored: {skipped[0]}")
            status["competitors"] = "failed"
        elif ok:
            md += fmt_rows(d.get("outliers", []), ("channel", "views", "neighbour_ratio", "duration"))
            md += [f"- warning: {l}" for l in skipped]
            status["competitors"] = "ok"
        else:
            md.append(f"- FAILED: {d}")
            status["competitors"] = "failed"
    md.append("")

    # 3. what Shorts in the niche are pulling new viewers (search, 1 call per seed)
    md.append("## Niche Shorts pulling beyond their subscribers (last 30 days)")
    seeds = cfg.get("trend_seeds", [])[:MAX_SEARCH_SEEDS]
    if not seeds or not ytbridge.have_public():
        md.append("- SKIPPED: " + ("no trend_seeds in config.json" if not seeds else "no YOUTUBE_API_KEY") + ".")
        status["trends"] = "skipped"
    else:
        status["trends"] = "ok"
        for seed in seeds:
            ok, d = ytbridge.uy("yt_trends.py", "search", seed, "--days", "30", "--duration", "short",
                                "--region", region, "--max", "25", "--show", "6")
            md.append(f"**{seed}**")
            if ok:
                md += fmt_rows(d.get("videos", []), ("channel", "views", "views_per_sub"), n=6)
            else:
                md.append(f"- FAILED: {d}")
                status["trends"] = "failed"
    md.append("")

    # 4. autocomplete (free; needs suggestqueries.google.com on the network allowlist)
    md.append("## What people type (YouTube autocomplete)")
    sseeds = cfg.get("suggest_seeds", [])
    got = 0
    for seed in sseeds:
        ok, d = ytbridge.uy("yt_trends.py", "suggest", seed, "--region", region)
        if ok and d.get("count"):
            got += 1
            md.append(f"- **{seed}**: " + ", ".join(d["suggestions"][:10]))
    if not sseeds:
        md.append("- SKIPPED: no suggest_seeds in config.json.")
    elif not got:
        md.append("- SKIPPED: autocomplete unreachable (allow suggestqueries.google.com in the environment network).")
    status["suggest"] = "ok" if got else "skipped"
    md.append("")

    os.makedirs(os.path.join(ROOT, "research"), exist_ok=True)
    with open(os.path.join(ROOT, "research", "latest.md"), "w") as fh:
        fh.write("\n".join(md) + "\n")
    print(json.dumps({"brief": "research/latest.md", "status": status}))


if __name__ == "__main__":
    main()
