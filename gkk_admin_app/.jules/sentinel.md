## 2024-11-06 - Hardcoded Credentials in Offline Fallback
**Vulnerability:** A hardcoded admin credential ('admin123') was used as an offline login fallback, acting as a backdoor.
**Learning:** Hardcoded bypasses for network failures introduce severe authentication vulnerabilities that attackers can exploit simply by simulating network issues.
**Prevention:** Never use hardcoded credentials for "testing" or "offline modes". Always return secure failure messages on network/auth errors.
