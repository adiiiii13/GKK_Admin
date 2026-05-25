## 2026-05-25 - Adding Tooltips to Flutter IconButtons
**Learning:** In Flutter, the `tooltip` property on widgets like `IconButton` is functionally equivalent to `aria-label` in web development, directly driving the semantic announcements for screen readers. Dynamic tooltips are necessary for stateful actions (e.g. password visibility toggles, theme switchers).
**Action:** When auditing Flutter accessibility, specifically grep for `IconButton` usages lacking the `tooltip` parameter and implement them, ensuring stateful buttons use dynamic strings.
