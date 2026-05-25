# Performance Rationale

## The Problem
The `getStatusCounts` methods in both `DeliveryApplicationsService` and `KitchenApplicationsService` were suffering from an O(N) memory and network bottleneck.

Previously, the methods executed a query like:
```dart
final data = await _supabase!.from('table').select('status');
```
This loaded all records matching the query into application memory, iterating over the full list to count occurrences of each status locally. As the number of applications grows, this significantly increases memory consumption, network bandwidth, and application unresponsiveness on the main thread.

## The Solution
We've replaced the local iteration with parallel database-side counting utilizing Supabase's `count` operator along with `Future.wait`:

```dart
final results = await Future.wait([
  _supabase!.from('table').count(CountOption.exact).eq('status', 'PENDING'),
  _supabase!.from('table').count(CountOption.exact).eq('status', 'APPROVED'),
  _supabase!.from('table').count(CountOption.exact).eq('status', 'REJECTED'),
]);
```

## Impact
- **Network Load**: Reduced from downloading N records to just downloading a constant number of integer values (O(1)).
- **Memory Consumption**: Decreased significantly since the app no longer instantiates large Dart lists/maps for counting (O(1)).
- **Execution Time**: Parallelizing the database-side counts ensures minimal latency, letting the database handle aggregations, which is what it's optimized for.
