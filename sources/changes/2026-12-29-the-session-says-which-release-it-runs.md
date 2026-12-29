Added
- **The session start says which release the installed plugin runs**, and whether a change made here has not
  reached it. A hook a repository edits is not the hook it runs: the plugin wires the same events to the
  bundle inside its own release, both copies fire, and the stricter answer wins — so a change to a hook, a
  skill or an agent is inert until a release is cut and the plugin updated, however green the tests are. The
  gap was invisible: nothing reported it, and a session read its own source and believed it. Measured once at
  three releases behind.
- The same line answers which **skill** a prefixed name reaches. Both copies load and neither shadows the
  other, so the bare name is the repository's own and `plugin:<name>` is the release's; what the plugin runs
  is what that name reads.
- It **reports and never fails**: between a change and a cut, behind is the normal state, as it is for any
  carrier behind the newest tag. It is said in a home too, which is where it bites hardest, since a home is
  where hooks are edited.
