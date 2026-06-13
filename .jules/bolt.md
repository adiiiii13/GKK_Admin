## 2024-06-13 - Optimize N+1 Queries in Supabase Flutter
**Learning:** Found N+1 database queries happening sequentially inside a loop via `.maybeSingle()` in `agent_management_screen.dart` when loading agent emails and ban statuses. In Supabase, these sequential roundtrips scale poorly as N grows.
**Action:** Replaced sequential queries inside the loop with a single batched query using `.inFilter('id', agentIds)` before the loop. This successfully transformed N roundtrips into 1 batched query, proving effective for reducing database overhead in lists.
