## 2024-06-27 - N+1 Queries Fetching Agent Details
**Learning:** Found N+1 queries being issued sequentially inside a loop to fetch missing agent emails and `is_banned` status from `support_agents`. This resulted in 2*N queries where N is the number of unique agents.
**Action:** Replaced sequential inside-loop queries with two batched queries using `.inFilter('id', agentIds)` to drastically reduce the number of network roundtrips.
