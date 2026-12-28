Changed
- **A close never cuts a release, and a carrier takes the release in its own session instead of being pushed
  one.** Cutting stops being a step of closing a session: it happens when the owner asks, or when a carrier needs
  something the release would carry. And a meta-session now ends at the tag — it writes no branch, no commit and
  no push in any carrier. A carrier takes the newest tagged release when its own session runs, which is when it
  can also merge it and run its gate; `bundle.py home` now names where the home is on this machine and what to
  run, or says the home is not here. Measured over the first twenty-nine releases: about a third were adopted by
  nobody, about a third of the adoption steps skipped at least one release, and carry branches hung unmerged in
  most carriers, the oldest nearly three months. **The size of a release does not predict its adoption** — the
  never-adopted ones span almost the same range of change counts as the adopted ones — so there is no threshold
  to cut above, only an occasion to cut for. A carrier whose session never runs never takes the bundle, which was
  already true and is now visible instead of hidden behind a branch nobody merged.
