# Decision: should a scheduler start sessions on this machine with nobody present?

State on 2026-12-22 · decided by the owner · reversible with work · answered: wait and measure (`d-5ed7e8-db8381`)

## In one paragraph

The owner asked for this machine to work autonomously, and chose to do it in two phases. The first phase is built:
a plan now declares how its run continues, so a session advances through its tasks instead of stopping at every
report. The second phase is the question here — whether something should also *start* a session when nobody is at
the keyboard, on a timer or a schedule, so that work happens overnight and between sittings. Answering it decides
whether the machine merely stops interrupting, or genuinely runs by itself. The measurement taken before the first
phase argues for waiting, and that argument is laid out below.

## The recommendation

**Wait, and measure the first phase before building a scheduler.** The gap this machine has is the size of its unit
of work, not the absence of a trigger: roughly a quarter of all work units produce no action at all, and a timer
that starts a session which then stops at its first report buys nothing. The one thing that would change this
recommendation is the first phase failing its own prediction — if the share of empty units does not fall, the cause
was never the unit's size, and a trigger deserves a fresh look on its own merits.

## What is true today

The figures come from this machine's own transcripts over thirty days, read-only
(`meta/reviews/2026-12-22-what-stops-a-session.md`). Drawn below, the surprise is the shape rather than any single
number: the machine already works alone in long stretches, and also spends a quarter of its exchanges doing nothing
at all. The two modes are the same session alternating between working and negotiating.

| What | Today | Measured how |
|---|---|---|
| Work units with no tool call at all | 28 % | counted over the window |
| Work units of more than thirty tool calls | 23 % | counted over the window |
| Stops caused by a permission or a guard | 5 % | counted over the window |
| Stops where the agent reported and waited | 72 % | counted over the window |
| Hand-backs whose reply carried no information | 4 % | counted over the window |

## The options

### Wait and measure

- **What it looks like:** nothing is built now. The first phase ships, and after two releases the same script is
  re-run against the prediction already written down: the share of empty units should fall by at least half.
- **Before → after:** a machine that stops less often → the same machine, with a number saying whether it did.
- **Price:** 0 h now, 1 h to re-run the measurement later.
- **What it forecloses:** nothing. Every option below stays open, better informed.
- **How it is undone:** not applicable; waiting is the reversible choice.

### A user timer on this machine

- **What it looks like:** a timer starts a session each night on a named repository with a named plan, which runs
  its ready tasks, pushes a branch and leaves a report. It never merges and never touches the default branch.
- **Before → after:** work happens while the owner is present → work also happens overnight, reviewed next morning.
- **Price:** 4 h to build, plus a review round for what it may touch.
- **What it forecloses:** it commits the machine to a boundary written in advance for a session nobody watches; a
  mistake lands in a branch at 3 a.m. and is found hours later.
- **How it is undone:** the timer is disabled in one command; branches it pushed stay until deleted.

### A cloud schedule instead of this machine

- **What it looks like:** the schedule runs in a cloud session rather than here, so nothing executes on the owner's
  own machine while they are away.
- **Before → after:** nothing runs unattended locally → unattended work runs elsewhere and arrives as branches.
- **Price:** 3 h, and it needs each repository reachable from the cloud, which the private carriers are not.
- **What it forecloses:** the carriers that never leave this machine, which are most of them, gain nothing.
- **How it is undone:** the schedule is deleted; no local state to unwind.

## Side by side

| Criterion | Weight | Wait and measure | A user timer here | A cloud schedule |
|---|---|---|---|---|
| Hours to build | unweighted | 0 | 4 | 3 |
| Repositories it can reach | high | 24 | 24 | 2 |
| Unreviewed acts it enables | high | 0 | 1 | 1 |
| Evidence it rests on | high | 3 | 1 | 1 |

## What the answer unblocks

- **Phase B of the plan** (`meta/plans/2026-12-22-autonomy-and-decisions.md`): nothing in Phase A waits on it, and
  Phase B is not planned in detail until this is answered.
- **The prediction's re-run:** whichever option is chosen, the measurement is re-run either way; only a *wait*
  makes it the deciding input rather than a footnote.

## What was not asked

Whether an individual session may run longer without checking in — that is settled, and settled differently: a
report is not a stop while a plan with declared gates exists (`d-5ed7e8-b93111`). This decision is only about
something *starting* a session when nobody is there.
