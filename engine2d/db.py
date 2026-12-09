"""Persistent production records (SQLite, committed to git so state survives container resets).

    python3 engine2d/db.py init | concepts | report | log-usage SERVICE UNITS NOTE | error STAGE SLUG MSG
"""
import datetime as dt
import json
import os
import sqlite3
import sys

DB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "studio.db")
SCHEMA = """
create table if not exists stories(slug text primary key, title text, category text, premise text, hook text,
  twist text, ending text, status text, created text, updated text);
create table if not exists renders(id integer primary key, slug text, path text, duration real, lufs real,
  passed int, created text);
create table if not exists qa(id integer primary key, slug text, scores text, total real, critical text,
  passed int, created text);
create table if not exists uploads(slug text primary key, video_id text, url text, publish_at text,
  channel_id text, verified int, playlist text, created text);
create table if not exists analytics(id integer primary key, video_id text, checkpoint text, metrics text,
  fetched text);
create table if not exists usage(id integer primary key, day text, service text, units real, note text);
create table if not exists errors(id integer primary key, ts text, stage text, slug text, msg text);
"""


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def conn():
    c = sqlite3.connect(DB)
    c.executescript(SCHEMA)
    return c


def upsert_story(slug, **kw):
    c = conn()
    row = c.execute("select slug from stories where slug=?", (slug,)).fetchone()
    kw["updated"] = now()
    if row:
        c.execute(f"update stories set {', '.join(k + '=?' for k in kw)} where slug=?", (*kw.values(), slug))
    else:
        kw["created"] = kw["updated"]
        c.execute(f"insert into stories(slug, {', '.join(kw)}) values (?, {', '.join('?' * len(kw))})",
                  (slug, *kw.values()))
    c.commit()


def add(table, **kw):
    c = conn()
    c.execute(f"insert or replace into {table}({', '.join(kw)}) values ({', '.join('?' * len(kw))})", tuple(kw.values()))
    c.commit()


def main():
    a = sys.argv[1:]
    c = conn()
    if not a or a[0] == "init":
        print("db ok", DB)
    elif a[0] == "concepts":
        for r in c.execute("select slug, category, premise, twist, status from stories order by created"):
            print(" | ".join(str(x) for x in r))
    elif a[0] == "log-usage":
        add("usage", day=dt.date.today().isoformat(), service=a[1], units=float(a[2]), note=" ".join(a[3:]))
    elif a[0] == "error":
        add("errors", ts=now(), stage=a[1], slug=a[2], msg=" ".join(a[3:]))
    elif a[0] == "report":
        for t in ("stories", "renders", "qa", "uploads", "analytics", "usage", "errors"):
            print(t, c.execute(f"select count(*) from {t}").fetchone()[0])
        for r in c.execute("select s.slug, s.status, q.total, u.video_id, u.publish_at from stories s "
                           "left join (select slug, max(total) total from qa group by slug) q on q.slug=s.slug "
                           "left join uploads u on u.slug=s.slug order by s.created"):
            print(" | ".join(str(x) for x in r))


if __name__ == "__main__":
    main()
