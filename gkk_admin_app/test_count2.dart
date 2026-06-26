import 'package:supabase_flutter/supabase_flutter.dart';

Future<void> main() async {
  final _supabase = SupabaseClient('https://url.supabase.co', 'key');

      final pendingFuture = _supabase.from('kitchen_applications').count(CountOption.exact).eq('status', 'PENDING');
      final approvedFuture = _supabase.from('kitchen_applications').count(CountOption.exact).eq('status', 'APPROVED');
      final rejectedFuture = _supabase.from('kitchen_applications').count(CountOption.exact).eq('status', 'REJECTED');

      final results = await Future.wait([pendingFuture, approvedFuture, rejectedFuture]);

      print({
        'PENDING': results[0],
        'APPROVED': results[1],
        'REJECTED': results[2],
      });
}
