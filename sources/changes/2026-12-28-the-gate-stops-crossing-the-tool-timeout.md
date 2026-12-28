Changed
- **The full commit gate runs its steps at once, and the suite as many processes**, at the home.
  Measured on the day: the gate had grown to about 260 s against a host tool timeout of 120 s, so it no
  longer crossed that limit when something was slow — it crossed it every time, and every integration
  point cost a second turn moving the command to the background. The suite was about nine tenths of the
  gate. One process per test module brought it to about 110 s and the gate to about 147 s, and the
  gate's own report then named the reason: **a single module was 114 s of those 147**. A module with
  more classes than a stated threshold now runs one process per class, and the rest run whole, which
  puts the suite at about **87 s** and the gate between about 115 s and
  about 140 s over the runs measured — **no longer always over the timeout, and not yet reliably under
  it**, because a step is slower while the other runs beside it. More processes were measured and do
  not help: six and eight each gave about 81 s against four at 87 s, so the floor is the slowest shard,
  not the number of processes. The steps no longer wait for each
  other either, so the other step costs nothing on the clock. **Splitting every module this way was
  measured and refused:** 215 processes gave 87-99 s and made each class slower under contention,
  because the interpreter's own start-up becomes the floor. A passing step now prints its last line, so
  the measurement the suite takes reaches the reader instead of being captured and dropped; the report
  keeps the gate's order rather than the order the processes finish; and the shards were checked to run
  exactly the same tests as the modules, id for id.
