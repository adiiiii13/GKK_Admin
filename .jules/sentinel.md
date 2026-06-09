## 2024-06-09 - Hardcoded SMTP Credentials in Source
**Vulnerability:** SMTP username and app password were hardcoded in plain text in both a Node.js Express server (`email-server.js`) and a Supabase Edge Function (`send-email`).
**Learning:** Hardcoded secrets lead to credential leakage, especially across different environments/languages (Node and Deno) handling the same domain logic.
**Prevention:** Always load sensitive credentials using environment variables (`process.env` in Node, `Deno.env.get` in Deno) and throw explicit errors if credentials are not configured.
