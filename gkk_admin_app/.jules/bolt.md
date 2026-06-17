## 2024-06-17 - Supabase O(N) Local Counts
**Learning:** Fetching all rows just to count their statuses using `.select()` causes a severe O(N) memory and network bottleneck as the database scales. Supabase's Dart SDK allows direct aggregate counting without downloading rows.
**Action:** Always use `.count(CountOption.exact)` coupled with `.eq()` for counting records, and execute them in parallel using `Future.wait` when aggregating across multiple categories, to maintain O(1) network overhead.
