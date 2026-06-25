import 'package:supabase_flutter/supabase_flutter.dart';
void main() {
  final client = SupabaseClient('https://a.com', 'b');
  client.from('support_agents').select('id').inFilter('id', ['a', 'b']);
}
