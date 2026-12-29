Fixed
- **A plugin at the same version no longer takes a hook from the repository's own copy.** The project's copy
  yields to the installed core plugin so a hook runs once, and it yielded whenever the plugin was *at least* as
  new. But a working tree declares the version it was last released at and holds everything written since, so at
  the same number the plugin is the older of the two the moment the tree moves. Seen on 2026-12-29: the plugin
  was brought level with the tree, and every hook written that day went silent at once — the guard's own log
  among them, which is the instrument that would have shown it. Nothing reported the change; the hooks simply
  stopped being the ones in the tree. The tie now goes to the copy that may be newer.
