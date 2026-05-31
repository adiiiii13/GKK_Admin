## 2024-05-31 - Supabase Aggregates for Counts
**Learning:** Fetching full records using `.select()` and iterating locally to compute counts in Supabase Dart SDK v2.x causes O(N) memory and network bottlenecks.
**Action:** To optimize performance when counting records, use database-side aggregates with `.count(CountOption.exact)` (e.g., executing parallel queries via `Future.wait`) instead.
