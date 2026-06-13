## 2024-06-13 - Dynamic Tooltips for State Toggles
**Learning:** State-toggling icon buttons (like password visibility) often lack dynamic tooltips, causing screen readers to miss state changes or current state context.
**Action:** Always implement dynamic `tooltip` properties (e.g., `'Show password'` vs `'Hide password'`) for state-toggling `IconButton` widgets to provide accurate accessibility context.
