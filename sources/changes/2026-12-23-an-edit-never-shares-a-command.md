Added

- **The guard asks before an edit is lost to a refusal.** A host answers a shell call whole, so an edit chained to
  anything a permission rule may refuse never lands when the answer is no — the rule was written in two instruction
  files and broken twice anyway, which is the shape of a rule that belongs in a check (`i-88fb1d-d208c7`). `bundle.py
  hook guard` now reads the stages of a command: where one redirects into a file and another matches a rule the
  host's own `permissions.ask` or `permissions.deny` declares, it answers `ask`, and its reason names the file, the
  rule and the split to send instead. It never denies, it leaves the fast gate chained to a commit alone, and where
  another rule denies it says the split beside that denial rather than losing it there.
- **It is deliberately narrow** (`d-5ed7e8-00d857`). A write is a redirection, which the shell marks; a refusable
  stage is one the host declares. Nothing is inferred from shell syntax, so an in-place editor — `sed -i`, `cp`,
  `touch` — is missed on purpose. A wider first version drew twenty-three findings over three review rounds in fresh
  contexts, two of them false positives introduced while fixing the round before, and every one of them lived in a
  guess about which programs write a file or which flags mean a dry run. A check that asks about ordinary work costs
  more than the silence it replaced; what this one misses is as silent as it was before it existed.
