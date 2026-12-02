# The listing is not the cause: what the isolated host measured (2026-12-02)

Task 2 of `meta/plans/2026-12-01-the-skills-that-do-not-fire.md` asked which of three causes the
trigger failure is. **Cause 1 — the skill listing is full, and the bundle's descriptions are dropped
before a session ever sees them — is excluded.** The evidence also narrows what is left, and it does
not point where the plan's task 4 assumed.

Every run below is one session per case, the same model pinned across arms, the same `.claude/` copied in.
**Each arm was run twice**: once against the fixture as it stood, a bundle eleven releases behind at 0.0.29,
and once after the fixture was refreshed to 0.0.40. Unless a figure is marked as one run's, it is pooled over
both, 32 sessions per arm. The cases are the owner's own turns and are not quoted here; they live outside
every repository.

## The instrument had to be rebuilt first

The plan's task 2 was to run the cases under `--restricted`. **Measured: `--restricted` cannot answer
the question.** A restricted host takes the project's own skills away along with the machine's plugins:

| | skills listed | skill under test present | tools |
|---|---|---|---|
| ordinary | 113 | yes | 271 |
| `--restricted --tools ...` | 20 | **no** | 11 |
| `--setting-sources project,local --strict-mcp-config` | 29 | yes | 27 |

Of the thirteen tools `--tools` names, three never arrive and one arrives unasked. The guard added on
2026-12-01 — a session whose listing lacks the skill is an error, not a miss — caught this on the first
session, which is the only reason the hour was not spent on a run that could have read as *cause 1
excluded* while measuring nothing.

The third row is the instrument the question needed, and `trigger.py --isolated` is now it: the host
reads the project's and local settings only, so the plugins and the MCP servers, configured for the
user, are gone, while the skill under test and the refusing hook, which live in the project, stay. Its
built-in tool set differs from an ordinary session's only by the three tools that exist because MCP
servers do. `--isolated` and `--restricted` are refused as a pair.

## Cause 1, answered

Taking three quarters of the listing away — 113 skills to 29, 271 tools to 27 — moves nothing:

| Skill | arm | strict fire, pooled | 95 % interval | owner's words | misfire |
|---|---|---|---|---|---|
| A | ordinary | 2/32 = 0.062 | 0.017 – 0.201 | 0.033 | 0/12 = 0.0 |
| A | isolated | 0/32 = 0.000 | 0.000 – 0.107 | 0.000 | 0/12 = 0.0 |
| B | ordinary | 20/32 = 0.625 | 0.453 – 0.771 | 0.583 | 0/16 = 0.0 |
| B | isolated | 21/32 = 0.656 | 0.483 – 0.796 | 0.625 | 0/16 = 0.0 |

Skill A moves **down** under isolation and skill B **up**, both by far less than their intervals. If a
full listing were hiding the descriptions, this is the comparison that would show it, and it shows nothing.
**No rewording is needed to reach a description that was never listed, because it was listed.**

`misfire` stayed at 0.0 in all eight runs, the one good number the plan said must not be spent.

## What the misses actually are

Across skill A's four runs, 62 missed cases. **Not one was taken by a competing skill**, and the counts
repeat almost exactly between the two fixtures, which is the strongest sign in these runs that the shape is
real and not a sampling accident:

| What the session did instead | ordinary, 0.0.29 | ordinary, 0.0.40 | isolated, 0.0.29 | isolated, 0.0.40 |
|---|---|---|---|---|
| oriented in the repository, then did the work itself | 10 | 10 | 11 | 11 |
| answered with no tool call at all | 5 | 5 | 5 | 5 |
| a competing skill took the case | 0 | 0 | 0 | 0 |

Skill B's few misses are the same shape, with one exception: in both arms the same case went to the
skill the method's own ordering rule gives it, as the review of 2026-11-30 found for a different pair.

This is **cause 3**: the session sees no reason to pay for a procedure it believes it can carry out
unaided. It is not cause 1, and it is not competition. Cause 2 is not formally excluded — a session
could read a description and decline — but in these runs the sessions do not reach for the skill at all
before acting, so a description they never weigh cannot be what they rejected.

## The fixture was eleven releases behind, and it was not holding anything down

The fixture every measured session reads carried a bundle at **0.0.29** while the release under test was
0.0.40. It was refreshed between the two runs of each arm, and `verify` passes on it at 0.0.40. **The refresh
moved nothing structural:**

| | ordinary, 0.0.29 | ordinary, 0.0.40 | isolated, 0.0.29 | isolated, 0.0.40 |
|---|---|---|---|---|
| A | 0.062 | 0.062 | 0.000 | 0.000 |
| B | 0.750 | 0.500 | 0.688 | 0.625 |

Skill A is identical to the case, misses and all. Skill B moves, and that is the finding the refresh actually
bought: **two runs of the same configuration differ by a quarter of the scale.** One canary fired in one run
of B's isolated arm and failed in the other, with nothing else changed, flipping that run from valid to
invalid on its own. Another skill's canary went from firing in neither session to firing in one of two.

