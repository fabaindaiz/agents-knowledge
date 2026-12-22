Added

- **A plan's task may wait on a parked question**, written in its *Waits on* cell as `question: ...`
  (`d-5ed7e8-c8b0f1`). The page lists those tasks apart from the ones waiting on other tasks, because the second
  kind lands on its own and the first does not: a run that parked a question and went on can say from the plan
  alone which task the answer unblocks. A question holding a comma is read as one token, not as a second task
  reference.
