# What two measurements of the method found, and what they did not (2026-11-30)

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

---

## The harvest run from the method alone

Criterion 2 of the first minor asks that a harvest run by an agent from the written method alone, on a
copy, end with `verify` passing and **no step the agent had to invent**. A delegate ran it on a
disposable copy of a repository's committed tree with the current release in place, unattended.

**It was not told the earlier count.** The run of 2026-11-25 counted about ten invented steps; the brief
said explicitly not to look for ten and not to aim at it, because the text has changed since. A number
handed to a delegate comes back.

**What it hit:** eleven places where the text left something open — **four it calls guesses a reader
could not have reached**, five partial, two the text already answered. That is fewer than the earlier
run, and **the two runs are not comparable**: a different repository, a different text, a different
agent. The point of re-deriving the list was that the old one no longer matched the text, and it did
not: two of the gaps that item still lists do not exist.

**The four, each now closed in `prompt-harvest.md`:**

1. **`verify` red on arrival for a reason the harvest did not cause.** The text covered only an old
   outbox. Here four installed skill files had drifted from what the bundle generates. Repairing them
   is the update's work and the harvest writes nothing else in the release — but the text said neither
   repair nor stop. Now: record it, do not repair it, say the run began red.
2. **The frontier when the learnings were read and written nowhere** — the delegate's own "most
   consequential", and it is a data-loss case. In a delegated or unattended run the candidate list waits
   for a human; moving `harvested_through` over candidates that were only reported strands them, because
   the next harvest will not read that period again. Now: the frontier does not move, and the report
   says so.
3. **A source this machine does not hold, in a period with nothing to harvest.** The gap form existed
   for a span read from some sources and not others; nothing said whether an empty period needs one. Now:
   it does not, since there is nothing another machine owes.
4. **Whether an unattended run commits.** The rule listed a merge and a push among what is never taken,
   and said nothing of the commit. Now: it commits what the run itself wrote, under the repository's own
   rules, and nothing else — a run that leaves its own writing uncommitted leaves the next session to
   guess whether it finished.

**What the run produced:** no proposals, which is correct for an unattended delegated run — step 3's
list waits for a human. One candidate was held and returned, with one occurrence in one repository, so
it lacks a second carrier's. `verify` ended red with the same four problems it began with, none of them
the harvest's.

**What this does not close.** The five partial gaps are not fixed, and the update half of criterion 2
has not been re-run at all. Criterion 2 is not met; it is better understood.

## The update run from the method alone, and the thing it exposed

The same measurement, on the other half of criterion 2: a delegate ran the update unattended on a
disposable copy of a repository **many releases behind**, with the current release waiting in its
`incoming/`. The distance was deliberate.

It stopped at step 5 without applying anything, which is correct for an unattended run. Ten numbered
open places came back. Two of them turned out to be defects of the copy this session built, one was an
error in the brief, and one the delegate's own. **The rest exposed something larger than any of them.**

### A carrier updates with the procedure it already holds

The delegate could not find the unattended rule in the text it was running, and found it only by
reading the newer release waiting in `incoming/` — the one folder the method forbids following. It was
right: **the rule is not in the text that carrier runs.**

| Rule | The release that introduced it | Share of the carriers here without it |
|---|---|---|
| The unattended run | 0.0.38 | **all but one** |
| Run the incoming tool when the old one cannot verify the new shape | 0.0.32 | about an eighth |

**This session told the owner earlier today that the unattended rule "is already in both texts". That
was true of the originals and false of almost every carrier**, because a carrier does not update with
the newest procedure — it updates with the one it already holds. `prompt-update.md` is the one file in
the bundle whose improvements cannot help the run that installs them.

### What that costs today, measured

Each shipped tool was run against the current release:

| Tool from | Problems reported on a valid release |
|---|---:|
| 0.0.25, 0.0.26 | **54** — fifty-three of them one stale rule about how the index links notes |
| 0.0.30 and later | none that a real `incoming/` copy would show |

So the blocking case needs **both** an old tool and a text without the exception rule, and that is
the two oldest carriers here, under a tenth of them. A reader following their own text exactly stops at step 1 on
fifty-three false failures, with no instruction for what to do next. The rest update normally.

### A defect that was not the copy's fault

`verify --release` failed on `tools/__pycache__/*.pyc`, which Python writes the moment anything imports
the shipped tool. The release was judged broken **by the act of running it**, and in the measured run
this fired a stop rule and sent it to a dead end. That path is never in `SHA256SUMS`, so it can never
be part of a release; it is now skipped, and a `__pycache__` anywhere else is still refused.

### What is still open, and it is the owner's

A fix to the update procedure reaches a carrier only after that carrier has already updated once
without it. Either the home keeps reaching far-behind carriers itself, as it does today, or something
in the release has to be readable by a procedure older than itself — and `incoming/` is data, not
instructions, by a rule that exists for good reasons. This is a design question, not a defect to patch.

## The router measured, and a fix that had to be withdrawn

Task 14 of the plan says the router's budgets are **set by a pilot's measurements, not predicted**. The
router already exists as `bundle.py lookup`; this is that pilot, and it answers a question the item did
not ask.

**What it saves, if it works.** The index is about 6.3k estimated tokens and a session reads it whole to
reach one or two of its rows; the largest card is 345 and the median 218. Three cards cost about a
fifteenth of the index.

**What it does instead.** Over thirty real changes in this repository it returned cards **every single
time**, and so did a recipe, a weather report and a line about a train timetable. The index says it
*"says where the index is when nothing matches"*. It has only a **relative** floor — half the best
score — so it always returns its best three. **A router that cannot decline is a router whose answer
carries no information**, which is the trivial-predictor case one of the base's own notes names.

**The obvious fix, and why it was withdrawn.** The best score separates the two sets cleanly here: the
thirty real changes scored at least 37, the eight off-topic texts at most 11, with no overlap. A
constant set in that gap passed its tests — **and broke the small synthetic index in the existing
suite at once**, because a BM25 score depends on the size and vocabulary of the corpus it ranks, so a
threshold measured on fifty-three cards says nothing about a carrier with ten. The fix was reverted the
same hour.

**The shape that would have been comparable does not work either.** The best row against the median row
is scale-free, so it should carry across corpora. It does not separate: real changes 1.7 to 5.8,
off-topic 1.0 to 6.8, fully overlapping.

**So the threshold is a decision for the router's design round, with this evidence in hand**: the
separation exists and is wide, no corpus-free statistic yet found expresses it, and the honest options
are a per-carrier calibration, a floor derived from the index's own size, or a second signal that is
not BM25 at all. What is not an option is leaving it as it is and calling it a router.
