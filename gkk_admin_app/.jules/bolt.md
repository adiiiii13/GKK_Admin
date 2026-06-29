## 2024-05-28 - Supabase O(N) Network Count Bug
**Learning:** Found a major N+1 style network overhead when counting items in Supabase: `await supabase.from('table').select('status')` downloads ALL rows over the network just to count them. This causes huge memory and performance spikes as the dataset grows.
**Action:** Use `.count(CountOption.exact)` directly without a `.select()` clause, executing concurrent futures for related counts like: `Future.wait([ supabase.from('table').count(CountOption.exact).eq('status', 'pending') ])` to perform pure aggregate counts.
