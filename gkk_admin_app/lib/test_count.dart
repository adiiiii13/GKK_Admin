import 'package:supabase_flutter/supabase_flutter.dart';

Future<void> testCount(SupabaseClient client) async {
  final counts = await Future.wait([
    client.from('table').count(CountOption.exact).eq('status', 'PENDING'),
    client.from('table').count(CountOption.exact).eq('status', 'APPROVED'),
  ]);
  print(counts[0]);
}
