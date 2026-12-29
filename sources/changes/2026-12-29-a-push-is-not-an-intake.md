Fixed
- **A push is not an intake.** A warning inside a proposal is escalated to a failure, because the home's
  intake holds such a proposal back and a carrier should learn that before it commits. Over a *range of
  commits* that escalation fired on every version of every proposal the range touched — files written,
  received and removed long before, none of them on offer, and none answerable, since a line in a commit
  already made cannot be edited. It now applies where the question is actually asked: the working tree, read
  by `verify` and by the home's intake. The warnings are still listed over a range; they simply no longer
  refuse the push.
- Found by the first push of a forked history, where the range is every commit the repository has. An
  incremental push never reached far enough back to show it.
