# Interviewer brief: ride-sharing

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Riders request a ride from A to B; drivers nearby get matched
- Ride types: auto, mini, sedan, pool (pool optional)
- Fare = base + per km + per min, with surge
- Ride lifecycle: requested -> matched -> driver arriving -> in progress -> completed / cancelled
- Driver location updates frequently; many concurrent requests

## Core flows to implement
- requestRide(rider, src, dst, type) -> match a driver
- Ride state transitions
- Fare calculation

## Expected entities
Rider, Driver, Vehicle, Location, Ride, RideStatus/State, RideType, MatchingStrategy, FareStrategy (+ surge), DriverLocationService, TripService, Payment

## What a strong design does
- Matching as Strategy (nearest, highest-rated, pool-aware)
- Fare as Strategy/Decorator (base + surge + discounts)
- Ride state machine with valid transitions
- Concurrency: a driver must not be matched to two rides - atomic driver reservation

## Follow-ups (pick 1-3, hardest last)
- Add pool rides
- Driver doesn't accept within 10s - rematch
- Surge by area/time
- Rider cancels after driver arrives - fee

## Common pitfalls to watch for
- Driver matched twice under concurrency
- Fare logic with if-chains on ride type
- Modelling GPS/maps in detail instead of an interface
