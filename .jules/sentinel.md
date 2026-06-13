## 2026-06-13 - Replace Hardcoded Credentials with Environment Variables
**Vulnerability:** Found hardcoded Firebase Service Account JSON (`credentials.dart`) and SMTP credentials (`email-server.js`, `supabase/functions/send-email/index.ts`).
**Learning:** Hardcoding credentials exposes sensitive access (Firebase admin access, email sending) directly in source control, leading to potential abuse if the codebase is exposed.
**Prevention:** Always load sensitive configurations and secrets from environment variables (e.g. via `flutter_dotenv` in Dart, `process.env` in Node, or `Deno.env.get` in Deno).
