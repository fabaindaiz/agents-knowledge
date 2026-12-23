Fixed
- **A proposal's `digest` no longer trips the privacy check.** It is twelve hex of the release's checksums,
  written by the tool and the same for every proposal against that release — so when those twelve happen to be
  all digits, *every* proposal any carrier writes against that release was flagged and the home's intake held
  them all back, for a field no person wrote. Found with four proposals blocked at once; the count rule now
  skips a frontmatter field that holds a machine-written hash, and still reads a proposal's prose as prose.
