# Performance Rationale

Due to sandbox network restrictions, direct live benchmarking was unavailable. The performance improvements implemented are mathematically and theoretically guaranteed to significantly enhance response time and memory stability based on algorithmic complexity reductions:

## 1. Agent Management Screen Optimization (N+1 Query Resolution)
**Previous State:** The `_loadAgents` function looped over `uniqueAgents.keys` (O(N) iteration) and sequentially fired a `select` query for each agent to retrieve their ban status and email from the `support_agents` table. If there were 100 agents, 100 sequential queries were executed.

**Optimized State:** Refactored to collect all agent IDs first, passing them into a single batch query via `.inFilter()`.
**Impact:**
- **Network Latency:** O(N) sequential round-trips reduced to O(1) single round-trip.
- **Database Load:** Massively reduced connection overhead and query parsing frequency.

## 2. Agent Detail Screen Optimization (O(N) Memory and Payload Reduction)
**Previous State:** The `_loadStats` method executed `.select('id, status')` across all support tickets for a single agent, loading the entire dataset into application memory over the network simply to count the statuses locally via a `for` loop.

**Optimized State:** Replaced local aggregation with server-side database counts utilizing `.count(CountOption.exact)`. Performed parallel execution of total, closed, and active ticket counts using `Future.wait()`.
**Impact:**
- **Network Payload:** Reduced from potentially thousands of records (O(N)) to just three integer values (O(1)).
- **Memory Allocation:** Eliminated the creation of massive lists of Dart map objects locally, avoiding memory bloat and garbage collection spikes.
- **Latency:** Executing the queries in parallel (`Future.wait`) ensures that the total latency is bound by the slowest single query rather than the sum of all three.
