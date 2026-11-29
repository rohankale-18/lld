#!/usr/bin/env python3
"""LLD practice tracker. Standard library only - run with `python scripts/lld.py <command>`.

Commands
  init                         create data/lld.db (safe to re-run)
  log <review.json>            record a coach/interview session from a review file
  report [--last N]            weak points, trends, recurring mistakes, concept progress
  next [--mode interview|coach] [--n 3]
                               suggest problems that target your weakest dimensions
  problems                     list all problems with your attempt history
  history [--problem SLUG]     list past sessions
  concept SLUG STATUS [--note TEXT]
                               set a curriculum concept to new|learning|ok|strong
  concepts                     list concept progress
"""
import argparse
import json
import sqlite3
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "lld.db"
CATALOG_PATH = ROOT / "problems" / "catalog.json"

SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    mode          TEXT NOT NULL CHECK (mode IN ('coach', 'interview')),
    problem       TEXT,                 -- problem slug, NULL for pure concept lessons
    topic         TEXT,                 -- concept slug for coach lessons
    session_date  TEXT NOT NULL,
    duration_min  INTEGER,
    hints_used    INTEGER DEFAULT 0,
    verdict       TEXT,                 -- interview only
    overall       REAL,
    attempt_dir   TEXT,
    notes         TEXT,
    created_at    TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
);
CREATE TABLE IF NOT EXISTS scores (
    session_id  INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    dimension   TEXT NOT NULL,
    score       INTEGER NOT NULL CHECK (score BETWEEN 1 AND 5),
    note        TEXT,
    PRIMARY KEY (session_id, dimension)
);
CREATE TABLE IF NOT EXISTS mistakes (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id  INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    tag         TEXT NOT NULL,
    detail      TEXT
);
CREATE TABLE IF NOT EXISTS strengths (
    session_id  INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    text        TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS concepts (
    slug        TEXT PRIMARY KEY,
    status      TEXT NOT NULL CHECK (status IN ('new', 'learning', 'ok', 'strong')),
    note        TEXT,
    updated_at  TEXT NOT NULL
);
"""

VERDICTS = ["strong-hire", "hire", "lean-hire", "lean-no-hire", "no-hire"]


def load_catalog():
    with open(CATALOG_PATH, encoding="utf-8") as f:
        return json.load(f)


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    return con


def bar(value, width=20):
    if value is None:
        return "." * width
    filled = round(value / 5 * width)
    return "#" * filled + "." * (width - filled)


# ---------------------------------------------------------------- commands

def cmd_init(_args):
    connect().close()
    print(f"Database ready: {DB_PATH}")


def cmd_log(args):
    cat = load_catalog()
    path = Path(args.file)
    if not path.is_absolute():
        path = (Path.cwd() / path).resolve()
    with open(path, encoding="utf-8") as f:
        r = json.load(f)

    mode = r.get("mode")
    if mode not in ("coach", "interview"):
        sys.exit("review.mode must be 'coach' or 'interview'")
    problem = r.get("problem")
    slugs = {p["slug"] for p in cat["problems"]}
    if problem and problem not in slugs:
        sys.exit(f"Unknown problem '{problem}'. Known: {', '.join(sorted(slugs))}")
    verdict = r.get("verdict")
    if verdict and verdict not in VERDICTS:
        sys.exit(f"verdict must be one of {VERDICTS}")

    scores = {}
    for dim, val in (r.get("scores") or {}).items():
        if dim not in cat["dimensions"]:
            sys.exit(f"Unknown dimension '{dim}'. Known: {', '.join(cat['dimensions'])}")
        if isinstance(val, dict):
            s, note = val.get("score"), val.get("note")
        elif isinstance(val, list):
            s, note = val[0], (val[1] if len(val) > 1 else None)
        else:
            s, note = val, None
        s = int(s)
        if not 1 <= s <= 5:
            sys.exit(f"Score for {dim} must be 1-5, got {s}")
        scores[dim] = (s, note)

    overall = r.get("overall")
    if overall is None and scores:
        overall = round(sum(s for s, _ in scores.values()) / len(scores), 2)

    for m in r.get("mistakes") or []:
        if m.get("tag") not in cat["mistake_tags"]:
            print(f"warning: mistake tag '{m.get('tag')}' is not in catalog.json (logged anyway)")

    try:
        attempt_dir = str(path.parent.relative_to(ROOT))
    except ValueError:
        attempt_dir = str(path.parent)

    con = connect()
    with con:
        cur = con.execute(
            """INSERT INTO sessions (mode, problem, topic, session_date, duration_min, hints_used,
                                     verdict, overall, attempt_dir, notes)
               VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (mode, problem, r.get("topic"), r.get("date") or date.today().isoformat(),
             r.get("duration_min"), r.get("hints_used", 0), verdict, overall,
             attempt_dir, r.get("notes")),
        )
        sid = cur.lastrowid
        con.executemany(
            "INSERT INTO scores (session_id, dimension, score, note) VALUES (?,?,?,?)",
            [(sid, d, s, n) for d, (s, n) in scores.items()],
        )
        con.executemany(
            "INSERT INTO mistakes (session_id, tag, detail) VALUES (?,?,?)",
            [(sid, m["tag"], m.get("detail")) for m in r.get("mistakes") or []],
        )
        con.executemany(
            "INSERT INTO strengths (session_id, text) VALUES (?,?)",
            [(sid, s) for s in r.get("strengths") or []],
        )
        for c in r.get("concepts") or []:
            upsert_concept(con, c["slug"], c["status"], c.get("note"))
    print(f"Logged session #{sid} ({mode}, {problem or r.get('topic') or 'general'}), overall {overall}")


