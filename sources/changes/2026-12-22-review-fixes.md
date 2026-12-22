Fixed

- **Five defects a fresh-context review found by running the new code, not by reading it** (2026-12-22).
  The once-a-session index notice was never cleared, so a compaction or a resume lost it for the rest of the
  session and, where the host exports no session id, it was announced once per clone forever; the session-start
  hook now forgets what was said, and marks left by sessions nobody will resume are swept. A decision page drew
  bars for any column whose cells merely started with a number, so `90%`, `2 h`, `3` came out on one scale with
  the longer duration drawn shorter than the shorter one; a column is now drawn only when every cell shares one
  unit, a date is not a quantity, `1,000` is a thousand rather than one, and a column of zeroes draws nothing.
  A parked question containing the field's separator was split in two on the next read, and unparking matched the
  `(blocks: ...)` suffix, so `unpark "task 1"` removed the questions blocking tasks 10 and 12; the separator is now
  refused inside a question and unparking reads the question alone. A *Waits on* cell can now name both the tasks
  and the parked question a task waits on, in either order, with the question running to the end of the cell. And
  the plan page no longer computes a tab name it never used.
