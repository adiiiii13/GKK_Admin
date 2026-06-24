## 2024-06-24 - Supabase Aggregate Count Optimization
**Learning:** Downloading all rows using `.select()` just to loop through and count them introduces significant O(N) memory overhead and data download issues.
**Action:** To perform a pure aggregate count without downloading rows, use concurrent exact count queries (e.g., `client.from('t').count(CountOption.exact).eq(...)`) with `Future.wait`.
