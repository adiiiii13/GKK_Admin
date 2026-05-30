## 2024-05-24 - Missing Tooltips on IconButtons
**Learning:** Many IconButtons across the app (in app bars, forms, and lists) were missing tooltip properties, creating an accessibility issue where screen readers only announce 'button' without semantic context.
**Action:** Always include a tooltip property when adding IconButtons to automatically provide semantic ARIA label equivalents in Flutter.
