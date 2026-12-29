Removed
- **A version, a digest or a hash no longer raises anything** (the owner, 2026-12-29). The privacy check
  refused a pinned dependency version on the reasoning that a pin names somebody's infrastructure. In
  practice it fired on the repository's own release in generated plugin manifests, on a changelog line
  describing that release, on a release tag's own message, and on a host version quoted in a review — four
  false positives in one day and no true one in the record. The rule is gone, with the patterns and the
  exemptions that had accumulated around it: a list of named standards it had to allow, a list of words a
  release may be spoken of after, and a reading of the repository's own version added that same morning to
  stop it failing on `1.0.0`. An exemption list that long is a rule disagreeing with its own purpose.
- **A digest of digits only no longer needs backticks.** It was excused only when written as code; a run of
  seven or more digits with no thousands separator is not how a count of that size is written. A count with
  separators, and a shorter number, are still read as counts.
