## 2024-05-30 - Fix N+1 Support Agent Query
**Learning:** Found an N+1 query pattern on the Agent Management screen where `_loadAgents` would make an individual database query (`eq('id', agentId)`) for each unique agent to load their email and ban status. This caused performance issues as the number of agents increased.
**Action:** Replaced the loop of single-record queries with a single batch query using `.inFilter('id', agentIds)` on the Supabase client, transforming the database interaction from O(N) to O(1) network overhead.
