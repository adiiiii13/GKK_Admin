## 2024-05-24 - Supabase Counting Performance
**Learning:** To count records efficiently with Supabase Dart SDK v2.x, use `.count(CountOption.exact)` (e.g., executing parallel queries via `Future.wait`). Do not fetch full lists using `.select()` and iterate locally, as this causes O(N) memory and network bottlenecks.
**Action:** Always prefer database-side aggregates using `.count` instead of fetching lists when only the count is needed. Avoid using `.select()` if you only need the count.
