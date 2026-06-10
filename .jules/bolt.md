
## 2024-06-10 - Optimizing N+1 Database Queries
**Learning:** In Supabase, executing `.select()` sequentially within a loop causes significant N+1 network/database latency overhead, especially when gathering linked entities (like agent emails and ban statuses).
**Action:** Replace iterative `.select()` calls with batched queries using `.inFilter('id', idsList)` to fetch all related records in a single network request. Suppress any deprecation warnings for `inFilter` if `.in_()` is unavailable or not compatible with the current SDK version setup.
