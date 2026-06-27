## 2024-06-27 - Implement bcrypt for password hashing
**Vulnerability:** Passwords were saved and verified using plain SHA-256 which is fast and susceptible to brute-force and dictionary attacks.
**Learning:** Found legacy custom authentication that used simple sha256.convert() for hashing passwords. Must remember to always use adaptive hashing algorithms like bcrypt for passwords.
**Prevention:** Use a standard library like `bcrypt` and ensure backward compatibility when migrating existing users.
