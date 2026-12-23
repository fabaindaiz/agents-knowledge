# What should leave the scripts, measured against a context budget that is no longer the constraint

Written 2026-12-23, by running the mechanisms rather than reading them. It continues
[`2026-12-22-decisions-as-code-or-as-markdown.md`](2026-12-22-decisions-as-code-or-as-markdown.md), whose six
candidates are re-judged here under a criterion the owner stated afterwards: **context may be spent to get better
answers.** That inverts the argument for several of them, because the case for a matcher in front of a document was
always that it saves room.

## In one paragraph

**The biggest thing between the decided design and the agent's behaviour is not a script: it is the cut.** The
decision that stopped the prompt hook from matching notes is on the default branch and in effect nowhere, because
every machine runs the hook from the last released plugin. It was reproduced today, firing on this session's own
turns. Beyond it, one mechanism was shown wrong by its own output during this session's close, one computes a
semantic judgement with regular expressions, and one is a duplicate. The measurement commands nothing calls are a
maintenance question, not an agent-performance one, and under the new criterion they rank last.

## What was run

Every subcommand of the tool was mapped to whatever actually invokes it — the host's settings, the plugin's hooks,
the git hooks, CI, a skill, or nothing. Both copies of the prompt hook were fired on the same inputs. The index was
measured whole. The figures below are from those runs, on this machine, today.

## 1. The router still runs, and the decision that stopped it is unreleased

`d-5ed7e8-6bf821` stopped the prompt hook matching notes. The repository's own hooks run the built tool in the
working tree, which obeys it. **But the installed plugin runs the hook with `--from-plugin`, and the project's copy
stays silent when it does** — and the installed plugin is the last released version, from before the decision.

Reproduced, same input to both copies:

| Copy | Output |
|---|---|
| the tool on the default branch | nothing; it names the index once a session |
| the installed plugin, last release | `Rows of the bundle that may apply to this request …` with up to three card rows |

Measured over four real prompts through the released copy: **0, 341, 400 and 556 characters**, about a hundred
tokens when it fires. It fired on most of this session's turns. It stayed **silent on the one subject this session
actually spent itself on** — a guard refusing a command — and the row it did inject on four consecutive turns was
about rewriting published commits, which was opened zero times. That is the sixty-day measurement of
[`2026-12-22-does-the-card-router-retrieve.md`](2026-12-22-does-the-card-router-retrieve.md) reproduced in one
session.

**The index read whole is 130 lines and on the order of six thousand tokens, once.** The router costs about a hundred tokens on
most turns. Over a session of this length the two are the same order, and the index is strictly more information:
every row, judged by the model against what it is actually doing, instead of up to three chosen by keyword. Under a
criterion that will spend context for a better answer, there is no case left for the matcher at all.

**Nothing in this is new work. It ships at the cut.**

## 2. A mechanism shown wrong by its own output, in this session

`bundle.py memory-diff` compares the assistant's local memories against the repository and says which the
repository holds nowhere. In this session's close it reported **three memories as held only on this machine**.
All three were read against the repository by hand, and **all three were already in it** — one in the root
instruction file, two in principle 15, which carries the four modes of the *review more* answer, the one-click
check before a costly decision, and the table of skills offered before a plan.

The matcher looks for a rule's words together. A rule written once as the owner said it and once as the method
states it does not share its words, so the tool cannot see it. **A model reading both can, and did.** The command's
output is a judgement about meaning, which is the case the previous document reserved for Markdown.

What replaces it is smaller than what it does now: list the memories and their descriptions, and let the reader
search the repository for each. The list is mechanical; the verdict is not.

## 3. A semantic claim computed with regular expressions

`bundle.py docs fingerprint OLD NEW` answers *what carries meaning, kept by an edit*. It is counters over words,
capitalised spans, numbered chains and fenced blocks. It is run only by the `edit-docs` skill, by hand.

It is not wrong in the way `memory-diff` is wrong — nothing here says it has produced a false verdict — but it is
the same shape: a script answering a question whose subject is meaning. It is listed here so that the next time it
disagrees with a reader, the reader wins and the disagreement is recorded, rather than the tool being patched.

## 4. A duplicate, and what is genuinely load-bearing

