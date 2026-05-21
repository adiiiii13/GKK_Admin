## 2024-05-21 - [Debouncing Search Inputs in Flutter List Views]
**Learning:** Adding a debounce timer to search fields filtering large lists significantly reduces unnecessary re-renders and list processing overhead on every keystroke, avoiding UI lag.
**Action:** When implementing filtering on large lists using `TextField`, always wrap the `setState` update in a cancellation/restart pattern using a `Timer` (e.g., 300ms) and ensure the timer is explicitly canceled in the widget's `dispose()` method to prevent memory leaks and exceptions.
