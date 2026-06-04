## 2024-06-04 - N+1 Queries in Supabase Flutter
**Learning:** Found N+1 database querying loops in agent_management_screen.dart using `.maybeSingle()`.
**Action:** Replaced O(N) queries with a single batch fetch using `.inFilter('id', ids)`.
