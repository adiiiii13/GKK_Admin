## 2024-05-29 - Disable hardcoded offline credentials

**Vulnerability:** The `_offlineLogin` method in `lib/services/supabase_auth_service.dart` contained hardcoded credentials (`9876543210` / `admin123`) that acted as a fallback when authentication failed or during network errors.
**Learning:** Hardcoded test credentials in production code, even as an offline fallback, create a critical authentication bypass vulnerability that can be exploited simply by simulating a network failure.
**Prevention:** Never implement hardcoded test credentials or bypasses in authentication fallbacks. All authentication must rely on secure, centrally managed credentials (e.g., Supabase Auth) without bypasses.
