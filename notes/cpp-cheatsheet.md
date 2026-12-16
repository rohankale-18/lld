# C++ cheat sheet for LLD

Short revision notes. One line of meaning, one line of code, and a gotcha where there is one.

## Classes & encapsulation

| Term | Meaning | Example |
|---|---|---|
| `class` vs `struct` | Same thing; `class` members are **private** by default, `struct` are **public**. Use `struct` for plain data bags. | `struct MenuItem { string name; int price; };` |
| `private` / `public` | Private state, public behaviour. | `private: int balance_;` |
| Invariant | A rule the object always keeps true (e.g. balance ≥ 0). Enforce it inside methods. | `withdraw()` checks before subtracting |
| Setter smell | `setX()` for every field = public data with extra steps. Prefer **action** methods. | `deposit()` not `setBalance()` |
| Anemic model | Classes are just data; all logic sits in a "Manager". Interviewers mark it down. | — |
| `const` method | Promises not to modify the object. Put it on every getter/query. | `int balance() const;` |
| `explicit` | Stops a constructor being used for silent conversions. Put it on 1-arg constructors. | `explicit Circle(double r);` |
| Initializer list | Sets members before the body runs. Preferred over assigning in the body. | `Circle(double r) : r_(r) {}` |
| `};` vs `}` | **Classes** end with `};`. Functions end with `}`. | — |

| `enum class` | Fixed list of named options. Names don't leak and don't silently convert to int. Write `Type::Value`. | `enum class SpotType { Small, Large };` → `SpotType::Large` |
| `optional<T>` (C++17) | "Maybe a result." `return nullopt;` for none; check with `if (x)`, read with `*x`. Beats `-1` / `nullptr`. | `optional<int> findFreeSpot(SpotType t) const;` |
| Default member value | Give a member its starting value where it's declared. | `bool occupied_ = false;` |
| By value vs `unique_ptr` in a vector | One concrete type → `vector<Spot>`. Interface with subclasses → `vector<unique_ptr<Shape>>`. Use unique_ptr for **polymorphism**, not by default. | — |
| `push_back` vs `emplace_back` | `push_back(Spot(1, t))` copies/moves in an object; `emplace_back(1, t)` builds it in place from constructor args. | — |

## Interfaces & polymorphism

| Term | Meaning | Example |
|---|---|---|
| `virtual` | Decide **at runtime** which version to call, from the real object. Without it, the declared type decides. | `virtual double area() const;` |
| Pure virtual `= 0` | No body; subclasses must implement it. The class becomes abstract (can't be created directly). | `virtual double area() const = 0;` |
| Interface (C++) | A class with only pure virtual methods plus a virtual destructor. | `class Shape { ... };` |
| `override` | The compiler checks that you really are overriding. Catches typos and a missing `const`. **Always write it.** | `double area() const override;` |
| Virtual destructor | Any class with a virtual method needs one, or deleting via a base pointer skips the child's destructor (UB / leak). | `virtual ~Shape() = default;` |
| `= default` | "Compiler, write the normal version for me." | `~Shape() = default;` |
| Slicing | Copying a `Circle` into a `Shape` value cuts off the Circle part. That's why polymorphic objects go in containers as pointers. | ❌ `vector<Shape>` ✅ `vector<unique_ptr<Shape>>` |

## Ownership & pointers

| Term | Meaning | Example |
|---|---|---|
| `unique_ptr<T>` | Sole owner; deletes the object automatically. **Default choice.** Can't be copied, only moved. | `unique_ptr<Engine> engine_;` |
| `make_unique<T>(...)` | Creates the object and the unique_ptr in one step. Never write `new` yourself. | `make_unique<Circle>(2.0)` |
| `shared_ptr<T>` | Several owners; deleted when the last one goes. Rare in LLD, so don't reach for it by habit. | — |
| `T*` / `T&` | Non-owning: "I use it, I don't own it". | `void print(const Shape& s);` |
| `move(x)` | Hands ownership over (needed for unique_ptr). | `engine_(move(e))` |
| RAII | Resources are released in destructors automatically, so no manual `delete`. | unique_ptr is RAII |
| `new` / `delete` by hand | ❌ Avoid in interviews. | — |

## Everyday syntax

| Term | Meaning | Example |
|---|---|---|
| Passing parameters | Small (`int`, `bool`, `double`, `enum class`) → **by value**. Big (`string`, `vector`, classes) → **`const T&`**. Plain `T&` only if you mean to modify the caller's object; it **can't** take a temporary like `SpotType::Large`. | `find(SpotType t)`, `add(const Spot& s)` |
| Getters live in the owning class | Another class can't read `private` members. Put `type()`/`isFree()` **on `Spot`**, not in `Garage`. | `s.isFree()` not `s.occupied_` |
| `.` vs `->` | Object or reference → `.` (`s.type()`). Pointer / `unique_ptr` → `->` (`p->area()`). | — |
| `!x` vs `x == false` | Write `!s.occupied()`; it's the idiomatic form. | — |
| `for (const auto& x : v)` | Loop by reference: no copy. **Default loop.** Plain `auto x` copies, which fails for unique_ptr. | `for (const auto& s : shapes)` |
| `constexpr` | A constant known at compile time. Use it to name magic numbers. | `constexpr double kPi = 3.14159265358979;` |
| `"\n"` vs `endl` | `endl` also flushes, which is slower. Prefer `"\n"`. | — |
| `using namespace std;` | OK in a `.cpp`. **Never in a header.** | — |

## Design ideas

| Term | Meaning |
|---|---|
| Composition ("has-a") | Build objects out of parts held as members. `Car` has a `unique_ptr<Engine>`. **Prefer this.** |
| Inheritance ("is-a") | Only when the child is truly usable wherever the parent is. Best for *implementing an interface*. |
| Is-a test | "Can I use the child **everywhere** the parent is used, with no surprises?" Yes → inherit. No, or "I just want its methods" → compose. |
| Inheriting for reuse ❌ | `Stack : vector<int>` exposes `insert`/`[]` and breaks LIFO. Fix: Stack **has-a** private vector (that's how `std::stack` is built). |
| `Penguin : Bird::fly()` ❌ | Penguin can't be used where a flying Bird is expected. Fix the hierarchy: move `fly()` to a `Flyable` interface, or compose a `FlyBehaviour`. (LSP, Module 3) |
| Roles that change | Promotion etc.: an object can't change class at runtime, so `Employee` has-a `Role` beats `Manager : Employee` when roles change. |
| Dependency injection | Whoever builds the object picks the concrete parts and passes them in; the class only knows the interface. `Car(make_unique<ElectricEngine>(), ...)` |
| Query vs command | Query = answers a question, `const`, no side effects (`findFreeSpot`). Command = changes state, not `const` (`park`, `leave`). Keep them separate. |
| Return, don't print | Domain classes return `optional`/`bool`/values; the caller (UI, `main`) decides what to print. |
| Class explosion | Inheriting for every combination (PetrolManualCar...). Fix: compose the parts that vary. |
| Coordinator class | The class named after the system (`CoffeeMachine`, `ParkingLot`). It delegates to the others; keep it thin, so it doesn't become a God class. |
