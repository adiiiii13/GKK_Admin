## 2024-06-09 - O(N) Database Aggregation Bottlenecks
**Learning:** Fetching full data lists with `.select()` just to count records (e.g. for statistics cards) creates O(N) memory and network bottlenecks.
**Action:** Always use database-side aggregates via `.count(CountOption.exact)` executed in parallel (`Future.wait`) when calculating statistics.
