## 2024-06-03 - Authentication Bypass in Offline Login
**Vulnerability:** Hardcoded credentials ('9876543210' / 'admin123') in the offline login fallback allowed authentication bypass when the authentication service was unreachable.
**Learning:** Test credentials left in production code for offline testing act as a backdoor, completely compromising the application's security model during network failures.
**Prevention:** Never implement hardcoded test credentials or bypasses in authentication fallbacks. Ensure offline authentication mechanisms rely on securely cached credentials or are disabled entirely if not securely implementable.
