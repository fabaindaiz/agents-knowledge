Added
- **The guard can say something without stopping anything.** Until now it had two answers, refuse and ask,
  both of which cost a turn. A third is added for the case where the command is the one the agent meant and
  only its *reading* is at risk: the finding is handed to the host as context beside the command, which then
  runs. Nothing is approved and nothing is blocked. The two existing answers are unchanged, and a note never
  overrides them — a refusal or an ask still wins.
- **The first note: a check read through a filter.** `release.py check | tail`, `bundle.py privacy | head`,
  `python3 -m unittest … | grep` — a pipe hands the shell the filter's exit status and discards the check's,
  so a failure that printed its own verdict reads as a pass. The guard now names the check, names the filter,
  and says what to do: read the verdict rather than the status, or run it alone, redirect it, or add
  `set -o pipefail`. Counted in this bundle's home before it was built: three incidents in three sessions,
  twice with the rule already written down, which is why it is in the tool now and not in anyone's memory.
  `set -o pipefail` in the same command answers it; a redirection to a file was never the problem and is not
  flagged.

Fixed
- **Which copy of a hook answers is now a property, not a list of places.** Two copies of every hook are
  wired — the repository's own and the installed plugin's — and which one answers is decided in a third
  place that neither copy's author looks at. A test now walks the whole matrix: every hook the tool has, on
  every event it is wired to, with the plugin older than, level with and newer than the tree, asserting that
  **the copy that answers is the newest one available**; a companion test fails if a hook exists that no
  wiring names, so a hook added later cannot fall outside the enumeration. This is the remedy the note
  *two doors are not a guard* prescribes, applied to the defect that produced it.
