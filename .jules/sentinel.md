## 2024-06-08 - Hardcoded Firebase Credentials Vulnerability
**Vulnerability:** Found a hardcoded Firebase Service Account private key in `lib/credentials.dart`.
**Learning:** Hardcoding service account credentials in source files is a severe risk, even if the file is in `.gitignore`, as it can easily be accidentally committed or leaked. The app loads from `dotenv` elsewhere, but missed this file.
**Prevention:** Migrate all secrets to environment variables accessed via `flutter_dotenv` and ensure no private keys or secrets are kept in Dart source files.
