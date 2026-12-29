Fixed
- **Four tests passed only because of the author's own git configuration.** Two test classes built their
  repository with a bare `git init` instead of the helper that gives it an identity, so every commit they
  made relied on a global `user.email` being set somewhere on the machine. There is one on a development
  machine and none on a CI runner, where `git commit` then exits 128 — and the whole suite with it. They
  now use the helper, like every other test.
- The condition is reproducible without a runner: run the suite with `HOME` pointed at an empty directory
  and `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` set to `/dev/null`. Under that, the four were seen to
  fail and then to pass, and the whole suite was run again to find any other test resting on the same
  thing. There were none.
- **The runner is given a git identity**, which it does not have by default. The tests no longer need one,
  but `red-check` replays each fix's tests on the commit before it and on the commit itself, so it runs code
  as it stood then — including commits written before the fix above. History is not rewritten to suit the
  runner; the runner is given what every development machine already has.
