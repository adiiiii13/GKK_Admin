import 'package:supabase_flutter/supabase_flutter.dart';

Future<void> testQuery() async {
  final _supportClient = SupabaseClient('url', 'key');
  final ids = ['a', 'b', 'c'];
  // ignore: deprecated_member_use
  final result = await _supportClient.from('users').select('id').inFilter('id', ids);
  print(result);
}
