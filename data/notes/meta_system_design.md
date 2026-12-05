company: Meta
year: 2026
topic: system design
difficulty: hard
source: system_design_prep.md
---
## Consistent hashing
Distribute cache keys across a virtual hash ring so adding or removing a server only remaps k/n keys on average instead of invalidating the entire cache.

## Rate limiter algorithms
Token bucket allows short bursts of traffic up to bucket capacity while enforcing a steady refill rate. Sliding window log tracks exact timestamps for strict precision at higher memory cost.

## Database sharding
Split large tables horizontally across multiple database instances using a shard key like user_id. Avoid cross-shard joins and watch out for celebrity hotspot keys.
