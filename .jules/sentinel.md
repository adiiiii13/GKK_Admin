## 2024-05-23 - Hardcoded Supabase Credentials
**Vulnerability:** Found hardcoded Supabase URL and Anon Key in `MainDatabaseService.init()` method.
**Learning:** Hardcoding credentials in source code exposes sensitive backend infrastructure to anyone with access to the code or the decompiled application. Even if it's an anon key, it should be managed securely via environment variables to allow rotation and environment-specific configuration without code changes.
**Prevention:** Always use `flutter_dotenv` or similar environment configuration tools for sensitive credentials. Ensure strict code review processes catch hardcoded secrets before merging.