**At one run per case the instrument cannot resolve a quarter-point difference**, and the protocol already
knows this: its stage 2 calls for `--runs 3`, and these runs did not use it. Every single-run figure this
method has published should be read with that width.

A stale fixture was still a real defect and is now fixed. It was not a cause.

## A number from 2026-12-01 that does not reproduce

Skill B was reported on 2026-12-01 as firing on **three of sixteen** of the owner's turns, a rate of 0.19.
Pooled over 32 ordinary sessions today: **0.625, interval 0.453 – 0.771**, which excludes 0.19. It still fails
the gate of 0.8, but the published figure is not inside the range this instrument produces, and the variance
measured above does not reach far enough to explain it.

Two differences are known and neither is ruled out: 0.0.40 changed that skill's body, so today's run measures
a different text; and **the model of the 2026-12-01 run is recorded nowhere** — not in the changelog, not in
the session log, and the results directory had not been written since October, so its output files no longer
exist. Until that is settled, *three of sixteen* should not be repeated, and the changelog of 0.0.40, which
states it, is stale in that one figure.

**A run that is not kept cannot be checked.** The harness takes `--out`; the runs that mattered were not given
one, or were given a scratch path. Today's eight runs are kept outside every repository, beside the cases.

## The instrument: why the other two runs were invalid

Task 6 asked why two of the four skills measured nothing. Re-run today, two runs each, both arms, the
answer is three separate setup faults and no description among them:

- **A canary that names two skills.** One of skill C's three canaries is a sentence whose words appear,
  almost verbatim, in another skill's own description; that other skill took it in three of four
  sessions. It is not a canary, it is an ambiguous case, and one miss on it invalidates the run.
- **A canary answered with no tool at all**, in four of four sessions across both arms: the same
  cause 3 as above, reaching the one case whose whole job is to prove the setup works.
- **A canary with no referent.** Skill D's only canary asks for work on a document the fixture does not
  contain; in an ordinary host the session spends its calls searching for it by name and finds nothing. This
  is the empty-repository fault of 2026-11-30, surviving in the fixture rather than in the run. Refreshing the
  fixture to 0.0.40 did not fix it — the bundle adds no file whose name carries the word the session searches
  for — though that arm did fire once in two sessions afterwards, which is the variance above, not a fix.
- **One canary is a single point of failure.** Skill D has exactly one, so that one miss invalidated
  everything else the run measured.

## The four skills, measured at three runs

Added 2026-12-02, after the instrument was repaired: every skill given three canaries, one demoted to an
ordinary case and one re-pointed at a file the fixture holds (`d-5ed7e8-9fa624`, `d-5ed7e8-c79af3`), then run
at `--runs 3` on an ordinary host. **All four runs are valid, every canary of every run fired, every run is
cleared of the dropped-description doubt by a fire on a case that did not name the skill, and none errored.** This is the first time four skills have been
measured rather than two.

| Skill | strict fire | 95 % interval | owner's words | misfire | sessions |
|---|---|---|---|---|---|
| A | 0.021 | 0.004 – 0.109 | 0.022 | 0.000 | 75 |
| B | 0.625 | 0.484 – 0.748 | 0.583 | 0.000 | 81 |
| C | 0.133 | 0.063 – 0.262 | 0.167 | 0.000 | 90 |
| D | 0.143 | 0.050 – 0.346 | 0.000 | 0.250 | 42 |

**Every one fails the gate of 0.8, and three of the four are below 0.15.** The two measured for the first
time land with the worst, not with the one that works. Whatever is happening is not particular to the two
skills the earlier runs reached.

**Skill D's misfire of 0.250 is the first non-zero this instrument has produced, and it is a label, not a
fire.** Of its twelve near misses, exactly one fires, and it fires in three sessions of three while the other
three stay quiet in all nine. That case asks for a system's documentation to be written, which is the first
clause of the skill's own description. **The skill answered its description; the case is labelled for the
skill to stay quiet, and that label is wrong.** A real misfire varies between repetitions; a mislabelled case
fires every time, which is why running three times found this and one run would have published it. It is the
same fault the review of 2026-11-30 found in cases an agent labelled, surviving in a different case. The
label is the owner's to change, and until it is, skill D's misfire figure means nothing and the other three
stand at 0.000.

**The figure 0.0.40 published is now contradicted at three runs.** Skill B was published as 0.19; measured
here over 48 sessions of expected cases, 0.625 with an interval of 0.484 to 0.748.

## What this selects

Task 3 (the room the bundle needs) **does not run**: there is no room problem. Task 4 (reword what the
probe condemns) has nothing to condemn. **Task 5 is the one the evidence selects**, and it is the task
the plan calls the hardest and the one no rewording touches.
