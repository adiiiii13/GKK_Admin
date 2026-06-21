## 2024-06-21 - Hardcoded Firebase Credentials in Dart Source
**Vulnerability:** Firebase Service Account credentials for FCM were hardcoded in `lib/credentials.dart`.
**Learning:** Hardcoded credentials in source files expose sensitive service accounts, enabling unauthorized use. In Dart, compiling the application does not prevent key extraction.
**Prevention:** Use `.env` files and `flutter_dotenv` to securely load sensitive configuration such as JSON service account credentials.
