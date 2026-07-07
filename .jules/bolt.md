## 2024-07-07 - Resolved N+1 query in Supabase Flutter SDK
**Learning:** Found an N+1 query bottleneck fetching agent details inside loops.
**Action:** Replaced `.maybeSingle()` inside loops with a single `.inFilter('id', list)` batched query for `support_agents`.
