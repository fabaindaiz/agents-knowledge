# What actually stops a session on this machine

Measured on 2026-12-22, in this session, over this machine's own session transcripts of the last thirty days,
read-only, with the owner's authorisation to read the listed carriers and the local transcripts. Only ratios and
orders of magnitude are recorded here; no repository, person or path is named. The scripts ran from a scratch
directory outside the repository and nothing they read was copied into it.

**The question:** the owner asked for autonomous development on this machine, and the roadmap already holds an
unattended mode (`i-5ed7e8-3eb141`'s neighbour, `i-5ed7e8-d23f66`). Before designing it, what is it that actually
stops a session?

## The method

Every transcript of a real project folder modified in the window was parsed (the host's own trigger folders, which
are ephemeral and hold no project session, were excluded). A **hand-back** is an assistant turn that ends with no
tool call and is followed by a real human message; a **work unit** is everything the agent does between two human
turns. Counts below are of hand-backs and units, not of incidents.

Scale: a few dozen real sessions, a few thousand work units, tens of thousands of tool calls, over a machine
carrying roughly two dozen repositories.

## What was refuted

**The obvious hypothesis — that the session stops because it asks too much, or because permissions and guards
block it — is false on the data.**

| Cause of a hand-back | Share |
|---|---|
| The agent reported and waited | about 72% |
| The agent asked something | about 28% |
| …of which a permission refusal | about 1% |
| …of which a hook or guard block | about 4% |

And the questions are not wasted: **fewer than one hand-back in twenty-five** drew a reply carrying no information
(a bare *sí*, *dale*, *continúa*). About 96% drew a real instruction or answer, median length under a hundred
characters. The human is genuinely steering, not rubber-stamping. Removing questions would remove information, not
friction.

## What the data does say

**The unit of autonomous work is bimodal, and its lower mode is empty.**

| Tool calls in one work unit | Share of units |
|---|---|
| none at all — pure conversation | about 28% |
| one to three | about 14% |
| four to ten | about 15% |
| eleven to thirty | about 20% |
| more than thirty | about 23% |

Median: about six tool calls per unit; the ninetieth percentile is an order of magnitude higher.

So the machine **already runs long stretches alone** — nearly a quarter of its units are over thirty tool calls.
What it also does, in more than a quarter of units, is spend a whole exchange producing no action. That is the leak.
The two modes are the same session alternating between working and negotiating.

**Hand-backs per session run to a few dozen on average, and into the hundreds in the worst case.** The worst
sessions are not the ones that ask most; they are the ones whose units are smallest.

## A measure that failed, recorded as failed

An attempt to classify what each human reply supplies (correction, continuation, new task, pointer, approval with a
rider) left about four fifths unmatched by its patterns. The classifier is the thing that failed, not the replies;
no conclusion is drawn from it, and the shares it did produce are not reported as findings. Anyone repeating this
should classify by reading a sample, not by pattern.

## What follows for the design

1. **Autonomy here is not a permissions problem.** Widening what runs without asking would buy about one stop in a
   hundred. The authorization boundary in `AGENTS.md` is not what holds the machine back.
2. **It is not a question-volume problem either**, on this evidence. Batching questions (`i-5ed7e8-d23f66`) is worth
   doing because it moves them out of the work, not because they are wasted.
3. **It is a problem of the unit's size.** The lever is whatever makes the next step derivable without a human turn:
   a written plan with its gates declared, a task list the run can advance on its own, and a rule that a report is
   not a stop. Roughly 28% of units — the empty ones — are the budget this would recover.
4. **A prediction, written before the build:** if the unattended mode is built as the roadmap describes, the share of
   units with no tool call should fall by at least half on this machine within two releases, and the share of
   hand-backs that are "reported and waited" should fall below half. If neither moves, the mode did not address the
   cause and this document was wrong.
