## 2024-05-20 - Database Aggregates for Counts
**Learning:** Using `.select()` to fetch full lists just to calculate row counts creates O(N) memory and network bottlenecks in Dart/Flutter when working with Supabase.
**Action:** Use database-side aggregates with Supabase's `.count(CountOption.exact)` and parallelize independent queries using `Future.wait` to reduce overhead to O(1).
