Added

- **`bundle.py now --park QUESTION --blocks TASK`**, and `--unpark TEXT` when it is answered. A run that goes on
  without an answer must record which task the answer unblocks, or nothing ever relaunches that task
  (`d-5ed7e8-c8b0f1`); parking appends rather than replacing, so one parked question never erases another, the same
  question is not parked twice, and an empty one is refused rather than stored as nothing. The questions stay in the
  live state, which a compaction cannot lose.
