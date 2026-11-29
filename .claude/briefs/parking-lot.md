# Interviewer brief: parking-lot

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Multiple floors; each floor has spots of types: bike, compact (car), large (truck/bus), EV optional
- Entry and exit gates (multiple)
- Ticket issued at entry; payment at exit; hourly pricing that differs by vehicle/spot type
- Multiple gates operate concurrently
- No reservations, no UI; display board showing free spots per type is nice-to-have

## Core flows to implement
- park(vehicle) -> Ticket (find a suitable free spot)
- unpark(ticket) -> fee, free the spot
- Count free spots per type

## Expected entities
ParkingLot, Floor, ParkingSpot (type, occupied), Vehicle + VehicleType, Ticket, EntryGate/ExitGate, SpotAllocationStrategy, PricingStrategy, Payment

## What a strong design does
- Spot allocation is a Strategy (nearest, per-floor, random)
- Pricing is a Strategy keyed by vehicle/spot type; no switch in ParkingLot
- Vehicle->spot compatibility in a mapping or a method, not if-chains
- Spot assignment is atomic: lock per floor or per spot type, check-and-occupy under one lock
- Ticket stores entry time, spot, vehicle; fee computed from duration by PricingStrategy

## Follow-ups (pick 1-3, hardest last)
- Add EV spots with charging fee
- Two cars arrive at two gates and both see the last spot free - fix it
- Weekend/peak pricing
- Reserve a spot in advance
- Display board updates live (Observer)

## Common pitfalls to watch for
- ParkingLot god class doing allocation, pricing and payment
- Vehicle subclasses carrying parking logic
- Ignoring the race on the last free spot
- Singleton ParkingLot used as a global
