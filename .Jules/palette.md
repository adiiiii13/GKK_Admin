## 2024-05-24 - Dynamic Tooltips for State-Toggling Buttons
**Learning:** Found a pattern across the app where state-toggling `IconButton` widgets (like password visibility) lack dynamic tooltips, which degrades the screen reader experience.
**Action:** Always provide a `tooltip` property to `IconButton` widgets, and ensure dynamic tooltips (e.g., 'Show password' / 'Hide password') are used for state-toggling buttons to provide accurate context for screen readers.
