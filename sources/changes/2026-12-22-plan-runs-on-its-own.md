Changed

- **A plan runs on its own, and §5 of the `plan` skill is no longer only about an unattended run.** A report is not
  a stop while a plan exists with its gates declared (`d-5ed7e8-b93111`): the run starts the next ready task itself
  and hands back only at a gate, at a parked question's blocker, or at the plan's end, whether or not anyone asked
  for an unattended run. The parking policy is read from the plan's own `Parking` line rather than assumed
  (`d-5ed7e8-c8b0f1`), a parked question is written where a compaction cannot lose it, and on a blocker the run
  prepares options rather than speculative work (`d-5ed7e8-3f7ee9`): the probable paths with their prices in a
  decision document, only the work common to all of them executed, and the next plan drafted with its decision round
  ready. With no plan written, a session behaves as it always did.
