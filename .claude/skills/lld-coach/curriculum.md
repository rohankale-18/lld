# LLD Curriculum (C++) — from zero to interview-ready

Each module has concept slugs (tracked with `python scripts/lld.py concept <slug> <status>`).
A module is "done" when every slug is at least `ok`. Rough pace: one module per 1–2 sessions.

---

## Module 0 — What an LLD interview actually is
Slugs: `lld-interview-format`

Teach (show, don't just tell — walk through a mini example):
- LLD (machine coding / object-oriented design) = design the classes, interfaces and interactions for a
  self-contained system, then write the core code. Not distributed systems (that's HLD).
- Typical format, 45–60 min:
  1. **Clarify requirements** (5–8 min) — the prompt is deliberately vague ("Design a parking lot").
  2. **Identify entities + relationships** (5–10 min) — nouns → classes, verbs → methods.
  3. **Class diagram / interfaces** (10 min) — usually in text or on a whiteboard.
  4. **Code the core flows** (15–25 min) — compilable-ish C++, not every getter.
  5. **Follow-ups** (5–10 min) — "add a new vehicle type", "make it thread-safe", "change pricing".
- What's evaluated: requirement scoping, modeling, SOLID, patterns used *for a reason*, extensibility,
  code quality, concurrency awareness, communication. Map these to the 14 dimensions in `catalog.json`.
- Two styles exist: "design discussion + some code" (most product companies in India) and
  "machine coding round" (90–120 min, fully working code — Flipkart, Swiggy, PhonePe style). The interviewer
  skill defaults to the first; offer machine-coding style later.

## Module 1 — C++ OOP essentials for LLD
Slugs: `cpp-classes-encapsulation`, `cpp-interfaces-abstract`, `cpp-virtual-dtor-polymorphism`,
`cpp-ownership-smart-pointers`, `cpp-composition-vs-inheritance`, `cpp-enum-class-const`

- Encapsulation: private state, public behaviour, invariants enforced in methods (not setters for everything).
- Interfaces in C++ = abstract class with pure virtual functions + `virtual ~X() = default;`.
- Runtime polymorphism via `virtual`/`override`; why a missing virtual destructor leaks/UB.
- Ownership: `std::unique_ptr` (sole owner), `std::shared_ptr` (shared, rare in LLD), raw pointer/reference
  = non-owning. Constructor injection of dependencies (`std::unique_ptr<PricingStrategy>`).
- Composition ("has-a") vs inheritance ("is-a"); prefer composition; inheritance only for true substitutability.
- `enum class`, `const` methods, `explicit` constructors, `std::optional` for "maybe found".
Exercise: write `Shape` interface + `Circle`/`Rectangle`, store in `std::vector<std::unique_ptr<Shape>>`,
compute total area. Then the coach introduces a bug (no virtual dtor / object slicing) and asks them to spot it.

## Module 2 — Modeling: entities and relationships
Slugs: `modeling-nouns-verbs`, `uml-relationships`, `class-diagram-text`

- Noun/verb extraction from requirements; separating entities (Vehicle, Spot) from services/managers
  (ParkingService) — and avoiding the "everything in a Manager" anemic model.
- Association, aggregation, composition, inheritance, dependency — what each looks like in C++
  (member object vs `unique_ptr` vs reference vs parameter).
- Writing a class diagram in plain text / Mermaid so it can be discussed in an interview.
Exercise: model a library (Book, BookCopy, Member, Loan) — the Book vs BookCopy distinction is the lesson.

## Module 3 — SOLID, one principle at a time
Slugs: `srp`, `ocp`, `lsp`, `isp`, `dip`

For each: the smell in C++ code → why it hurts → refactor. Give a small smelly snippet, have them refactor it.
- SRP: `Invoice` that calculates, prints and saves → split.
- OCP: `switch (vehicleType)` for pricing → `PricingStrategy` interface.
- LSP: `Square : Rectangle`, `Penguin : Bird::fly()` → rethink hierarchy.
- ISP: fat `Worker { work(); eat(); }` interface → split.
- DIP: `NotificationService` doing `new EmailSender` → inject `INotifier`.

## Module 4 — Design patterns that show up in LLD rounds
Slugs: `pattern-strategy`, `pattern-state`, `pattern-observer`, `pattern-factory`, `pattern-singleton`,
`pattern-decorator`, `pattern-command`, `pattern-chain-of-responsibility`, `pattern-builder`, `pattern-adapter`

For each: the problem it solves, a 20–40 line C++ sketch, *when not to use it*, and which catalog problems use it.
Order: Strategy → Factory → Observer → State → Singleton (and why it's usually a smell) → Decorator → Command →
Chain of Responsibility → Builder → Adapter.

## Module 5 — Concurrency basics for LLD
Slugs: `concurrency-shared-state`, `cpp-mutex-lock-guard`, `cpp-atomic`, `concurrency-check-then-act`

- Spotting shared mutable state (spot allocation, seat booking, token buckets).
- `std::mutex` + `std::lock_guard`/`std::scoped_lock`, `std::atomic`, `std::condition_variable` (for pub-sub).
- The check-then-act race ("is seat free?" then "book seat") and fixing it; lock granularity; deadlock from
  inconsistent lock order.

## Module 6 — The interview playbook
Slugs: `playbook-requirements`, `playbook-time-boxing`, `playbook-followups`

- A reusable checklist of clarifying questions (actors, core use cases, scale/concurrency, out of scope).
- Time-boxing each phase; saying assumptions out loud; what to code vs what to stub.
- Handling follow-ups: show where the change goes and how little else changes (that's the OCP payoff).

---

## Guided problems (after Modules 0–3, interleave with 4–5)

Do these *with* the coach before mocking them with the interviewer:
1. `tic-tac-toe` — first end-to-end walkthrough, coach drives heavily.
2. `parking-lot` — the canonical one; Strategy + Factory + a concurrency follow-up.
3. `vending-machine` — State pattern.
4. `library-management` — modeling (Book vs BookCopy), Observer for holds.
5. `logger` — Chain of Responsibility, Singleton discussion, thread safety.
Then move to level-2 problems, alternating: coach on one, mock interview on a different one.

**Graduation signal:** Modules 0–4 at `ok`+, and 3 guided problems done → start mock interviews.
