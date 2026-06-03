
## 2025-03-03 - Database-side Aggregation for Counts
**Learning:** Fetching full datasets with `.select()` just to iterate and count items locally causes O(N) memory and network bottlenecks as the dataset grows.
**Action:** Use Supabase's `.count(CountOption.exact)` with `Future.wait` to perform parallel database-side aggregations for O(1) network payloads.
