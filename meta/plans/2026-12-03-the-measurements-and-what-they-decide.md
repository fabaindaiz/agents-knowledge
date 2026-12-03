# Plan: the measurements, and what each one is allowed to decide

**Measured against this repository's own record.** `bundle.py plan calibrate` over the plan of 2026-12-02:
**actual is 0.76 of estimate over 7 finished tasks** (the plan before it measured 0.49, over a different
seven). Every estimate below is written as it was made and is never rewritten.

## The question now

Three asked together on 2026-12-03: **do the measurements, close the p-value by saying what the hypotheses
are, and check whether the tool works.** They are three different things and this plan keeps them apart.

- **The trigger line has a result and no registration.** A candidate description measured 0.375 against
  0.021 yesterday, paired, exact sign-flip **p = 0.031** — and that figure is **post hoc**, because
  `evals/skills/` holds a harness and no protocol. Study 1, Study 2 and the usage ablation each register
  their hypotheses, their α and their verdict rule before any trial; the trigger eval never did.
- **The efficacy question has a registration and no data.** `evals/PROTOCOL.md` fixes H1 to H9, the primary
  test, α, the equivalence margin and the sample size. Its confirmatory run has not started.
- **A miniature run is cheaper than a wasted one.** The record says so: pilots 1 and 2, **168 trials**, were
  spent on an instrument with a permission defect (`REPORT.md` §4.2). Four trials would have found it.

## Where we are

`harness.py check` passes: over 29 tasks the hidden tests fail on the starting state, fail on the naive
overlay and pass on the reference overlay, so the graders discriminate. 24 of those are judgment tasks,
against the 30 the protocol sized for. The clean configuration directory the harness requires does not
exist on this machine.

## Device runs

None. Every trial is a headless session on this machine; no real device and no production system.

## Milestones

- **M1 · The trigger eval registered**, so its next run is confirmatory and its p-value means what it says.
- **M2 · The instrument trusted in miniature**, each small validation run before anything is sized.
- **M3 · The efficacy run sized and run**, with every deviation from the protocol written before it starts.
- **M4 · The verdict acted on**: what enters the bundle, and what does not.

## Running now

| What | Since | Expected | What waits on it |
|---|---|---|---|
| Nothing | | | |

## The owner's

Gates the run may not pass on its own.

- **The credentials for the clean configuration directory.** The harness runs every trial under a
  configuration directory that holds credentials and nothing else, never the owner's own. It does not exist
  here, and only he can log in to it. **Every task of M2 and M3 waits on this.**
- **Answered 2026-12-03, and it was the wrong question.** Asked whether to run at 24 judgment tasks or build
  six more, the owner chose to build — and the build does not fix what is wrong. **The 24 tasks are the
  pilot's**, written by an assistant session that had read the notes, and they cover **eight** of 53 active
  notes through L1 and L2 variants; the protocol's own authorship rule asks for an author that never opens
  the note's body and a fairness reviewer that never sees the bundle. No number of added tasks makes that
  set confirmatory. The owner then chose the hybrid (`d-5ed7e8-a00969`, `d-5ed7e8-ec7ffc`): **ten notes built
  clean now**, the rest later, and the run over the pilot's tasks reported as **exploratory**, labelled so.
- **Whether a description rewrite enters the bundle** if the confirmatory arm holds. That is a change to
  what every carrier loads every turn, so it is a release decision, not a measurement's. Task 5 waits on it.
- **What the trigger protocol's verdict rule says**, since it decides a rewrite in advance. Task 1 drafts it
  and stops.

## Needs, risks and the fresh read

- **The 5-hour limit is the binding constraint, not tokens.** It killed three verdicts on 2026-12-02. Study
  1's harness appends to `results.jsonl` and is resumable, so a limit hit costs time and not the run; the
  trigger harness is not, and loses the whole verdict. **That asymmetry decides the order**: the trigger arm
  runs in one window or not at all, the efficacy run can be interrupted.
- **A registration written after seeing the data is not a registration.** Today's 0.375 becomes the pilot
  that sized the confirmatory arm, and says so; the confirmatory arm is fresh sessions, never these.
- **The p-value has a floor this data cannot pass.** Six of sixteen cases changed state, all one way, so the
  smallest two-sided p an exact test can return is 2/2^6 = 0.031. More runs lower it; no analysis will.
- **Every trigger figure measures the home's full description, not the short one a carrier loads**
  (`i-5ed7e8-db345a`). Until that is fixed, the efficacy of a *shipped* description is unmeasured.
- **A miniature that passes does not mean the big run passes.** It means the instrument ran; the pilots'
  defect was found by reading transcripts, not by a green exit.

