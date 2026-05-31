## 2024-05-31 - Tooltips for IconButtons
**Learning:** IconButtons acting without explicit textual context need tooltips to be accessible. Many IconButtons missing tooltips across this Flutter app were found (like refresh, light/dark mode, logout). Tooltips are equivalent to aria-labels in Flutter.
**Action:** Adding tooltips to top-level app bar IconButtons is an easy accessibility and UX win.
