## 2024-06-05 - Hardcoded Supabase Credentials
**Vulnerability:** Several files contain hardcoded Supabase URLs and API keys (both anon keys and publishable keys). Specifically, `lib/screens/support_monitor_screen.dart`, `lib/screens/agent_management_screen.dart`, and `lib/services/services.dart` contain hardcoded credentials for initializing `SupabaseClient`.
**Learning:** Hardcoding credentials in source code is a critical security vulnerability as it exposes sensitive information that can be easily extracted from the compiled application or the source code repository.
**Prevention:** All credentials must be loaded via environment variables using a package like `flutter_dotenv` to prevent credential leakage.
