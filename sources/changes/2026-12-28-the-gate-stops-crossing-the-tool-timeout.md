Changed
- **The full commit gate runs its steps at once, and the suite as one process per test module**, at the
  home. Measured on the day: the gate had grown to about 260 s against a host tool timeout of 120 s, so
  it no longer crossed that limit when something was slow — it crossed it every time, and every
  integration point cost a second turn moving the command to the background. The suite was 231 s of the
  260, and two of its thirty-one modules were about seven tenths of that. One process per module, four
  at a time, brings the suite to about 110 s with nothing lost, and the gate's steps no longer wait for
  each other, so `check` costs nothing on the clock. **Splitting finer was measured and refused:** by
  test class, 215 processes gave 87–99 s and made each class slower under contention, because the
  interpreter's own start-up becomes the floor. The report keeps the gate's order rather than the order
  the processes finish, so a failure reads as it always did.
