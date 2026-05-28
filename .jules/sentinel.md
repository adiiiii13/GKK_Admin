## 2024-05-18 - Insecure Password Hashing with SHA-256
**Vulnerability:** Passwords in the `admins` table were hashed using SHA-256 without a salt.
**Learning:** SHA-256 is a fast cryptographic hash function, making it vulnerable to brute-force and rainbow table attacks.
**Prevention:** Always use a secure, slow hashing algorithm like bcrypt, Argon2, or PBKDF2 for storing passwords.
