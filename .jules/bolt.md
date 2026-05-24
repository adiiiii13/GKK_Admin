
## 2024-05-30 - [Optimize N+1 Queries with Batch inFilter]
**Learning:** Found an N+1 query problem in Dart using `SupabaseClient` for fetching related entities by individual IDs in a loop.
**Action:** Use `.inFilter()` to perform batch queries when fetching related models inside a loop to significantly reduce database requests.
