## 2024-06-12 - Critical Vulnerability Discovered

**Vulnerability:** Hardcoded SMTP credentials and Firebase Service Account credentials were leaked in the source code (`email-server.js` and `lib/credentials.dart`).
**Learning:** Hardcoded credentials can easily be checked into version control, exposing sensitive keys to unauthorized individuals. It existed because developers sometimes find it faster to directly input secrets rather than correctly setting up `.env` files.
**Prevention:** Always load secrets dynamically via environment variables (e.g., `process.env.SMTP_PASSWORD` in Node.js and `dotenv.env['FIREBASE_PRIVATE_KEY']` via `flutter_dotenv` in Dart). Never commit `.env` or credential files to version control.
