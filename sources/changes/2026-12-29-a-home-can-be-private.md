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
- **A private repository names the terms that are its own** (`own_terms`). The private-terms list is one flat
  file per machine, so "this name must not leave for the public home" and "this name may sit in mine" could
  not be told apart: a private home could hold nothing about itself. A repository that declares
  `visibility = "private"` may now list its own terms, which stop being a leak inside it and stay a leak
  everywhere else. The field is read nowhere else and `verify` refuses it, because the carrier file is
  committed and a public repository declaring them would publish the names it means to keep.
- **A proposal is still checked against every term**, own terms included. A proposal is what a repository
  offers upstream to another home, and that is the one direction these names may not take: what travels to a
  repository's own carriers may carry its own nouns, what travels out of its line may not.
