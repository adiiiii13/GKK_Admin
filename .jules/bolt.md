## 2024-06-26 - Supabase O(N) Network Overhead from Client-Side Counting
**Learning:** In Supabase Dart SDK, using `.select()` followed by client-side counting causes severe O(N) network overhead and memory usage, as it downloads all rows to the client first.
**Action:** Use `.count(CountOption.exact)` directly without a `.select()` clause to perform pure aggregate counts on the database side, avoiding row downloading. Group multiple independent counts concurrently using `Future.wait()`.
