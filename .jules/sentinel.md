
## 2024-06-04 - Fix hardcoded SMTP credentials
**Vulnerability:** Hardcoded SMTP credentials (`gharkakhanasupport@gmail.com` and a plaintext password) were found in both Node.js (`email-server.js`) and Deno (`supabase/functions/send-email/index.ts`) implementations of the email server.
**Learning:** These credentials were put directly into the source code for ease of development, which exposes them to any developer or system with access to the source code repository.
**Prevention:** Always use environment variables (`process.env` in Node.js, `Deno.env.get` in Deno) to store and load sensitive configuration such as API keys and passwords, ensuring they are not committed to source control.
