## 2024-05-30 - N+1 Query Batching in Supabase Dart SDK
**Learning:** Sequential `.select()` queries inside loops (N+1 problem) create severe network bottlenecks when retrieving related records (e.g., agent details for tickets).
**Action:** Always batch related queries using `.inFilter('column_name', idsList)` for Supabase Dart SDK ^2.3.0 to replace sequential O(N) queries with a single O(1) batched query.
