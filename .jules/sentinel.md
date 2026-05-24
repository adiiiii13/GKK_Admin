## 2024-05-24 - Offline Login Backdoor
**Vulnerability:** A hardcoded offline login fallback (`phone == '9876543210' && password == 'admin123'`) was allowing authentication bypass during network failures.
**Learning:** Hardcoded credentials in fallback logic create severe backdoors, especially if network requests fail or Supabase is uninitialized.
**Prevention:** Never implement hardcoded test credentials or bypasses in authentication fallbacks. Ensure offline/fallback modes fail securely.
