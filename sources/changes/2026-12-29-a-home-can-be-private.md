Changed
- **A home can be private** (the owner, 2026-12-29). The publishing stance was read off the file layout: a
  repository holding the release tools was taken to publish what it holds, so every private term in it was a
  leak *whatever it named*. That left a home unable to hold anything of its own — not even in records that
  never travel — because the private folder and the private stance had been built for carriers only. The
  stance now comes from `visibility`, and the layout says only which role the repository plays. A home that
  declares `visibility = "private"` keeps its own terms, and what it ships is checked exactly as before, since
  `.agents/` and its proposals are what travel.
- Unset still reads as today: a home publishes, a carrier keeps its own name private. Nothing changes for a
  repository that does not declare the field.
- **A private folder is never read, wherever the check is pointed.** The commit check already skipped it, so
  what a push sends was never judged on it; a check named over the file itself failed on it, which made the
  folder useless for the one thing it exists for — holding what must not travel. The two agree now, and the
  run says how many files it skipped and why. Shown end to end on a repository built for the purpose: the
  same sentence passes inside the private folder and fails in a file that ships.
