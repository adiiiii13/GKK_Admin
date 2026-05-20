# Performance Rationale

**Optimization**: Replaced full list fetch with database-side aggregates in `getStatusCounts`.

**Previous State**: Used `.select('status')` to fetch all rows, resulting in an O(N) network payload and memory usage where N is the total number of applications. The application then iterated over this list locally to compute counts.

**New State**: Uses `.count(CountOption.exact)` executed in parallel via `Future.wait`. This pushes the counting operation to the Supabase database.

**Impact**: Reduces the network payload and local memory usage from O(N) to O(1). This eliminates bottlenecks that would occur as the number of applications grows.
