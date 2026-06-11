import 'package:supabase/supabase.dart';

Future<void> main() async {
  final client = SupabaseClient('http://localhost', 'key');
  final result = await client.from('t').select('id').count(CountOption.exact);
  print(result.runtimeType);
  print(result.count);
}
