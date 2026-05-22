## 2024-05-19 - Supabase Count Aggregation Optimization
**Learning:** Supabase Dart SDK v2.x requires `.count(CountOption.exact)` to directly execute the query and return a `Future<int>`. Previous versions or other SDKs might return a response object, but v2.x simplifies this. When performing multiple counts, chaining these futures via `Future.wait` allows parallel database aggregation, avoiding sequential query delays.
**Action:** Use parallel `.count()` with `Future.wait` instead of `.select()` when calculating multiple subset aggregations to avoid O(N) bottlenecks in Dart.
