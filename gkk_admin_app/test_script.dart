import 'package:supabase_flutter/supabase_flutter.dart';

void main() async {
  // Just testing if the code compiles
  final client = SupabaseClient('https://mock.supabase.co', 'mock-key');
  try {
    await client.from('support_agents').select('id, email, is_banned').inFilter('id', ['1', '2']);
    print('Success');
  } catch (e) {
    print('Error: $e');
  }
}
