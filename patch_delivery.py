import re

with open('gkk_admin_app/lib/services/delivery_applications_service.dart', 'r') as f:
    content = f.read()

old_code = """  Future<Map<String, int>> getStatusCounts() async {
    try {
      if (_supabase == null) return {'pending': 0, 'underReview': 0, 'verified': 0, 'rejected': 0};

      final data = await _supabase!
          .from('delivery_profiles')
          .select('verification_status');

      final counts = <String, int>{'pending': 0, 'underReview': 0, 'verified': 0, 'rejected': 0};
      for (final row in data as List) {
        final status = row['verification_status'] as String?;
        if (status != null && counts.containsKey(status)) {
          counts[status] = (counts[status] ?? 0) + 1;
        }
      }
      return counts;
    } catch (e) {
      debugPrint('❌ Get counts error: $e');
      return {'pending': 0, 'underReview': 0, 'verified': 0, 'rejected': 0};
    }
  }"""

new_code = """  Future<Map<String, int>> getStatusCounts() async {
    try {
      if (_supabase == null) return {'pending': 0, 'underReview': 0, 'verified': 0, 'rejected': 0};

      final countsList = await Future.wait([
        _supabase!.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'pending'),
        _supabase!.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'underReview'),
        _supabase!.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'verified'),
        _supabase!.from('delivery_profiles').count(CountOption.exact).eq('verification_status', 'rejected'),
      ]);

      return {
        'pending': countsList[0],
        'underReview': countsList[1],
        'verified': countsList[2],
        'rejected': countsList[3],
      };
    } catch (e) {
      debugPrint('❌ Get counts error: $e');
      return {'pending': 0, 'underReview': 0, 'verified': 0, 'rejected': 0};
    }
  }"""

if old_code in content:
    with open('gkk_admin_app/lib/services/delivery_applications_service.dart', 'w') as f:
        f.write(content.replace(old_code, new_code))
    print("Patched successfully")
else:
    print("Old code not found")
