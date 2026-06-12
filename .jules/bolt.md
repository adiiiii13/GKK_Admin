## 2024-06-12 - Optimize record counting with database aggregates
**Learning:** Using `.select()` to fetch full lists and iterate locally to count records causes O(N) memory and network bottlenecks.
**Action:** Use database-side aggregates with Supabase's `.count(CountOption.exact)` (e.g., executing parallel queries via `Future.wait`) instead of local iteration to significantly improve performance.
