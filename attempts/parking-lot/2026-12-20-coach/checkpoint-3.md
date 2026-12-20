# TODO: Checkpoint 3 - swappable pricing and the lock (about 20 min)

Checkpoints 1 and 2 are done: main.cpp prints `1 0 150 1`.

1. Include `<memory>` and `<mutex>`. In Spot, declare `id` before `size` to remove the warning.
2. Pricing as a family:
   - [ ] `PricingStrategy`: pure virtual `calculateFee` (same signature, const) + virtual destructor
   - [ ] Rename `Price` to `HourlyPricing`, inherit from `PricingStrategy`, add `override`
   - [ ] `FlatPricing`: one `double amount`, always returns it
3. ParkingLot:

```cpp
unique_ptr<PricingStrategy> pricing;         // replaces Price price
mutex mtx;

ParkingLot(vector<Level> levels, unique_ptr<PricingStrategy> pricing)
    : levels(levels), pricing(move(pricing)) {}

void setPricing(unique_ptr<PricingStrategy> p) { pricing = move(p); }
```

   - [ ] In `exit()`, call `calculateFee` through `pricing` (`.` or `->`?)
   - [ ] `lock_guard<mutex> lock(mtx);` as the first line of `enter()` and `exit()`
4. main():

```cpp
ParkingLot lot(levels, make_unique<HourlyPricing>(rates));
// same as before, but keep b's second ticket:
optional<Ticket> t2 = lot.enter(&b, 3);
cout << t2.has_value() << "\n";              // 1
lot.setPricing(make_unique<FlatPricing>(30));
cout << lot.exit(*t2, 10) << "\n";           // 30
```

Expected output: `1 0 150 1 30`

Then think about: what if the same ticket is used to exit twice?
