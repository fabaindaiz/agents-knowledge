# Plan: the skills that do not fire

**Measured against this repository's own record.** `bundle.py plan calibrate` over the plan of
2026-11-30: **actual came to 0.64 of estimate over 17 finished tasks.** Every estimate below is written
as it was made and is never rewritten; the column beside it is the only honest thing this table holds.

## The question now

Two valid trigger runs say the method's skills do not fire on the owner's own words: one skill fired on **none** of the sixteen turns it was measured on and another on **fewer than a fifth** of its own, against a gate of 0.8. Two further runs are invalid, so they say nothing. The
misfire rate is **0.0 everywhere** — nothing fires wrongly; the sessions orient, then do the work
themselves and invoke nothing.

The question is not yet *how to word a description*. It is **which of three causes this is**, because the
three need different work and only one of them is a wording problem:

1. **The listing is full.** A session on this machine sees about four hundred skills from plugins,
   carrying roughly thirty times the bundle's own description text. The host lists descriptions inside a
   budget and drops them when they overflow, least-used first; in a scratch repository the bundle's are
   the least used that exist. If this is the cause, no rewording can reach a description that was never
   listed.
2. **The descriptions are wrong**, and a session reads them and declines. This is what task 3 of the
   previous plan assumed.
3. **The model prefers to act**. The request is answerable without a process, the session orients and
   answers, and a skill is a cost it sees no reason to pay. If this is the cause, the fix is not in the
   description at all.

A probe has run and narrowed it: with the method's own sibling skills removed, nothing changed — `lanes`
still fired on none of the probe's requests. Cause 1 is not yet excluded, because the harness keeps the machine's own
plugins loaded in every run; T2 settles that.

## Where we are

**0.0.40 was cut on 2026-12-01 without waiting for this question**, by the owner's decision
(`d-5ed7e8-137781`), and its changelog states the measured failure; it is on every carrier one machine holds.
So this plan no longer gates a release: M4 is done, and M1 to M3 now feed the next one. Tasks 2 and 6 run only
on the machine that holds the trigger cases.

## Device runs

None. Every measurement here is a headless session on this machine; no real device and no production
system is touched.

## Milestones

- **M1 · The cause named**, with the probe's figures beside the full run's. Nothing is reworded first.
- **M2 · The instrument trusted**: the two invalid runs made valid, so four skills are measured and not two.
- **M3 · The fix built**, whichever of the three it is, with the measurement that says it worked.
- **M4 · The release decided**: cut with the skills measured, or cut with the failure recorded as
  `d-5ed7e8-4bee20` recorded 0.0.39's, and said plainly in the changelog.

## Running now

| What | Since | Expected | What waits on it |
|---|---|---|---|
| Nothing | | | |

## The owner's

Gates the run may not pass on its own. **All four decided by the owner on 2026-12-01**, each recorded in
`meta/decisions.md`:

- **No rewrite before the cause** (`d-5ed7e8-73f71a`).
- **The host may be asked for room**, if the listing is the cause, as a documented setup step a tool checks
  (`d-5ed7e8-3d21a5`, against the recommendation).
- ~~0.0.40 is held until M3~~ (`d-5ed7e8-5cde7f`, against the recommendation), **superseded the same day**: cut with the failure recorded (`d-5ed7e8-137781`).
- **The gate stays at 0.8** (`d-5ed7e8-a14e73`).

The gates as they were put:

- **Whether a wording change ships at all** before the cause is named. A rewrite that follows a failed
  measurement looks like a fix and may be noise; T4 waits on this.
- **Whether the bundle may ask the host for room** — raising the skill-listing budget is a setting on the
  owner's machine, not a repository file, and a method that needs a machine setting to work is a method
  with a hidden dependency. T3 waits on this.
- **Whether 0.0.40 ships with two skills measured and failing.** T8 is that decision and nothing else
  in this plan may take it.
- **Whether the trigger gate of 0.8 is the right bar**, given that no skill has ever met it. A gate
  nothing passes is either a true verdict or a wrong gate, and only the owner can say which.

## Needs, risks and the fresh read

- **The probe may say the listing is full, and then most of this plan is wrong**, in the good direction:
  the descriptions are fine and the work is about room, not words. The tasks below are written so that
  T1 selects the branch rather than being overtaken by it.
