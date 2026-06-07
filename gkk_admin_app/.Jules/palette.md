## 2024-06-07 - Dynamic tooltips for stateful icon buttons
**Learning:** In Flutter, icon-only buttons require the `tooltip` property for screen readers. Stateful buttons (like password visibility or theme toggles) need dynamic tooltips that accurately reflect the current state (e.g., 'Show password' vs 'Hide password') to prevent confusing screen reader announcements.
**Action:** Always provide the `tooltip` property for `IconButton` widgets, using ternary operators to update the tooltip text dynamically when the button toggles state.
