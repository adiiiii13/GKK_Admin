## 2024-06-28 - Supabase IN queries in older SDK versions
**Learning:** The `gkk_admin_app` project uses `supabase_flutter: ^2.3.0`. In this specific SDK version, the `.in_()` method is not defined on `PostgrestFilterBuilder`.
**Action:** Always use the `.inFilter('column', list)` method to perform 'IN' database queries to resolve N+1 performance bottlenecks in this codebase.
