# Interviewer brief: lru-cache

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Generic key/value, fixed capacity
- get and put O(1)
- Evict least recently used on put when full
- Single-threaded first, then thread-safe
- Eviction policy may change later (LFU)

## Core flows to implement
- get(key) -> optional value
- put(key, value)
- eviction

## Expected entities
Cache<K,V>, EvictionPolicy<K> interface -> LRUPolicy, Storage (unordered_map), doubly linked list (std::list + iterator map)

## What a strong design does
- std::list + unordered_map<K, list::iterator>, splice for O(1) move-to-front
- Eviction policy injected (Strategy) so LFU can be added
- Templates for K,V; std::optional for misses
- Thread safety: mutex (note get also mutates order, so shared_mutex doesn't help much)

## Follow-ups (pick 1-3, hardest last)
- Add LFU
- Add TTL expiry
- Make it thread-safe; discuss lock striping
- Add eviction listener callback

## Common pitfalls to watch for
- O(n) list search
- Hand-rolled linked list leaking memory
- Using shared_mutex with get() as a reader even though it reorders
