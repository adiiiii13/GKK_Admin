## 2025-06-16 - Optmize N+1 and Array Counts
**Learning:** Downloading entire collections just to iterate locally for counts introduces O(N) memory/network overhead.
**Action:** Use parallel aggregate queries like `CountOption.exact` and `.inFilter()` to bypass O(N) constraints.