## Tasks: the registration

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | `evals/skills/PROTOCOL-trigger.md`: the hypotheses, the unit, the test, α, the equivalence margin, the validity rule and the verdict rule | not started | M1 | 60 | | 120 | | Written from what the harness already does, so it registers the instrument rather than inventing one. **The unit is the case**, repetitions averaged per case, the contrast the mean paired difference; the test the exact sign-flip the home's other protocol uses, so the two are read the same way. Names today's run as the pilot it is |
| 2 | The confirmatory arm of the candidate description, three runs, all cases | not started | M1 | 30 | | 20 | | 75 sessions, about 8 Mtok and 20 minutes, in one window because the harness cannot resume. Runs **after** task 1 is written and not before |

## Tasks: the miniature validations

Each one is the cheapest run that can fail, ordered by what it would cost to find later.

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 3 | A toy plan frozen and dry-run: two tasks, two arms, one repetition | not started | M2 | 20 | | 30 | | **No sessions.** Catches a schedule that does not interleave, an arm that is not built, a task id that does not exist |
| 4 | The manipulation probe, one tool-less session per condition | not started | M2 | 20 | | 25 | | **Two sessions.** The check that matters most: it reports which instructions each arm actually loaded. An `ablated` arm that still carries the note makes every later figure meaningless, and nothing else catches it |
| 5 | Four real trials, read as transcripts and not only as exit codes | not started | M2 | 45 | | 60 | | **Four sessions.** Workspace isolation, the sandbox, the grader, `results.jsonl`, the recorded cost. Read by hand, because the pilots' defect passed every exit code |
| 6 | `analyze.py` over those four, and the resume path | not started | M2 | 30 | | 40 | | **No new sessions beyond a killed and restarted pair.** The analysis must refuse to test fewer than eight tasks, as the protocol says, rather than print a number |

## Tasks: the clean set

Added 2026-12-03 after the authorship rule was read. **This repository may not write these tasks from this
session:** it holds the notes, and the rule asks for an author that does not open them.

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 10 | The eligibility rule, and the notes it selects, published before any task is written | **done, and corrected the same day** | M3 | 45 | 60 | 60 | 90 | The protocol asks that which notes get tasks be decided by a rule and not by preference, listed with the notes left out and why. Applied mechanically over the 53 active notes; taken in order, so the choice is reproducible rather than chosen. **The first version of the rule was wrong and gave eight eligible notes.** It asked for a `boundary:` field in the frontmatter, and that field is the fallback, not the source: `release.py build` derives a note's boundary from the bold lead-ins of its *When it does NOT apply* section, and refuses a note that carries both. Over the 53 active notes, fifteen hold the field and **thirty-eight derive it; none lacks a boundary at all**. Corrected, the rule gives **eighteen** eligible notes beside the eight already built. The error was found by writing twelve boundaries that were not needed and having the build refuse them; they were reverted unused |
| 11 | Ten tasks, each written by a delegate from its note's `claim` and boundary alone | not started | M3 | 480 | | 2000 | | Two delegates at a time, each in a scratch directory outside this repository, briefed with the claim and the boundary and **never the note's body**. About 45 to 90 minutes and 200 ktok a task by the shape of the ones that exist: 13 files, a small repository, a visible suite, a hidden suite, a naive overlay and a reference overlay. `harness.py check` is the acceptance test: the hidden suite must fail on the start, fail on naive and pass on reference |
| 12 | The fairness review of each task, by a reviewer that never sees the bundle | not started | M3 | 120 | | 400 | | A separate delegate, given the task and the note's claim only. Rule 1 of the protocol. A task it rejects is rewritten or dropped, and the drop is listed |

## Tasks: the efficacy run

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 7 | The deviations written into `PROTOCOL.md` before any confirmatory trial | not started | M3 | 30 | | 50 | | 24 judgment tasks against 30, the power that follows, and which contrasts are run. A deviation written after the data is not a deviation, it is an explanation |
| 8 | H1, `bundle` − `ablated`, over the pilot's 24 tasks, three repetitions, **reported as exploratory** | not started | M3 | 150 | | 80 | | 144 trials, resumable, about an hour and a half to two and a half of wall clock with four in parallel. Power about 0.70 at 20 pp. `d-5ed7e8-ec7ffc`: it may refute the claim or price it and may not confirm it, and every figure of it carries that label |
| 8b | H1 again over the ten clean tasks, three repetitions | not started | M3 | 90 | | 50 | | 60 trials. Low power on its own — eight to ten tasks is near the protocol's minimum of eight — and the only figure that may support the claim. Waits on tasks 10 to 12 |
| 9 | The report: each contrast with its interval, its p-value and its equivalence statement | not started | M4 | 60 | | 120 | | The protocol's own reporting section, including the trials that errored and the cost ratio |

## The split

```toml
# lanes
[main-thread]
branch = "plan/next-phases"
files = ["evals/**", "meta/**"]
```

One lane. Tasks 1 and 3 touch different files and could run apart, but each is under an hour and both end
in the same commit; a second branch would cost more in handling than it saves.
