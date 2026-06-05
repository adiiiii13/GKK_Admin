## 2024-06-05 - Missing Tooltips on State-Toggling Icons
**Learning:** IconButtons used for toggling state (like password visibility) often miss dynamic tooltips, reducing accessibility for screen reader users who need context on what the button currently does.
**Action:** Always add dynamic tooltips to state-toggling IconButtons (e.g., `tooltip: _obscurePassword ? 'Show password' : 'Hide password'`).
