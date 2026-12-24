Fixed
- **A splice leaves the carrier's installed skills current.** They are generated from the release's bases and the
  carrier's own `LOCAL.md`, and nothing regenerated them when the bases changed: thirteen of fourteen carriers
  failed `verify` straight after a carry, for this and nothing else, and the carry could not be committed until
  `install-skills` was run there by hand. A skill edited by hand under its banner is still refused rather than
  overwritten — the splice reports it and carries on.
