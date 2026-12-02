# The listing is not the cause: what the isolated host measured (2026-12-02)

Task 2 of `meta/plans/2026-12-01-the-skills-that-do-not-fire.md` asked which of three causes the
trigger failure is. **Cause 1 — the skill listing is full, and the bundle's descriptions are dropped
before a session ever sees them — is excluded.** The evidence also narrows what is left, and it does
not point where the plan's task 4 assumed.

All four runs below are one session per case, one run per case, the same model pinned across arms, the
same fixture, the same `.claude/` copied in. The cases are the owner's own turns and are not quoted
here; they live outside every repository.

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

| Skill | arm | strict fire | 95 % interval | owner's words | misfire |
|---|---|---|---|---|---|
| A | ordinary | 0.062 | 0.011 – 0.283 | 0.0 | 0.0 |
| A | isolated | 0.000 | 0.000 – 0.194 | 0.0 | 0.0 |
| B | ordinary | 0.750 | 0.505 – 0.898 | 0.667 | 0.0 |
| B | isolated | 0.688 | 0.444 – 0.858 | 0.667 | 0.0 |

Both skills move **down** under isolation, by far less than their intervals. If a full listing were
hiding the descriptions, this is the comparison that would show it, and it shows nothing. **No rewording
is needed to reach a description that was never listed, because it was listed.**

`misfire` stayed at 0.0 in all four arms, the one good number the plan said must not be spent.

## What the misses actually are

Across the two arms of skill A, 31 missed cases. **Not one was taken by a competing skill.**

| What the session did instead | ordinary | isolated |
|---|---|---|
| oriented in the repository, then did the work itself | 10 | 11 |
| answered with no tool call at all | 5 | 5 |
| a competing skill took the case | 0 | 0 |

Skill B's few misses are the same shape, with one exception: in both arms the same case went to the
skill the method's own ordering rule gives it, as the review of 2026-11-30 found for a different pair.

This is **cause 3**: the session sees no reason to pay for a procedure it believes it can carry out
unaided. It is not cause 1, and it is not competition. Cause 2 is not formally excluded — a session
could read a description and decline — but in these runs the sessions do not reach for the skill at all
before acting, so a description they never weigh cannot be what they rejected.

## A number from 2026-12-01 that does not reproduce

Skill B was reported on 2026-12-01 as firing on **three of sixteen** of the owner's turns. Measured
today on the same cases with an ordinary host: **0.75**, owner's words 0.667. It still fails the gate of
0.8, but it is nowhere near the published figure.

Two differences are known and neither is ruled out: 0.0.40 changed that skill's body, so today's run
measures a different text; and **the model of the 2026-12-01 run is recorded nowhere** — not in the
changelog, not in the session log, and the results directory has not been written since October, so its
output files no longer exist. Until that is settled, *three of sixteen* should not be repeated, and the
changelog of 0.0.40, which states it, is stale in that one figure.

Two gaps this leaves, both cheap:

- **A run that is not kept cannot be checked.** The harness takes `--out` and the runs that matter were
  not given one, or were given a scratch path.
- **The fixture is eleven releases behind.** Every session measured so far has read a `.agents/` at
  0.0.29. It is a confounder of every trigger figure this method has published, not only of these.

## The instrument: why the other two runs were invalid

Task 6 asked why two of the four skills measured nothing. Re-run today, two runs each, both arms, the
answer is three separate setup faults and no description among them:

- **A canary that names two skills.** One of skill C's three canaries is a sentence whose words appear,
  almost verbatim, in another skill's own description; that other skill took it in three of four
  sessions. It is not a canary, it is an ambiguous case, and one miss on it invalidates the run.
- **A canary answered with no tool at all**, in four of four sessions across both arms: the same
  cause 3 as above, reaching the one case whose whole job is to prove the setup works.
- **A canary with no referent.** Skill D's only canary asks for work on a document the fixture does not
  contain; in an ordinary host the session spends its calls searching for it and finds nothing. This is
  the empty-repository fault of 2026-11-30, surviving in the fixture rather than in the run.
- **One canary is a single point of failure.** Skill D has exactly one, so that one miss invalidated
  everything else the run measured.

## What this selects

Task 3 (the room the bundle needs) **does not run**: there is no room problem. Task 4 (reword what the
probe condemns) has nothing to condemn. **Task 5 is the one the evidence selects**, and it is the task
the plan calls the hardest and the one no rewording touches.
