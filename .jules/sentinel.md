## 2024-06-28 - Authentication Bypass via Leftover Dev Code
**Vulnerability:** A "Dev Login (Skip Auth)" button was left in the production login screen (`lib/screens/login.dart`) that allowed any user to bypass authentication and directly access the `/dashboard` route.
**Learning:** Development backdoors and debug tools must be strictly gated (e.g., using `kDebugMode` or environment variables) or completely removed before code is merged to main branches, as they provide trivial authentication bypass.
**Prevention:** Avoid committing test buttons that bypass core security mechanisms. If needed for local dev, wrap them in `if (kDebugMode)` checks and ensure CI/CD processes test the release build.
