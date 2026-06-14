import 'package:supabase_flutter/supabase_flutter.dart';

void main() async {
  final client = SupabaseClient('https://url', 'key');
  final int pendingCount = await client.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'pending');
  print(pendingCount);
}
