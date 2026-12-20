# Parking Lot: design (coach session, 2026-12-20)

## Classes

| Class | Knows | Does |
| --- | --- | --- |
| Vehicle (abstract idea; Car, Bike, Truck are children) | plate, type, size | getters |
| Spot | id, size, occupied | canFit, park, free |
| Level | floor, its spots | findFreeSpot |
| Ticket | vehicle, spot, entry time | getters |
| PricingStrategy (HourlyPricing, FlatPricing) | its own rates | calculateFee |
| ParkingLot | levels, pricing, a mutex | enter, exit |

## Relationships

```mermaid
classDiagram
    Vehicle <|-- Car
    Vehicle <|-- Bike
    Vehicle <|-- Truck
    PricingStrategy <|-- HourlyPricing
    PricingStrategy <|-- FlatPricing
    ParkingLot *-- Level
    Level *-- Spot
    ParkingLot *-- PricingStrategy
    Ticket --> Vehicle
    Ticket --> Spot
```

## Decisions and why

- The owner stores the object, everyone else stores a pointer. A copied Spot would be marked taken while the real one stays free.
- Rates depend on vehicle type, not spot size: a bike in a medium spot still pays the bike rate.
- Finding and parking happen under one lock. Otherwise two gates can both see the same free spot (check-then-act).
- Pricing is a Strategy, so a new rule is a new class and exit() doesn't change.
- Free the spot only after payment. A used ticket must not be accepted twice.
