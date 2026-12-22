Added

- **A plan declares how its run continues and what it does with a question that arises mid-task.** The plan
  template gains three statements in *The owner's*: `Continue` — a report is not a stop while a plan with declared
  gates exists, so the run starts the next task on its own and hands back only at a gate, a parked question's
  blocker or the plan's end (`d-5ed7e8-b93111`); `Parking` — the policy is the plan's own field, asked when the
  plan is written, whose default parks a question and answers it where the answer is simple or reversible in ten
  minutes, as `unattended: <question> -> <default>`, and otherwise parks it with the task it blocks and advances
  through the tasks that do not depend on it (`d-5ed7e8-c8b0f1`); and the rule that on a blocker the run prepares
  options, never speculative work — the probable paths with their prices, only the work common to all of them, and
  the next plan drafted with its decision round ready (`d-5ed7e8-3f7ee9`), shown rather than described wherever it
  can be (`d-5ed7e8-ba462f`). Measured first: about a quarter of this machine's work units produce no tool call at
  all, while permissions and guards cause about one stop in twenty
  (`meta/reviews/2026-12-22-what-stops-a-session.md`).
