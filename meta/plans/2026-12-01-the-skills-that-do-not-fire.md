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

**Answered on 2026-12-02** (`meta/reviews/2026-12-02-the-listing-is-not-the-cause.md`). A first probe
removed the method's own sibling skills and nothing changed. T2 then removed the machine's plugins and MCP
servers as well — three quarters of the listing, nine tenths of the tools — and nothing changed there either:
both skills moved *down*, by far less than their intervals. **Cause 1 is excluded.** Of the 31 missed cases on
the worst skill, **none was taken by a competing skill**: two in three oriented and then did the work
themselves, one in three called no tool at all. **Cause 3 is what the runs show.** Cause 2 is not formally
excluded, but the sessions never reach for the skill before acting, so a description they never weigh cannot
be what they declined.

## Where we are

**0.0.40 was cut on 2026-12-01 without waiting for this question**, by the owner's decision
(`d-5ed7e8-137781`), and its changelog states the measured failure; it is on every carrier one machine holds.
So this plan no longer gates a release: M4 is done, and M1 to M3 now feed the next one. Tasks 2 and 6 run only
on the machine that holds the trigger cases.

## Device runs

None. Every measurement here is a headless session on this machine; no real device and no production
system is touched.

## Milestones

- **M1 · The cause named** — **done 2026-12-02**: cause 1 excluded, and the misses are neither competition nor a declined description. Nothing was reworded.
- **M2 · The instrument trusted** — **carried over 2026-12-02** to `meta/plans/2026-12-02-what-the-sessions-do-instead.md`, which holds its tasks and the decisions they wait on.
- **M3 · The fix built** — **carried over 2026-12-02** to the same plan: the cause is cause 3, and its first experiment is that plan's task 5.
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
| 2 | Settle cause 1: run the same cases with the host's own plugin skills gone | **done** | M1 | 60 | 95 | 120 | 115 | **Cause 1 is excluded** (`meta/reviews/2026-12-02-the-listing-is-not-the-cause.md`): from 113 skills and 271 tools to 29 and 27, both skills moved *down* by far less than their intervals, and misfire stayed 0.0 in all four arms. **`--restricted` could not answer it and the plan was wrong to name it:** a restricted host takes the project's own skills away with the plugins, so the skill under test is not listed and every case is an error; the guard added on 2026-12-01 caught it on the first session. The instrument is now `--isolated` (`--setting-sources project,local --strict-mcp-config`), whose built-in tools differ from an ordinary session's only by the three that exist because MCP servers do. Each arm run twice, before and after the fixture was refreshed from 0.0.29 to 0.0.40: 192 headless sessions, 16.4 Mtok of their own. Pooled over 32 sessions an arm, the worst skill is 0.062 ordinary against 0.000 isolated and the other 0.625 against 0.656 — isolation if anything helps. **The fixture's staleness was a real defect and not a cause**; what the second run bought instead is the width of the instrument: two runs of one configuration differ by a quarter of the scale, and a canary that fired in one failed in the other. **Of 31 misses on the worst skill, none was taken by a competing skill**: two in three oriented and then did the work themselves, one in three called no tool at all. That is cause 3 |
| 3 | If cause 1: the room the bundle needs, and whether it may be asked of a machine setting | **does not run**: cause 1 is excluded | M1 | 90 | 0 | 200 | 0 | **Owner's gate, taken** (`d-5ed7e8-3d21a5`): it may, as a documented setup step that a tool checks, so the dependency is never hidden |
| 4 | If cause 2: reword only what the probe condemns, cases held out, and re-run those | **nothing to condemn**: no miss was a declined description | M3 | 120 | 0 | 250 | 0 | **Owner's gate, taken** (`d-5ed7e8-73f71a`): not before task 2 names the cause. Spends cases, which are scarce |
| 5 | If cause 3: what a session is offered that makes acting cheaper than invoking, and whether that is wrong | **selected by T2; open, and no gate holds it** | M3 | 120 | | 250 | | The hardest, and the one no rewording touches |

## Tasks: the instrument

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 6 | `brief`'s canary fired twice of three, `edit-docs`'s not at all: find why and make both runs valid | **cause named; the fix is not started** | M2 | 90 | 45 | 200 | 35 | Re-run today twice over, two runs per canary in both arms and both fixtures, 32 sessions, 1.9 Mtok. Three setup faults and no description among them: one canary is a sentence another skill's own description claims almost verbatim, and that skill took it in three of four sessions; one canary is answered with no tool at all in four of four, the same cause 3; one canary asks for work on a document the fixture does not hold, the empty-repository fault of 2026-11-30 surviving in the fixture. And one skill has exactly one canary, so a single miss invalidates everything else the run measured. Fixing a canary rewrites a case, which spends it, and the cases are the owner's own turns: no recorded gate covers this, but the owner's word is asked before his material is rewritten |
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
