## 2025-06-07 - Supabase O(N) local counting bottleneck
**Learning:** Fetching full rows via `.select('status')` to iterate locally creates O(N) memory and network bottlenecks when only status counts are needed. This is an anti-pattern when database-side aggregation exists.
**Action:** Always use database-side aggregates via `.count(CountOption.exact)` with `Future.wait` for parallel querying instead of fetching entire lists into Dart memory.
