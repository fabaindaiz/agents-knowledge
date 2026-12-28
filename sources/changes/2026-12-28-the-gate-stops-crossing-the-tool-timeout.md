Changed
- **The full commit gate runs its steps at once, and the suite as one process per test module**, at the
  home. Measured on the day: the gate had grown to about 260 s against a host tool timeout of 120 s, so
  it no longer crossed that limit when something was slow — it crossed it every time, and every
  integration point cost a second turn moving the command to the background. The suite was about nine
  tenths of the gate, and two of its thirty-one modules about seven tenths of the suite. One process per
  module, four at a time, and the steps no longer waiting for each other: **the gate's own steps measure
  about 110 s together, and the gate end to end about 150 s — a cut of two fifths, and still over the
  timeout.** Where the remaining time goes is not yet known: a cold bytecode cache and the exported git
  index were each measured and ruled out, so every run now names its three slowest modules. **Splitting
  finer was measured and refused:** by test class, 215 processes gave 87-99 s and made each class slower
  under contention, because the interpreter's own start-up becomes the floor. The report keeps the gate's
  order rather than the order the processes finish, so a failure reads as it always did.