def dimension_stats(con, last_n):
    """Per dimension: all-time avg, avg of last N, avg of the N before that, count."""
    cat = load_catalog()
    out = {}
    for dim in cat["dimensions"]:
        rows = [row["score"] for row in con.execute(
            """SELECT sc.score FROM scores sc JOIN sessions s ON s.id = sc.session_id
               WHERE sc.dimension = ? ORDER BY s.session_date DESC, s.id DESC""", (dim,))]
        if not rows:
            out[dim] = None
            continue
        recent, prev = rows[:last_n], rows[last_n:2 * last_n]
        out[dim] = {
            "all": sum(rows) / len(rows),
            "recent": sum(recent) / len(recent),
            "prev": (sum(prev) / len(prev)) if prev else None,
            "n": len(rows),
        }
    return out


def current_level(con):
    """Unlock harder problems once you do well on easier ones."""
    n = con.execute(
        """SELECT COUNT(*) FROM (SELECT problem FROM sessions WHERE problem IS NOT NULL
           GROUP BY problem HAVING MAX(overall) >= 3.0)""").fetchone()[0]
    return 1 if n < 3 else (2 if n < 7 else 3)


def suggest(con, mode="interview", n=3, last_n=5):
    cat = load_catalog()
    stats = dimension_stats(con, last_n)
    level = current_level(con)
    last_done = {row["problem"]: row["d"] for row in con.execute(
        "SELECT problem, MAX(session_date) AS d FROM sessions WHERE problem IS NOT NULL GROUP BY problem")}
    done_in_mode = {row["problem"] for row in con.execute(
        "SELECT DISTINCT problem FROM sessions WHERE mode = ? AND problem IS NOT NULL", (mode,))}
    ranked = []
    for p in cat["problems"]:
        if p["level"] > level:
            continue
        weakness = 0.0
        for dim in p["stresses"]:
            st = stats.get(dim)
            weakness += 5 - (st["recent"] if st else 3.0)
        weakness /= len(p["stresses"])
        bonus = 0.0
        if p["slug"] not in done_in_mode:
            bonus += 0.75  # prefer fresh problems in this mode
        if p["slug"] in last_done:
            days = (date.today() - date.fromisoformat(last_done[p["slug"]])).days
            bonus -= 1.0 if days < 3 else (0.3 if days < 10 else 0)
        ranked.append((weakness + bonus, p))
    ranked.sort(key=lambda x: -x[0])
    return level, [p for _, p in ranked[:n]]


