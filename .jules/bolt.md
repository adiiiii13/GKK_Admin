## 2024-05-28 - Database-side Aggregations

**Learning:** In Supabase Dart SDK v2.x, calling `.count(CountOption.exact)` directly executes the query and returns a `Future<int>`. Avoid using `.select()` first if you just need the row count, as downloading full tables just to sum them up causes O(N) memory/network usage bottlenecks.

**Action:** Whenever counting rows based on filters, use `.count(CountOption.exact).eq(...)` directly on the table, and execute multiple queries concurrently via `Future.wait` to retrieve aggregated values rapidly.
