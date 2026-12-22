# Plan: the run that advances alone, and the decision it hands back

State on 2026-12-22: the premise was measured first and refuted in part
(`meta/reviews/2026-12-22-what-stops-a-session.md`); four decisions of the design round are recorded
(`d-5ed7e8-b93111`, `-c8b0f1`, `-3f7ee9`, `-a1e8be`); nothing is built yet. Phase A below is this release's work;
Phase B (a scheduler on this machine) waits for Phase A to be measured, by the owner's own order of the two.

## The question now

**Two steps from a run that advances through a plan on its own: the template field it reads, and the skill section
that acts on it.**

1. **The declared fields** (T1): the plan template gains the parking policy and the continue rule. ~45 min.
2. **The run that acts on them** (T2): the `plan` skill's §5 rewritten around them. ~75 min.

Note: that gives the owner a plan that keeps moving while they are away. The decision artifact (T6, T7) is
independent of it and can run in the other lane.

## Where we are

- **The measurement:** done, committed as `d1a13bc` on `feat/autonomy-and-decision-artifact`. About 28% of this
  machine's work units produce no tool call at all; permissions and guards cause about 5% of stops.
- **The decisions:** four rows in `meta/decisions.md`, uncommitted on the same branch.
- **The build:** T1–T10 landed on `feat/autonomy-and-decision-artifact` (17 commits). The full gate passes (`release.py check`: passed; the whole suite green). The fresh-context review ran and found five defects by executing the new code; all five are fixed with tests that pin them (`35ca3f1`), and the six triggers its description comparison found degraded are restored with the cap raised (`ea6a585`).
- **Phase B (a scheduler on this machine), not started:** A scheduler on this machine (a user timer, or a cloud schedule) that starts sessions with nobody present. It is **deliberately after** Phase A: on the measurement, the machine's gap is the size of its work unit, not the absence of a trigger, and a timer that starts a session which then stops at its first report buys nothing. Phase B is planned once M1 has been measured on this machine against the prediction written in the review document.

## Device runs

| Version | What ran | Result | What it is |
|---|---|---|---|
| — | none | — | this plan touches no device; the gate's suite is its only run |

## Milestones

- **M1** · the owner leaves a plan running and comes back to advanced work, not to a waiting question · done — T1 to T5, reviewed.
- **M2** · the owner asks for a decision and gets a page that evaluates every option · done — T6 to T9, reviewed.

## Running now

### Lane A · the run that advances

- T1, T2, T3, T4, T5 · waiting
- → M1

### Lane B · the decision artifact

- T6, T7, T8 · waiting
- → M2

## The owner's

**Every gate is written here before the work starts.**

**Continue:** a report is not a stop — the run reports a finished task and starts the next one on its own.

**Parking:** `default` — a simple or reversible question is parked and answered with a default written as `unattended: <question> -> <default>`; every other one is parked with the task it blocks, and the run advances through the tasks that do not depend on it.

- [before the cut] **The release's cut**: a cut is the owner's by `d-5ed7e8-dd2ad3`; T9 waits on it.
- [when you like] **Phase B, the scheduler**: whether a timer on this machine may start sessions with nobody
  present, and what it may touch. Nothing in Phase A waits on it; it is the second half of the owner's "las dos,
  por fases".
- [to decide] **Publication of a decision page** (T8): publishing sends content outside the machine, so each
  publication is asked for at the moment, never defaulted.

## Needs, risks and the fresh read

- **Needs from unmerged work:** none. The branch holds everything; no carrier is touched.
- **Risks the review probes:**
  1. *A run that advances past a gate it did not recognise.* Pinned by a test that gives a plan a gate and asserts
     the run stops that task and starts an independent one.
  2. *A default taken on a question that was not reversible.* Pinned by a test that the `unattended:` line is written
     for every default taken, and that a non-reversible question never gets one.
  3. *The look-ahead builds something.* Pinned by a test asserting the blocked path produces only written options,
     no file outside the plan and the decision document.
  4. *Two formats drifting apart* (`d-5ed7e8-a1e8be`'s accepted cost). Pinned by a test that both renderers still
     produce a page from their own fixture at every build.
- **Spike:** none. Every unknown of this plan was settled by the measurement or by the design round.
- **Fresh read:** done, 2026-12-22, a delegate in a fresh context that ran the new functions rather than reading them. Five defects, all fixed test-first; one judgement call (the degraded descriptions) went to the owner, who chose to restore them and raise the cap.

## Tasks

| # | Task | State | Waits on | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Rounds |
|---|---|---|---|---|---|---|---|---|---|
| 1 | The plan template declares the parking policy and the continue rule (`d-5ed7e8-c8b0f1`, `-b93111`) | done | — | M1 | 45 | 35 | 25 | 30 | 0 |
| 2 | `plan` skill §5: a report is not a stop; the run advances; the policy is read, not assumed | done | 1 | M1 | 75 | 55 | 50 | 45 | 0 |
| 3 | `bundle.py now` parks a question with the task it blocks, and survives a compaction | done | 1 | M1 | 60 | 50 | 40 | 45 | 0 |
| 4 | The look-ahead on a blocker: probable paths with prices, common work only, next plan drafted (`d-5ed7e8-3f7ee9`) | done | 2, 3 | M1 | 90 | 70 | 60 | 55 | 0 |
| 5 | The return report: what was done, what is parked, the paths, the questions ready to fire | done | 4 | M1 | 60 | 40 | 40 | 30 | 0 |
| 6 | The decision document's shape: a plain-language summary first, then options, criteria, price, what each forecloses, the recommendation (`d-5ed7e8-a1e8be`) | done | — | M2 | 45 | 30 | 30 | 25 | 0 |
| 7 | `bundle.py decide page FILE --out HTML`: the summary at the top, a before-and-after comparison, and every comparable figure drawn rather than described | done | 6 | M2 | 120 | 110 | 80 | 95 | 0 |
| 8 | The `decide` skill: it gathers the context a decision needs and refuses to ask a visual or data decision in text alone | done | 7 | M2 | 75 | 65 | 50 | 55 | 0 |
| 9 | The question rule in `prompt-context.md` §15: a decision that can be shown is shown before it is asked | done | 7 | M2 | 60 | 35 | 45 | 30 | 0 |
| 10 | Tests for T1–T9, red-checked; changelog fragments; `release.py build` and `check`; the fresh-context review | done | 5, 8, 9 | M1 | 90 | 150 | 70 | 120 | 1 |

Calibration: **uncalibrated.** `bundle.py plan calibrate` over this repository's latest plan reports no finished task
with an actual beside its estimate, so nothing is projected and these estimates carry no measured ratio behind them.
Each actual is recorded as its task lands, which is what makes the next plan calibrated.
