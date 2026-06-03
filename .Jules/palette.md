## 2026-06-03 - Adding Tooltips to Icon-Only Buttons
**Learning:** Found multiple instances of icon-only `IconButton` widgets across the app (like refresh, theme toggles, logout, edit buttons) that lack `tooltip` properties, which is an accessibility issue. In Flutter, the `tooltip` property on `IconButton` acts as the equivalent of `aria-label` for screen readers and provides helpful context on hover/long-press.
**Action:** Always verify that `IconButton` and other icon-only interactive elements include a descriptive `tooltip` property.
