## 2024-05-23 - Hardcoded Credentials in Database Service
**Vulnerability:** Hardcoded Supabase URL and anon key found in `MainDatabaseService` initialization.
**Learning:** Developers temporarily hardcoded credentials for debugging purposes and forgot to revert them, creating a risk where multiple service instances in the same app do not enforce a unified `.env` configuration source.
**Prevention:** Centralize configuration management so all database services inherit credentials from a validated `.env` source, and avoid manual overrides in individual service initializers.
