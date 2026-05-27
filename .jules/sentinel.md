## 2024-05-27 - Offline Auth Bypass
**Vulnerability:** Hardcoded "9876543210/admin123" offline login backdoor.
**Learning:** Fallback mechanisms implemented for offline testing often introduce critical authentication bypass vulnerabilities when inadvertently left in production.
**Prevention:** Never implement hardcoded test credentials or bypasses in authentication fallbacks. Implement secure offline caching of authenticated sessions instead.
