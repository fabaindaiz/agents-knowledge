Changed
- **An edit of a guard is judged by its direction, not refused by its path.** The rule stands so an agent cannot
  loosen its own net, and most edits to a git hook do the opposite: they add a check. A change that only **adds**
  to `.githooks/` now passes without asking; a line removed or rewritten, an added line that turns the net off
  (`--no-verify`, `exit 0`, `set +e`, a `hooksPath`), a whole-file write, and anything the check cannot read as a
  diff all still ask. The permission files keep their unconditional rule, because a permission list loosens by
  *growing*, and a Bash write to any guard still asks, because a command is not a diff. Where a path is judged it
  carries no blanket rule — the host evaluates its own rules whatever a hook returns — so the check answers `ask`
  from the shell when the tool cannot start, and on any error.
