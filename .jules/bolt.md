## 2024-05-24 - O(1) Supabase Aggregation Counts
**Learning:** Using `.select()` and local counting for aggregations in Supabase causes O(N) network overhead. The Supabase Dart SDK allows `.count(CountOption.exact)` directly without `.select()` to resolve directly to an integer count, avoiding downloading rows.
**Action:** When counting rows, always use `.count(CountOption.exact)` (optionally with `.eq()` filters) and batch multiple counts concurrently with `Future.wait()` instead of downloading rows for local aggregation.
