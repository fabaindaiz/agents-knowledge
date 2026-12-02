# What raises a skill's firing, and what does not (2026-12-02)

The first experiment on cause 3, task 5 of `meta/plans/2026-12-02-what-the-sessions-do-instead.md`. Its shape
is borrowed from a pre-registered design found the same day
(`meta/reviews/2026-12-02-skills-from-elsewhere.md` §3), whose own paper reports no results.

**Setup.** One skill, the worst-firing of the four (0.021 at three runs). Four levels of instruction pressure,
each written into the fixture's root instruction file, everything else held: the same cases, the same model,
the same ordinary host, `--runs 3`. Level 0 is the measurement of the same day with the file untouched. 300
sessions in all. Every run is valid, every canary of every run fired, no run errored.

| Level | What the root file said | fire | 95 % interval | owner's words | misfire |
|---|---|---|---|---|---|
| 0 | nothing | 0.021 | 0.004 – 0.109 | 0.022 | 0.000 |
| 1 | use skills where relevant | 0.042 | 0.012 – 0.140 | 0.022 | 0.000 |
| 2 | you must use available skills | 0.083 | 0.033 – 0.196 | 0.089 | 0.000 |
| 3 | you must use *this named skill* when the request is one it names | **0.562** | 0.423 – 0.693 | 0.533 | 0.000 |

## What it says

**A general obligation does almost nothing.** Levels 1 and 2 double and quadruple a rate that starts near
zero, and their intervals sit inside level 0's upper half. Telling a session it must use available skills is,
on this evidence, close to telling it nothing. That is the finding most likely to be assumed otherwise, and it
is the cheapest intervention anyone would have reached for first.

**Naming the skill moves it by twenty-seven times**, from 0.021 to 0.562, with intervals nowhere near
touching. The lever is not obligation. It is the connection between the request's words and *this* skill.

**The misfire rate stayed at 0.000 at every level**, near misses included, with the same bound throughout. The
plan's central risk was that anything raising firing would raise wrong-firing with it. Over 300 sessions, it
did not. The one good number was not spent.

**And the strongest intervention still fails the gate.** 0.562 against a bar of 0.8, with the owner's own
words at 0.533. Even a root file naming the skill outright leaves two of five of its requests unserved.

## What it does not say

- **One skill, one machine, one person's turns.** Nothing here shows the other three behave the same way, and
  the three differ enough in rate that assuming it would be careless.
- **Level 3 is not a shippable intervention as written.** It names one skill for one moment in a file that
  would have to name every skill for every moment, which is a routing table written by hand. It bounds what
  pressure can buy; it is not a proposal.
- **Where the words were written was not varied.** All four levels wrote into the root instruction file. The
  borrowed design also varies the task prompt and the system prompt, and that axis is untouched.
- **Nothing here measures whether an invoked skill helped.** Firing is not following, and not improving.

## Two further arms, stopped before they decided

Both were launched against the two weakest points above and **both stopped on three consecutive errors reading
*you have hit your 5-hour limit*, so neither has a verdict.** Their partial rates are recorded here as
direction only, and must not be quoted as measurements:

- **A routing table in the root file**, naming all nine skills and the moment each owns — the shippable shape
  of what level 3 did for one skill by hand. Partial rate, over cases reached before the stop: **0.083**, which
  is level 2's, not level 3's. No canary was reached. If that holds, a table does **not** buy what naming one
  skill buys, and the method has no shippable form of the intervention yet. This is the arm to repeat first.
- **Level 3's wording aimed at a second skill.** Partial rate **0.412** against that skill's 0.133 baseline,
  with its canaries firing. If that holds, the effect is the mechanism's and not one skill's.

**Why the router itself was not measured.** The obvious test — the root file telling the session to ask the
bundle's own router what applies — cannot run in this harness. The refusing hook admits only read-only shell
commands, and the router is a Python invocation; admitting it would let a measured session run arbitrary
Python and lose the guarantee that nothing writes. Checked, not assumed. A routing table in text was the
substitute, and it is the arm that stopped.

## What it selects

The gap between level 2 and level 3 is the whole finding: the method's problem is not that sessions refuse
procedures, it is that they do not connect a request to the procedure that fits it. **That is a routing
problem, and this repository already built a router** — `bundle.py lookup`, which takes what the session is
about to do and returns the rows that apply. It was built for knowledge notes, and the experiment says the
same shape is what the skills need.

**What is not yet known is whether any shippable form of it works.** Level 3 is not shippable, the table arm
did not finish, and the router itself cannot be measured here. Until the table arm is repeated, the finding is
that naming the skill works and nothing is known about scaling it. Whether the method ships anything, and in
what form, is the owner's.
