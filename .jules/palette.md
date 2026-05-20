## 2024-05-18 - Missing Tooltips on IconButtons
**Learning:** Many interactive icon-only buttons in the Flutter UI lack `tooltip` properties, which function similarly to `aria-label`s for screen readers. This makes navigation difficult for visually impaired users and lacks hover state guidance on desktop/web.
**Action:** Always verify that every `IconButton` widget includes a clear and descriptive `tooltip` parameter as a standard practice for accessibility.
