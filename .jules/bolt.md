## 2024-06-15 - N+1 query optimization via Database-side aggregations
**Learning:** In Dart/Supabase applications fetching all rows then counting in memory is extremely inefficient (O(N)). `getStatusCounts` fetched every row from applications table just to count status.
**Action:** Use parallel `.count(CountOption.exact)` queries via `Future.wait` to aggregate counts directly in the database.
