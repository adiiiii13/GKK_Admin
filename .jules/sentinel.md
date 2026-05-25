## 2024-05-18 - Authentication Bypass in Offline Mode
**Vulnerability:** The offline login fallback mechanism accepted a hardcoded password ('admin123') to grant access when the network failed.
**Learning:** Hardcoded credentials acting as fallbacks create backdoors that bypass the main authentication flow during network interruptions.
**Prevention:** Never implement hardcoded fallback credentials. Always fail securely during network outages or rely on secure, cached session tokens instead of static passwords.