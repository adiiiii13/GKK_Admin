## 2025-02-24 - Database-side Aggregation for Counts
**Learning:** Fetching all rows via `.select()` and iterating locally to calculate totals creates O(N) memory and network bottlenecks in Supabase Dart SDK.
**Action:** To optimize performance, use database-side aggregates with `.count(CountOption.exact)` (e.g., executing parallel queries via `Future.wait`) which changes the network and memory overhead from O(N) to O(1).
