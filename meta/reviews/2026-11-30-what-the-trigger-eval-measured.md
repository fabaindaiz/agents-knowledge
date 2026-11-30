# What the trigger eval measured, and what it did not (2026-11-30)

The first trigger eval since 0.0.31 ran over eight skills on the day 0.0.39 was cut. Its numbers were
far below the earlier run's for every skill, including skills whose descriptions had not changed. That
shape — a uniform collapse across changed and unchanged alike — is the signature of a measurement
problem, not of the thing measured, and three separate causes were found, two of them in how the run
was set up rather than in the harness or the skills.

## 1. The window counted orientation as the choice — fixed

The harness read the first few tool calls and judged the skill by them. It lets a read-only shell
command through on purpose, so the session sees the tools it would choose between, and then counted
that command as the choice. Every case of all eight skills, **canaries included**, was captured by
`ls -la && git log`: today's sessions orient in the repository before choosing anything.

Fixed in two places, because fixing one would have looked like fixing both: judging now reads the
first calls that are not orientation, and the stream reader counts choices rather than raw calls — it
truncated at five and threw away the choice that came after the listing.

**The fix moved real numbers** (`next` 0.33 → 0.42, `user-walk` 0.17 → 0.33, `plan`'s canary from
failing to firing) **and did not change the picture**, which is what sent the search further.

## 2. Every session ran in an empty repository — the run's fault, not the harness's

Each case runs in a fresh repository that holds the skill and the carrier's `.claude/`, and nothing
else. The harness takes `--fixture` for the files a request needs; the run did not pass one.

So a request such as *build the complete plan with this* or *check the wording of the readme* had no
referent at all. The session listed the directory, found nothing, and answered in text. In one case it
made a single tool call and stopped. **The measured behaviour was correct behaviour for an empty
repository**, and tells us nothing about the description.

A probe with a small fixture — a readme, two modules, a decisions table, a pending list — changed the
behaviour immediately: the sessions read the files and reasoned about them.

## 3. Some cases are labelled for the wrong skill, and the method says so

With the fixture in place, one case's first choice was `Skill: decision-review`, where the case expects
`plan`. The request was *build a complete plan with this, let's review the pending decisions*, and
`decision-review`'s own description says to use it **first, before planning**. The skill that took the
case took it correctly, by the method's own ordering rule.

The cases were drawn from 620 of the owner's typed turns and labelled by an agent. The protocol requires
the ambiguous ones to be labelled by the owner, and that step was skipped. **Any rate computed over
labels an agent chose measures the agent's reading of the method, not the method.**

## What is left, once those three are answered

One observation survives all three and is worth carrying: in the fixture probe, a session read the
repository and then **wrote the plan itself**, with no skill invoked. If that holds under a correct
setup it is the finding that matters — not that a competitor takes the case, but that the model sees no
reason to reach for a procedure it believes it can carry out unaided. Nothing here measures that yet.

## What this says about the numbers already published

`meta/reviews/2026-11-30-interface-failures-and-the-skills.md` reports the 0.0.31 rates beside today's.
**Those columns are not comparable** and should not be read as a trend: the metric's definition changed
on 2026-11-30, the competition grew to about 110 skills and 250 tools, and today's run had no fixture.
The 0.0.31 figures stand for what they measured then.
