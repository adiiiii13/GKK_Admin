## 2024-06-04 - Adding tooltips to icon-only buttons
**Learning:** In Flutter, the `tooltip` property on widgets like `IconButton` serves as the equivalent of `aria-label`s, automatically providing semantic text for screen readers. This is crucial for icon-only buttons that otherwise lack text context.
**Action:** Always ensure `IconButton` widgets have a `tooltip` property defined for accessibility.
