### Fixed

- A test process no longer inherits the commit gate's `GIT_INDEX_FILE`. The gate names a scratch index so
  its own steps read the export it built, and that variable reached every test process and from there the
  temporary repositories the tests create, so a test's git state was set from outside. The gate's own steps
  still get it.
