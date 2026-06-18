## 2024-06-18 - Optimize N+1 database inefficiency using batch queries
**Learning:** Avoid executing N+1 database queries when looping through relational data records in the Dart/Supabase environment.
**Action:** Extract all required lookup IDs from a dataset loop, then make a single batch request to Supabase using `.inFilter('id', ids)`. Always suppress deprecation warnings with `// ignore: deprecated_member_use` when invoking `.inFilter`.
