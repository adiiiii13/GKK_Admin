## 2024-06-11 - Database Aggregate Optimization
**Learning:** Fetching full lists with `.select()` and iterating locally to count records causes O(N) memory and network bottlenecks.
**Action:** Use database-side aggregates with Supabase's `.count(CountOption.exact)` and execute parallel queries via `Future.wait` for performance optimization.
