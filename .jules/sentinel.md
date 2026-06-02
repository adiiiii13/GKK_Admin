## 2024-06-02 - Authentication Bypass via Offline Fallbacks
**Vulnerability:** The application contained an authentication backdoor where hardcoded test credentials ('9876543210' / 'admin123') were used as a fallback during network failures in `_offlineLogin`.
**Learning:** Implementing hardcoded test credentials in offline modes or error fallbacks creates a critical backdoor that can be exploited by intentionally disrupting network connectivity.
**Prevention:** Never implement hardcoded bypasses for authentication fallbacks. Ensure offline modes rely on secure cached tokens or unconditionally deny access if true verification cannot be performed.
