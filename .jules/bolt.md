## 2024-07-01 - Supabase N+1 Queries and Concurrency
**Learning:** In Supabase, executing multiple `.select()` or `.count()` queries sequentially within loops creates O(N) network overhead. The SDK supports `Future.wait()` to run independent queries concurrently, and `.inFilter()` to batch queries.
**Action:** Always look for opportunities to aggregate queries into single batch calls using `.inFilter()`, or run independent promises concurrently using `Future.wait()` when handling lists or dashboard stats.
