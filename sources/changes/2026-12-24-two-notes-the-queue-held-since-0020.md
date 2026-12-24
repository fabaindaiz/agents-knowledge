Added
- **Two notes admitted from the queue, waiting since the twentieth release.** *A batch read is unordered*: a
  batch interface answers a set of keys, so carry the key on every result and join by it — a missing key does not
  shift one pair but every pair after it, and nothing fails at the time. *Untracking a committed secret fixes
  nothing*: it stays in every commit that carried it, so rotate first, scan each commit about to be pushed rather
  than the working tree, and where you decide not to rewrite published history, write that decision down with
  the condition that reopens it.
