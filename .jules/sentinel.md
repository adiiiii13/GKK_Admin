## 2024-05-31 - Hardcoded SMTP Credentials in Edge Functions and Node Server
**Vulnerability:** Hardcoded SMTP password (`tfkq jmwv dzoh rxrd`) found in `gkk_admin_app/supabase/functions/send-email/index.ts` and `gkk_admin_app/email-server.js`.
**Learning:** Secrets should never be committed to source code as it exposes sensitive credentials to anyone with access to the repository.
**Prevention:** Always use environment variables (e.g., `Deno.env.get()` in Supabase Edge Functions or `process.env` in Node) to load secrets dynamically at runtime.
