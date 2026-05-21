## 2026-05-21 - Technical Debt: Hardcoded Secrets
**Vulnerability:** Several files in gkk_admin_app (services.dart, email_management_screen.dart, delivery_applications_service.dart, kitchen_applications_service.dart, support_monitor_screen.dart, agent_management_screen.dart) contain hardcoded Supabase URLs and Anon Keys / Bearer tokens for Edge Functions.
**Learning:** Hardcoding secrets is a critical security vulnerability, as it exposes the keys in source code which could be committed or decompiled. They are being used as fallbacks or for specific features across the app.
**Prevention:** Always use environment variables (e.g. `dotenv.env['VAR_NAME']`) for sensitive credentials such as API keys and URLs.
