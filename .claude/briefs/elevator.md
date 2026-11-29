# Interviewer brief: elevator

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Building with N floors and M elevators
- Hall calls (up/down buttons on floors) and car calls (buttons inside)
- Dispatcher assigns hall calls to an elevator
- Elevator states: idle, moving up, moving down, doors open, maintenance
- Capacity/weight limit; simulation is fine (no real hardware)

## Core flows to implement
- Request elevator from a floor with direction
- Dispatch algorithm picks an elevator
- Elevator processes its stops in order (SCAN/LOOK)

## Expected entities
ElevatorSystem/Controller, Elevator (car), ElevatorState, Direction (enum class), Request (hall/car), Dispatcher/SchedulingStrategy, Floor, Display/Button

## What a strong design does
- Scheduling as Strategy (nearest car, SCAN/LOOK, zoning)
- Per-elevator stop sets (up set, down set) for LOOK
- State pattern or clear state machine for car
- Observer for displays
- Concurrency: requests arrive from many floors; controller queue + per-elevator lock

## Follow-ups (pick 1-3, hardest last)
- VIP / fire-emergency mode
- Change dispatch for morning rush (zoning)
- Elevator goes into maintenance mid-trip
- Minimise wait time vs energy

## Common pitfalls to watch for
- Single FIFO queue of requests (elevator zig-zags)
- Controller micromanaging every elevator move
- No direction in hall requests
