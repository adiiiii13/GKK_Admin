## 2026-06-02 - Adding Tooltips to IconButtons
**Learning:** Found an accessibility issue pattern across this app: many `IconButton` widgets used throughout the app for navigation, refresh actions, toggles, and logout are missing the `tooltip` property, which acts as the equivalent of `aria-label` for screen readers in Flutter.
**Action:** Always verify `IconButton` widgets include the `tooltip` property during UI component creation or edits to ensure semantic accessibility.
