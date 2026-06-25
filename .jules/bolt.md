## 2025-03-09 - Found an N+1 issue in Agent Management Screen
**Learning:** The agent management screen was fetching agent details and ban status using an N+1 loop because they weren't natively fetched using `.inFilter()` or by utilizing Supabase relations.
**Action:** When fetching supplementary data for a list of items, always batch the query using `.inFilter()` to request all missing records in one go instead of hitting the database repeatedly inside a loop.
