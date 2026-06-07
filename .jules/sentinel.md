## 2024-06-07 - Secure password storage migration
**Vulnerability:** Weak SHA-256 hashing without a salt used for passwords, and hardcoded credentials in offline fallback.
**Learning:** SHA-256 is fast and susceptible to brute-force or rainbow table attacks. Always use an intentionally slow hashing algorithm like bcrypt, and seamlessly migrate legacy hashes to avoid locking out existing users. Offline fallbacks must not bypass secure authentication using hardcoded credentials.
**Prevention:** Use standard, secure libraries like `bcrypt` instead of implementing simple cryptographical hashing (like `crypto`'s sha256) for storing passwords. Remove all hardcoded credentials.
