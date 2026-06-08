## 2024-05-18 - Batch Queries in Supabase
**Learning:** In the current Supabase Dart setup (v2.3.0), resolving N+1 database queries requires using the deprecated `.inFilter()` method because `.in_()` is not available on `PostgrestFilterBuilder`.
**Action:** Group IDs and use `.inFilter('id', ids.toList())` with `// ignore: deprecated_member_use` to fetch batched records, instead of running `.select()` in a loop.
