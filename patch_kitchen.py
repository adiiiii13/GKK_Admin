import re

with open('gkk_admin_app/lib/services/kitchen_applications_service.dart', 'r') as f:
    content = f.read()

old_code = """  Future<Map<String, int>> getStatusCounts() async {
    try {
      if (_supabase == null) return {'PENDING': 0, 'APPROVED': 0, 'REJECTED': 0};

      final data = await _supabase!
          .from('kitchen_applications')
          .select('status');

      final counts = <String, int>{'PENDING': 0, 'APPROVED': 0, 'REJECTED': 0};
      for (final row in data as List) {
        final status = row['status'] as String?;
        if (status != null && counts.containsKey(status)) {
          counts[status] = (counts[status] ?? 0) + 1;
        }
      }
      return counts;
    } catch (e) {
      debugPrint('❌ Get counts error: $e');
      return {'PENDING': 0, 'APPROVED': 0, 'REJECTED': 0};
    }
  }"""

new_code = """  Future<Map<String, int>> getStatusCounts() async {
    try {
      if (_supabase == null) return {'PENDING': 0, 'APPROVED': 0, 'REJECTED': 0};

      final countsList = await Future.wait([
        _supabase!.from('kitchen_applications').count(CountOption.exact).eq('status', 'PENDING'),
        _supabase!.from('kitchen_applications').count(CountOption.exact).eq('status', 'APPROVED'),
        _supabase!.from('kitchen_applications').count(CountOption.exact).eq('status', 'REJECTED'),
      ]);

      return {
        'PENDING': countsList[0],
        'APPROVED': countsList[1],
        'REJECTED': countsList[2],
      };
    } catch (e) {
      debugPrint('❌ Get counts error: $e');
      return {'PENDING': 0, 'APPROVED': 0, 'REJECTED': 0};
    }
  }"""

if old_code in content:
    with open('gkk_admin_app/lib/services/kitchen_applications_service.dart', 'w') as f:
        f.write(content.replace(old_code, new_code))
    print("Patched successfully")
else:
    print("Old code not found")
