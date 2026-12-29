Changed
- **The question hook repairs a decision question instead of refusing it.** A decision question that lacked only
  the *review more* answer cost a turn each time it was refused (about one question in ten, counted). The
  host lets a PreToolUse hook return a rewritten tool input, so `bundle.py hook question` now appends the answer
  when the question holds fewer than four options and lets the call go on to the owner's dialog; the rule holds
  at composition. A question already at the host's cap of four options, or a batch of more than four questions,
  is still refused, now with the exact option to paste in place of the least decisive one.
  The answer it appends is written in the owner's questions language (`bundle.py prefs`), as every guard message
  already was; the language is read in one place now, for both.
  Measured 2026-12-29, against the host rather than argued: a hook returning `updatedInput` had its rewritten
  input run, so the repair reaches the dialog. The check also found that the question hook a session actually
  runs is the one the installed plugin ships, not the working tree's: until a release is cut and the plugin
  updated, a change here is unreachable, whatever the tree holds.
