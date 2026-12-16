# LLD interview tips

Tips collected from coach sessions, grouped by the interview phase where you use them.
Read through it before a mock or real round.

## Phase 1: Clarify requirements (5–8 min)

| Tip | When / how to use it |
|---|---|
| **Ask before designing.** The prompt is vague on purpose. | First thing, every time. Never start drawing classes straight away. |
| **Name specific features** instead of asking "what features?" | "Do we handle payment? Ingredient stock? Refills?" An open question gets "you tell me". |
| **Ask who the actors are.** | "Who uses it: customer only, or an admin who refills/configures too?" Each actor usually brings its own use cases. |
| **Ask what will change.** | "Is the menu fixed, or should adding a new drink be easy?" It tells you where you need an interface. |
| **Say what's out of scope, out loud.** | End of requirements: "I'll leave out add-ons, concurrency and hardware for now." It saves time and shows maturity. |
| **Write the agreed requirements down.** | A short bullet list you can point back to later. |

## Phase 2: Entities & relationships (5–10 min)

| Tip | When / how to use it |
|---|---|
| **Nouns become classes, verbs become methods.** | Read the requirements back and underline them. |
| **Find the coordinator.** It's usually named after the system (`CoffeeMachine`, `ParkingLot`, `VendingMachine`). | It receives the user's request and delegates to the other classes. Keep it **thin**; if it does everything, it's a God class. |
| **Stick to the agreed scope.** Don't build features nobody asked for. | E.g. don't design 5 payment types when the requirement said "insert money". Mention it as a possible extension instead. |
| **One job per class**, stated in one line. | "Inventory: tracks stock and nothing else." If you need "and" twice, split it. |
| **Say "X has-a Y, so I'll compose and inject it."** | Whenever one class uses another as a part (`Car` has an `Engine`). Interviewers hear good design. |
| **Don't inherit just to reuse code.** Inherit only for true "is-a". | Before writing `: public X`, ask: "can this be used *everywhere* an X is?" If not, make X a private member. |
| **Give the "why", not just the choice.** | Any design decision (inherit vs compose, which pattern). The reason is what gets scored. |
| **When you see two things varying, compose them.** | Engine × gearbox, vehicle × pricing... inheriting every combination causes a class explosion. |

## Phase 3/4: Class diagram & code (25–35 min)

| Tip | When / how to use it |
|---|---|
| **Put behaviour on the object that owns the data.** | Avoid the *anemic model* (data-only classes plus a Manager doing all the logic). `inventory.consume(recipe)`, not `machine` editing a stock map. |
| **Action methods, not setters.** | `withdraw()` that checks the rule, instead of `setBalance()`. "The class enforces its invariants." |
| **Always give a polymorphic base a `virtual ~X() = default;`.** | Any class with a virtual method. Interviewers check for it. |
| **Always write `override`.** | Every overriding method. |
| **No raw `new`/`delete`.** Use `unique_ptr` + `make_unique`. | Any owned object. Raw owning pointers are an easy point lost. |
| **Domain classes return results; the caller prints.** | `park()` returns `optional<int>`, not `void` + `cout`. Otherwise the caller can't tell which spot it got, and you've mixed logic with display (SRP). |
| **Separate queries from commands.** | `findFreeSpot() const` only answers; `park()` changes state. A "find" that secretly occupies surprises readers. |
| **Find-and-act in one method of the owning class.** | `park()` finds *and* occupies. Find-then-occupy as two steps from outside breaks encapsulation, and races when two cars arrive at once (classic concurrency follow-up). |
| **Say what you're skipping.** | "I'd pull payment into its own class; skipping for time." Naming what you skip counts nearly as much as writing it. |
| **Name magic numbers** (`constexpr double kPi`). | Prices, limits, constants. A code-quality signal. |
| **Machine-coding rounds run your code.** Output and typos matter. | Flipkart, Swiggy, PhonePe style rounds: test it, read the output once before saying "done". |

## Phase 5: Follow-ups (5–10 min)

| Tip | When / how to use it |
|---|---|
| **Ask "what new thing does this introduce?"** before editing existing methods. | It's often a new class (`Order` for add-ons), not more `if`s in the coordinator. |
| **Show where the change lands, and what stays untouched.** | "Only `Order` is new; `Inventory` doesn't even know extras exist." That's the OCP/SRP payoff they're looking for. |
