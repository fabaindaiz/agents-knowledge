Fixed

- **`bundle.py plan calibrate` found no tasks at all in a plan written with the template the same release
  shipped.** It located the tasks table by the position of its `Est.` and `Actual` columns; the template puts a
  `Waits on` column before them, which moves both. The command then printed *0 tasks with an estimate* and exited
  0 — the output a plan with no actuals produces, so nothing said the reader had failed. The columns are now found
  by name, and a plan written with the current template measures. Offered by a carrier and confirmed against the
  template; the first run of the repaired reader corrected a figure already written about this repository's own
  plan.
