## 2024-05-20 - Hardcoded API Keys in Source Code
**Vulnerability:** Found hardcoded Supabase publishable keys and URLs throughout multiple files (`services.dart`, `agent_management_screen.dart`, `email_management_screen.dart`, `support_monitor_screen.dart`).
**Learning:** Hardcoding API keys allows anyone with access to the source code or decompiled binary to access backend resources, potentially leading to unauthorized data access and operations.
**Prevention:** Always load API keys and configuration using environment variables via a `.env` file and tools like `flutter_dotenv`. We must declare Supabase variables properly in widget states or service init methods.
