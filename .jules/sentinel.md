## 2024-06-10 - Hardcoded Supabase Credentials
**Vulnerability:** Hardcoded Supabase URL and Anon Key (JWT Bearer Token) were found in Edge Function HTTP calls in `kitchen_applications_service.dart` and `delivery_applications_service.dart`.
**Learning:** Hardcoding credentials in API calls bypasses the `flutter_dotenv` environment configuration and leaks secrets into source control and client builds.
**Prevention:** Always use environment variables via `dotenv.env` when making API requests that require sensitive credentials or endpoints, even for simple HTTP requests outside of the SDK.
