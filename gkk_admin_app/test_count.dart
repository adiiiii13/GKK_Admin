import 'package:supabase_flutter/supabase_flutter.dart';

Future<void> main() async {
  final client = SupabaseClient('https://url.supabase.co', 'key');
  final pending = client.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'pending');
  final underReview = client.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'underReview');
  final results = await Future.wait([pending, underReview]);
  print(results);
}
