# LLD Practice (C++)

Practice low-level design in VS Code with Claude Code. A coach teaches you, a separate interviewer mocks you,
and a local SQLite DB tracks your weak spots.

## Use it

Open this folder in VS Code, start Claude Code, and say:

- **"Coach me on LLD"** → `lld-coach`. Starts with what an LLD interview even is, then OOP in C++, SOLID,
  patterns, concurrency, and guided problems. Teaches concepts fully; for your designs it hints first and only
  gives the full solution when you ask.
- **"Mock LLD interview"** (optionally "on parking-lot") → `lld-interview`. Strict, in-character interviewer,
  45 min (or 90-min machine coding), then verdict + scorecard + what a strong answer looked like.

(You can also type `/lld-coach` or `/lld-interview`.)

## See your progress

```
python scripts/lld.py report      # weak dimensions, trends, recurring mistakes, suggested problems
python scripts/lld.py problems    # all problems + your attempts (harder levels unlock as you improve)
python scripts/lld.py next        # what to practice next
python scripts/lld.py history     # past sessions
python scripts/lld.py concepts    # curriculum progress
```

Python standard library only — nothing to install. Your work goes in `attempts/`.

## Suggested path

1. Coach: Modules 0–3 (format, C++ OOP, modeling, SOLID) — about a week of evenings.
2. Coach: guided `tic-tac-toe`, `parking-lot`, `vending-machine` alongside Module 4 (patterns).
3. First mock interview on a level-1 problem you haven't done with the coach.
4. Then alternate: mock → coach on the weakest dimension → mock.
