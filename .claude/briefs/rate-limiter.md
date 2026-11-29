# Interviewer brief: rate-limiter

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Limit per user/client key, e.g. 100 req/min
- Algorithm should be swappable: token bucket, fixed window, sliding window
- Different limits for different API tiers
- In-process, multi-threaded server
- Return allow/deny (and retry-after if possible)

## Core flows to implement
- allow(clientId) -> bool
- Implement one algorithm fully (token bucket)
- Per-client limiter storage

## Expected entities
RateLimiter interface -> TokenBucketLimiter/FixedWindowLimiter/SlidingWindowLogLimiter, RateLimitConfig, LimiterRegistry/Factory, Clock interface

## What a strong design does
- Algorithm as Strategy, created via Factory from config
- Clock injected for testability (DIP)
- Per-client state map with a lock; per-bucket mutex or atomics to avoid one global lock
- Lazy refill in token bucket (compute tokens from elapsed time)

## Follow-ups (pick 1-3, hardest last)
- Different limits per endpoint and tier
- Make it distributed across servers (talk through Redis/consistent state)
- Memory growth with millions of clients - eviction

## Common pitfalls to watch for
- Background thread refilling every bucket
- Global mutex on every request
- Calling system clock directly everywhere
