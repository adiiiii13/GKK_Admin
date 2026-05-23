## $(date +%Y-%m-%d) - Fetch Users DB side Filtering
**Learning:** In the flutter `gkk_admin_app`, fetching all users overriding roles to filter them locally on the client side has significant O(N) memory and network bottlenecks. However, modifying `fetchUsers` to actually use filters overrides the comment `IGNORING FILTERS FOR DEBUG` and risks breaking debug tools relying on it.
**Action:** Let's find another optimization.
## $(date +%Y-%m-%d) - Unnecessary Build Method Re-evaluations
**Learning:** The Flutter `gkk_admin_app` re-instantiates static lists (like `services` in `dashboard.dart`) on every `build` cycle, leading to unnecessary memory allocation and garbage collection.
**Action:** Move static definitions outside the `build` method to class properties to prevent re-creation on every UI render.
