## 2025-01-20 - Dynamic Tooltips for State-Toggling Icons
**Learning:** State-toggling buttons (like password visibility) without tooltips are completely opaque to screen readers, preventing users from knowing their current state or purpose.
**Action:** Always provide a dynamic `tooltip` property (e.g., `tooltip: isHidden ? 'Show' : 'Hide'`) for `IconButton` widgets that toggle state, ensuring accurate context is announced to assistive technologies.
