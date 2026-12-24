Added
- **`bundle.py close` opens and ends in a verdict**: closed, or what stops it — a failed check, an uncommitted
  file, a commit not pushed. It used to end in `every check passed`, which answers a different question: a reader
  could not tell a close that found nothing from a close that was not run, and the two statements can disagree in
  the same run. Counted at three closes asked for in one session, the last of which had nothing to do.
