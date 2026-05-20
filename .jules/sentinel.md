## 2024-05-20 - Authentication Bypass in Offline Mode
**Vulnerability:** A hardcoded credentials bypass (`9876543210` / `admin123`) was present in the offline login fallback method `_offlineLogin` within `lib/services/supabase_auth_service.dart`, allowing unauthorized access if network requests fail.
**Learning:** Development fallbacks and debug credentials can act as backdoors in production if not properly stripped out.
**Prevention:** Never implement hardcoded credentials or bypasses in authentication fallbacks.
