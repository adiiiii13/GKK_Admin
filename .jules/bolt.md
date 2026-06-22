## 2024-06-22 - Supabase Aggregate Counts
**Learning:** Using `.select()` and downloading all rows just to count them is an O(N) network anti-pattern that slows down the app significantly as the dataset grows.
**Action:** Always use `.count(CountOption.exact)` (without `.select()`) directly on the Supabase client when only aggregate totals are needed. For multiple related counts, execute them concurrently using `Future.wait()`.