def cmd_report(args):
    con = connect()
    cat = load_catalog()
    total = con.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]
    if total == 0:
        print("No sessions logged yet. Start with the coach: ask Claude to use the lld-coach skill.")
        print_concepts(con)
        return
    by_mode = dict(con.execute("SELECT mode, COUNT(*) FROM sessions GROUP BY mode").fetchall())
    problems_done = con.execute(
        "SELECT COUNT(DISTINCT problem) FROM sessions WHERE problem IS NOT NULL").fetchone()[0]
    print("=" * 64)
    print(f"LLD PROGRESS  |  {total} sessions  (coach {by_mode.get('coach', 0)}, "
          f"interview {by_mode.get('interview', 0)})  |  {problems_done} problems  |  level {current_level(con)}")
    print("=" * 64)

    stats = dimension_stats(con, args.last)
    print(f"\nDimensions (1-5). recent = last {args.last} scores, trend vs the {args.last} before\n")
    print(f"  {'dimension':<15}{'recent':>7}  {'':20}  {'all':>5}  {'n':>3}  trend")
    scored = []
    for dim, st in stats.items():
        if st is None:
            print(f"  {dim:<15}{'-':>7}  {bar(None)}  {'-':>5}  {0:>3}")
            continue
        trend = ""
        if st["prev"] is not None:
            delta = st["recent"] - st["prev"]
            trend = "up" if delta >= 0.3 else ("DOWN" if delta <= -0.3 else "flat")
            trend += f" ({delta:+.1f})"
        print(f"  {dim:<15}{st['recent']:>7.1f}  {bar(st['recent'])}  {st['all']:>5.1f}  {st['n']:>3}  {trend}")
        scored.append((st["recent"], dim))

    scored.sort()
    weakest = [d for _, d in scored[:3]]
    if weakest:
        print("\nWeakest right now:")
        for d in weakest:
            print(f"  - {d}: {cat['dimensions'][d]}")

    rows = con.execute(
        """SELECT m.tag, COUNT(*) AS c, MAX(s.session_date) AS last
           FROM mistakes m JOIN sessions s ON s.id = m.session_id
           GROUP BY m.tag ORDER BY c DESC, last DESC LIMIT 8""").fetchall()
    if rows:
        print("\nRecurring mistakes:")
        for r in rows:
            flag = "  <-- recurring" if r["c"] >= 3 else ""
            print(f"  {r['c']:>2}x  {r['tag']:<30} last {r['last']}{flag}")

    rows = con.execute(
        """SELECT session_date, problem, overall, verdict, hints_used, duration_min
           FROM sessions WHERE mode = 'interview' ORDER BY session_date DESC, id DESC LIMIT 5""").fetchall()
    if rows:
        print("\nRecent mock interviews:")
        for r in rows:
            print(f"  {r['session_date']}  {r['problem']:<20} {r['overall'] or 0:>4.1f}  "
                  f"{(r['verdict'] or ''):<13} hints {r['hints_used'] or 0}  {r['duration_min'] or '?'} min")

    print_concepts(con)
    level, picks = suggest(con, "interview", 3, args.last)
    print("\nSuggested next problems:")
    for p in picks:
        print(f"  - {p['slug']} (L{p['level']}): stresses {', '.join(p['stresses'])}")


def print_concepts(con):
    rows = con.execute("SELECT slug, status FROM concepts ORDER BY updated_at").fetchall()
    if not rows:
        return
    groups = {}
    for r in rows:
        groups.setdefault(r["status"], []).append(r["slug"])
    print("\nConcepts:")
    for status in ("learning", "ok", "strong", "new"):
        if status in groups:
            print(f"  {status:<9} {', '.join(groups[status])}")