- **A risk the measurement itself carries:** the cases are the owner's real turns, taken from one person
  on one machine. A skill that does not fire for him may fire for another carrier's owner. Nothing here
  measures that, and no claim below should be read as general.
- **`misfire = 0.0` is the one good number and must not be spent.** Any change that makes a skill fire
  more will also make it fire wrongly; the re-run must report both, and a rise in misfire is a failure
  even when the fire rate climbs.
- **Two of the four runs are invalid.** Treating four verdicts as if they were four measurements is the
  error this plan most needs to avoid.

## Tasks: naming the cause

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | The competition probe: the same requests with the repository's own skill set removed | **done** | M1 | 20 | 15 | 60 | 35 | the skill fired on none of them, canary 1/1, lenient 0.2 — the same as the full run. **It narrows rather than settles:** the harness leaves the machine's own configuration loaded on purpose, so the several hundred plugin skills were present in both runs. What it does settle is that competition from the method's own sibling skills is not the cause |
| 2 | Settle cause 1: run the same cases with the host's own plugin skills gone | **harness ready; the run waits on the cases** | M1 | 60 | | 120 | | Method found while writing this plan: `--restricted` makes the host ignore user and project settings, and so the installed plugins, while `--tools` gives Bash back so the session can still orient. If the rate is unchanged, the listing is not the cause and only causes 2 and 3 remain. **Harness, done:** `trigger.py --restricted [--tools]`; a restricted host ignores the project's settings.json, so the refusing hook travels through `--settings`, and a session whose listing lacks the skill is now an error rather than a miss, so a host that dropped the project's skills too cannot read as cause 1 excluded. The run prints the listing's size, which is how the plugins' absence is verified. After the closing review: `--strict-mcp-config` is passed too, since `--restricted` alone keeps the machine's MCP servers; and the `--tools` list is **not verified** to match an ordinary session's tools, so compare the two init events' `tools` before reading any rate. The cases and fixture are not on every machine: the run happens where they are |
| 3 | If cause 1: the room the bundle needs, and whether it may be asked of a machine setting | not started | M1 | 90 | | 200 | | **Owner's gate, taken** (`d-5ed7e8-3d21a5`): it may, as a documented setup step that a tool checks, so the dependency is never hidden |
| 4 | If cause 2: reword only what the probe condemns, cases held out, and re-run those | not started | M3 | 120 | | 250 | | **Owner's gate, taken** (`d-5ed7e8-73f71a`): not before task 2 names the cause. Spends cases, which are scarce |
| 5 | If cause 3: what a session is offered that makes acting cheaper than invoking, and whether that is wrong | not started | M3 | 120 | | 250 | | The hardest, and the one no rewording touches |

## Tasks: the instrument

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 6 | `brief`'s canary fired twice of three, `edit-docs`'s not at all: find why and make both runs valid | not started | M2 | 90 | | 200 | | Until this, two of the four skills are unmeasured |
| 7 | The harness records its cost per run, so a trigger eval can be priced before it is spent | **done** | M2 | 60 | 20 | 120 | 60 | The same gap as task 18 of the previous plan. Each session's tokens (summed once per assistant message) and wall time go into `--out` and the printed `cost:` line; dollars only when the host's result event reports them, which a session the harness ends early never sends, so none is estimated. Unverified against a real stream until the next run |

## Tasks: the release

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 8 | Decide 0.0.40: cut with the failure recorded, or hold until M3 | **done** | M4 | 30 | 5 | 60 | 10 | **Owner's gate**, taken twice the same day: first held until M3 (`d-5ed7e8-5cde7f`), then cut with the failure recorded (`d-5ed7e8-137781`, superseding it) |
| 9 | Whichever way T8 goes, the changelog says what the instrument found, in the words a carrier reads | **done** | M4 | 45 | 25 | 90 | 40 | `sources/bundle/CHANGELOG.md` §0.0.40: the two failed skills by name and rate, the two unmeasured, misfire 0.0, the cause open, and *name a process to get it*; shortened once to fit the export cap |

## The split

```toml
# lanes
[main-thread]
branch = "plan/next-phases"
files = ["sources/**", "meta/**", "evals/**", ".claude/**", ".agents/**", "MANIFEST.md", "AGENTS.md", "CLAUDE.md"]
```

One lane. Every task here writes either the evaluation harness or the skills' own text, and a second
lane touching those collides with the first on its first commit. The probe and the counting are
read-only and need no lane at all.
