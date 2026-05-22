# Performance Optimization Rationale

**Issue**: `getStatusCounts` in `DeliveryApplicationsService` and `KitchenApplicationsService` fetched all application records via `.select('status')` and iterated through them to count the statuses locally.
**Impact**: O(N) memory allocation and network bandwidth scaling linearly with the number of applications. This approach risks breaking the app or causing out-of-memory crashes on large datasets.
**Optimization**: Replaced local counting with parallel database aggregations using Supabase's `.count(CountOption.exact)`.
**Theoretical Gain**: Changes the complexity from O(N) data transfer/memory to O(1), returning just fixed integers. Network transfer drops from kilobytes/megabytes to a few bytes.
