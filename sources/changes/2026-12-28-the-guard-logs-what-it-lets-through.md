Added
- **The guard writes one local line for each Bash call it decides, so an escape can be read instead of guessed.**
  Twice in one session a command the guard refuses on replay ran unrefused, and nothing recorded what it had
  decided then. `shell-check --hook` and `hook guard` now append to `guard-log.jsonl` in this machine's
  agent-guides configuration folder, outside every repository: the time, the guard, the session, the decision
  (`pass`, `refuse`, `ask`, `deny`), the rule that matched or `none`, and the command with credential shapes
  removed and cut to 400 characters. A pass says why when it was a skip, for example that the shell was not zsh.
  The file moves to `.1` past 256 KiB, so two files at most, and a failure to write it never changes a verdict or
  delays the call.
