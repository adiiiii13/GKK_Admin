## 2026-06-10 - Dynamic Tooltips for State-Toggling Buttons
**Learning:** State-toggling icon buttons (like password visibility) require dynamic tooltips to provide accurate context for screen readers based on their current state, rather than a static description.
**Action:** Always implement dynamic string evaluation for the `tooltip` property on state-toggling `IconButton` widgets.
