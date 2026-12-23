Fixed

- **`bundle.py plan calibrate` found no tasks at all in a plan written with the template the same release
  shipped, and then read only its first tasks group.** It located the tasks table by the position of its `Est.`
  and `Actual` columns; the template puts a `Waits on` column before them, which moves both, so the command
  printed *0 tasks with an estimate* and exited 0 — the output a plan with no actuals produces. The columns are
  now found by name. A first answer then ended the reading at the first table, which cut a 27-row plan to 5,
  also in silence: the template heads a group `## Tasks: <group>` and several are normal. A tasks table is now
  each tasks section's first; a `Cost ledger`, and a second table inside a tasks section, are not. Checked by
  running the reader over every plan this repository holds against the reader before the change: all thirteen
  agree. Offered by a carrier and confirmed against the template; the first run of the repaired reader corrected
  a figure already written about this repository's own plan.
