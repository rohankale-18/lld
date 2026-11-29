// Module 0 demo: "Design a Coffee Machine" - core flow only (written by coach).
#include <iostream>
#include <map>
#include <optional>
#include <string>

enum class Ingredient { Coffee, Water, Milk };
using Recipe = std::map<Ingredient, int>;  // ingredient -> amount needed

struct MenuItem {
    std::string name;
    int price;  // rupees
    Recipe recipe;
};

class Menu {
    std::map<std::string, MenuItem> items_;
public:
    void add(MenuItem item) { items_[item.name] = std::move(item); }
    std::optional<MenuItem> find(const std::string& name) const {
        auto it = items_.find(name);
        if (it == items_.end()) return std::nullopt;
        return it->second;
    }
};

class Inventory {
    std::map<Ingredient, int> stock_;
public:
    void refill(Ingredient i, int qty) { stock_[i] += qty; }
    bool hasEnough(const Recipe& r) const {
        for (const auto& [ing, qty] : r) {
            auto it = stock_.find(ing);
            if (it == stock_.end() || it->second < qty) return false;
        }
        return true;
    }
    void consume(const Recipe& r) {
        for (const auto& [ing, qty] : r) stock_[ing] -= qty;
    }
};

class CoffeeMachine {  // coordinator: delegates, holds no business detail itself
    Menu menu_;
    Inventory inventory_;
public:
    CoffeeMachine(Menu m, Inventory inv) : menu_(std::move(m)), inventory_(std::move(inv)) {}

    // returns change; prints outcome
    int order(const std::string& drink, int moneyInserted) {
        auto item = menu_.find(drink);
        if (!item) { std::cout << "No such drink: " << drink << "\n"; return moneyInserted; }
        if (!inventory_.hasEnough(item->recipe)) { std::cout << "Out of stock for " << drink << "\n"; return moneyInserted; }
        if (moneyInserted < item->price) { std::cout << "Not enough money\n"; return moneyInserted; }
        inventory_.consume(item->recipe);
        std::cout << "Here is your " << drink << "\n";
        return moneyInserted - item->price;
    }
};

int main() {
    Menu menu;
    menu.add({"Espresso", 80, {{Ingredient::Coffee, 18}, {Ingredient::Water, 30}}});
    menu.add({"Latte", 150, {{Ingredient::Coffee, 18}, {Ingredient::Water, 30}, {Ingredient::Milk, 150}}});

    Inventory inv;
    inv.refill(Ingredient::Coffee, 40);
    inv.refill(Ingredient::Water, 500);
    inv.refill(Ingredient::Milk, 100);

    CoffeeMachine machine(menu, inv);
    std::cout << "Change: " << machine.order("Espresso", 100) << "\n";
    std::cout << "Change: " << machine.order("Latte", 200) << "\n";   // not enough milk
    std::cout << "Change: " << machine.order("Mocha", 200) << "\n";   // not on menu
}
