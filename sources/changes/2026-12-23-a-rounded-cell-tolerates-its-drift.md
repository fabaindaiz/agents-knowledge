Fixed
- A rounded *Today* cell of the frame is held to **a share of its own figure**, not only to half its last digit,
  so the check stops failing on the ordinary drift of a measurement it takes itself. An exact cell is still held
  to itself. Counted: these cells were the single largest cause of a failed check, and the same lines were every
  new privacy warning, because an exact figure both fingerprints and leaves no slack.
