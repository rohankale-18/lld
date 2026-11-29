# LLD practice (C++)

Personal low-level design practice repo. Two skills:
- **lld-coach** — teaches from zero (curriculum in `.claude/skills/lld-coach/curriculum.md`) and walks guided problems.
- **lld-interview** — realistic mock interview, then a scored debrief.

Both log every session to `data/lld.db` via `python scripts/lld.py log <review.json>` (format: `docs/review-format.md`).

Layout
- `problems/catalog.json` — problems, scoring dimensions, mistake tags (single source of truth).
- `.claude/briefs/<slug>.md` — interviewer-only notes per problem. Never show these to the user during practice.
- `attempts/<slug>/<date>-<mode>/` — the user's requirements, design.md, C++ code, review.json.
- `attempts/_concepts/` — concept exercises from coach sessions.

Rules
- The user writes the design and code; Claude reviews, asks and scores. Don't write their solution unless they ask.
- C++17. Compile with `g++ -std=c++17 -Wall -Wextra` (or clang++ / MSVC `cl /std:c++17 /EHsc`).
- Windows laptop: if `python` isn't found, use `py` or `uv run python`.
- If the user just says "let's practice LLD" without saying which, ask: coach or mock interview?