The question guard runs twice: this repository's own `.claude/hooks/question_guard.py` and the shipped
`bundle.py hook question`, both wired. One of them refused a question of mine in this session for lacking a *review
more* answer, which is the fourth counted incident of that friction. The duplication is a correctness question, not
a Markdown one.

Everything else wired into a hook, the gate or CI is deterministic and answers something a reader cannot see: the
privacy rules, the trailers, the checksums, the guard, the after-edit checks, the live state. The after-edit hook
caught a real privacy warning in this session, one line after the edit that caused it. **None of these is a
candidate.** The model judge that `d-5ed7e8-d25333` accepted *for* that hook was never built; under the new
criterion it is newly attractive rather than newly doubtful, and it is a question for the owner, not a removal.

## 5. The measurement commands rank last now

`usage`, `compaction`, `turns`, `home`, `schedule`, `report`, `lookup` and `lanes` are invoked by no hook, no gate
and no CI; `lanes` is named by nothing at all. The previous document ranked them fourth for removal against a
standing preference for less measurement. They cost no context and change no answer, so under this criterion they
are the lowest-value thing to touch — except `lookup`, which loses its last reason once the index is read whole.

## What this does not settle

Whether the index's own rows are the right ones. The held-out set that would say so is on the roadmap
(`i-5ed7e8-a9c026`) and is not built; removing the matcher does not answer it, it only stops a second failure mode
sitting in front of it.

## The queued proposals, read for the same two things

The harvest queued 22 candidates. Read for autonomous work and for how well the agent answers, **seven method
candidates have no gap left against them** — the harvest's own verdict on each is that it lacks nothing — and all
seven are about how an agent works alone:

| Candidate | What it claims |
|---|---|
| `index-read-not-routed` | an index a model reads beats a matcher over the same index; the matcher's cheapness is an illusion once it fires every turn |
| `delegation-briefs` | a brief carries the delegator's premises and the agent honours them even when false, so the brief must declare that rejecting the premise counts as success |
| `delegated-implementers` | a delegate's shell may reset to the controller's repository between commands, so a brief that sends one elsewhere needs absolute paths and `git -C` on every command |
| `measure-before-designing-the-fix` | measure what the complaint is about before designing the fix, because the obvious hypothesis is often wrong and the design is expensive to unwind |
| `a-budget-that-forces-a-degradation` | a budget that makes a new thing degrade existing ones is working; price the rise and decide it rather than degrading quietly |
| `never-block-the-session-on-a-long-wait` | run it in the background and keep working, or report |
| `plan-calibrate` | a reader of a hand-written plan must read the template the same release ships |

Two more are the same subject and still carry a gap:

- **`delegate-with-a-stop-rule-and-a-partial-rule`** — brief every delegate with *stop when you hit a blocker* and
  *deliver what you have when your budget runs out*. Without the first, an agent that meets a real obstacle
  resolves it by guessing and returns a confident answer built on the guess. It lacks a second carrier and a count
  larger than one session. **This session's four delegates were briefed with neither**, and all four returned, so
  it adds no occurrence — but it also means the practice is still unused here.
- **`delegation-cost-is-set-by-search-not-by-model`** — a cheaper model is a choice about capability, not about
  cost: on a mechanical verification task it compensates for weaker reasoning with more tool calls and can spend
  more than the stronger model on the harder half of the same job. It lacks a second measurement on another task
  shape.

**That last one sits against an accepted decision.** `d-5ed7e8-cdf1f3` sends delegated work to a cheaper model,
and its stated reason is a week of usage dominated by research agents on the main model. The candidate does not
contradict it so much as narrow it: the decision's evidence is about *research* agents on the *main* model, the
candidate's is about a *cheap* model on a *mechanical* task, and they meet at *choose by capability, not by
price*.

**This session cannot settle it.** Four review delegates ran, all on one mid-size model, at 65k to 95k tokens and
14 to 37 tool calls each. The round that found the most important defects spent neither the most nor the fewest
tokens, and **no round was ever run on the stronger model**, so there is no comparison here, only four points on
one line. What the four do show, consistently, is the estimate: **every one ran about two and a half times longer
than predicted and under its predicted tokens.** That is a correction to apply to the next estimate, not a finding
about models.