def cmd_next(args):
    con = connect()
    level, picks = suggest(con, args.mode, args.n)
    print(f"Current level: {level}  (mode: {args.mode})")
    for p in picks:
        print(f"  {p['slug']:<20} L{p['level']}  stresses: {', '.join(p['stresses'])}")


def cmd_problems(_args):
    con = connect()
    cat = load_catalog()
    level = current_level(con)
    hist = {}
    for r in con.execute(
            """SELECT problem, mode, COUNT(*) AS c, MAX(overall) AS best
               FROM sessions WHERE problem IS NOT NULL GROUP BY problem, mode"""):
        hist.setdefault(r["problem"], {})[r["mode"]] = (r["c"], r["best"])
    print(f"Unlocked up to level {level}\n")
    print(f"  {'slug':<20}{'lvl':<5}{'coach':<12}{'interview':<12}patterns")
    for p in cat["problems"]:
        h = hist.get(p["slug"], {})
        def fmt(m):
            if m not in h:
                return "-"
            c, best = h[m]
            return f"{c}x best {best:.1f}" if best is not None else f"{c}x"
        lock = "" if p["level"] <= level else " (locked)"
        print(f"  {p['slug']:<20}L{p['level']:<4}{fmt('coach'):<12}{fmt('interview'):<12}"
              f"{', '.join(p['patterns'])}{lock}")


def cmd_history(args):
    con = connect()
    q = "SELECT * FROM sessions"
    params = ()
    if args.problem:
        q += " WHERE problem = ?"
        params = (args.problem,)
    q += " ORDER BY session_date DESC, id DESC LIMIT 30"
    for r in con.execute(q, params):
        print(f"#{r['id']:<4} {r['session_date']}  {r['mode']:<9} {(r['problem'] or r['topic'] or '-'):<22}"
              f" overall {r['overall'] if r['overall'] is not None else '-':<5} {r['verdict'] or ''}  {r['attempt_dir'] or ''}")


def upsert_concept(con, slug, status, note=None):
    if status not in ("new", "learning", "ok", "strong"):
        sys.exit("status must be new|learning|ok|strong")
    con.execute(
        """INSERT INTO concepts (slug, status, note, updated_at) VALUES (?,?,?,?)
           ON CONFLICT(slug) DO UPDATE SET status = excluded.status,
               note = COALESCE(excluded.note, concepts.note), updated_at = excluded.updated_at""",
        (slug, status, note, datetime.now().isoformat(timespec="seconds")))


def cmd_concept(args):
    con = connect()
    with con:
        upsert_concept(con, args.slug, args.status, args.note)
    print(f"{args.slug} -> {args.status}")


def cmd_concepts(_args):
    con = connect()
    rows = con.execute("SELECT * FROM concepts ORDER BY updated_at").fetchall()
    if not rows:
        print("No concepts tracked yet.")
    for r in rows:
        print(f"  {r['slug']:<28} {r['status']:<9} {r['updated_at']}  {r['note'] or ''}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="LLD practice tracker")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(fn=cmd_init)
    p = sub.add_parser("log"); p.add_argument("file"); p.set_defaults(fn=cmd_log)
    p = sub.add_parser("report"); p.add_argument("--last", type=int, default=5); p.set_defaults(fn=cmd_report)
    p = sub.add_parser("next")
    p.add_argument("--mode", choices=["interview", "coach"], default="interview")
    p.add_argument("--n", type=int, default=3); p.set_defaults(fn=cmd_next)
    sub.add_parser("problems").set_defaults(fn=cmd_problems)
    p = sub.add_parser("history"); p.add_argument("--problem"); p.set_defaults(fn=cmd_history)
    p = sub.add_parser("concept"); p.add_argument("slug"); p.add_argument("status")
    p.add_argument("--note"); p.set_defaults(fn=cmd_concept)
    sub.add_parser("concepts").set_defaults(fn=cmd_concepts)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
