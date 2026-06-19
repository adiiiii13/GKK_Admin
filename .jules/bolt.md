## 2024-05-24 - N+1 query optimization using inFilter
**Learning:** Found sequential, individual queries inside for-loops fetching agent properties (N+1 bottleneck) causing high memory and network overhead.
**Action:** Replaced sequential queries with a single batched .inFilter('id', agentIds) query while using // ignore: deprecated_member_use to bypass deprecation warnings on PostgrestFilterBuilder in Supabase Dart SDK.
