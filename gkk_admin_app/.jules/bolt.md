## 2024-07-06 - Optimize Supabase Count Queries
**Learning:** Using `.select()` and downloading all rows just to get a count causes an O(N) network bottleneck in the Supabase Dart SDK.
**Action:** Use `.count(CountOption.exact)` directly (without `.select()`) to perform a pure aggregate count on the server, avoiding unnecessary data transfer. Use `Future.wait` for concurrent count queries.
