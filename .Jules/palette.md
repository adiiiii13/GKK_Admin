## 2024-06-01 - Icon Accessibility in Flutter
**Learning:** Found that several `IconButton` widgets were missing `tooltip` attributes, which serve as `aria-label` equivalents for screen readers in Flutter.
**Action:** Always verify that every `IconButton` or icon-only interactive widget includes a descriptive `tooltip` attribute.
