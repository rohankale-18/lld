# Interviewer brief: bookmyshow

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Cities -> cinemas -> screens -> shows (movie, time)
- Seat types with different prices
- User picks seats, seats held for ~10 min while paying, then booked
- Many users try to book the same seat concurrently - exactly one must win
- Cancellation with refund; search movies by city/date

## Core flows to implement
- Search shows
- holdSeats(show, seats, user) -> fails if any seat taken
- confirmBooking(holdId, payment)
- Release expired holds

## Expected entities
City, Cinema, Screen, Seat, Show, ShowSeat (per-show seat state), Movie, Booking, SeatHold/Lock, Payment, PricingStrategy, SeatLockProvider

## What a strong design does
- ShowSeat (seat state per show) is the key modelling insight
- Seat locking behind an interface (in-memory with expiry now, Redis later)
- Atomic all-or-nothing hold: lock seats in a consistent order (sorted ids) to avoid deadlock
- Payment as Strategy; booking state machine (held -> confirmed / expired / cancelled)

## Follow-ups (pick 1-3, hardest last)
- Two users select overlapping seats at the same time - walk through
- Dynamic pricing for peak shows
- Notify user before show (Observer)
- Hold timeout handling

## Common pitfalls to watch for
- Seat has a booked flag (shared across all shows)
- Check-then-book without a lock
- Locking seats one by one in user order (deadlock)
