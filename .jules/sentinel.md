## 2025-05-30 - Remove hardcoded offline auth bypass
**Vulnerability:** A hardcoded credentials fallback in the `_offlineLogin` method allowed for an authentication bypass during offline mode or network errors.
**Learning:** Hardcoded test credentials or offline bypasses act as dangerous vulnerabilities if network errors can be simulated.
**Prevention:** Never implement hardcoded fallback credentials in production; offline authentication should fail securely or rely on properly stored cryptographic tokens.