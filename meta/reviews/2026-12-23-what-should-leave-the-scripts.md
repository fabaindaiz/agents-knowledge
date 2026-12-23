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
working tree, which obeys it. **The installed plugin runs the same hook with `--from-plugin`, and it is the last
released version, from before the decision — so it still routes.**

**The project's copy yields, so only the plugin routes.** Run as the host runs it, with no flags, the project's
copy prints nothing; `plugin_runs_hook` returns True because the enabled plugin wires the same hook with
`--from-plugin` at a version not below its own.

A middle version of this document claimed the opposite — that neither copy yields and both run today. **That claim
was false, and the probe behind it was wrong twice over:** it called `plugin_runs_hook(repo, name, host_event)`
when the signature is `(repo, host_event, name)`, so the match could never succeed, and it passed `--from-plugin`
to the hook, which is precisely the flag that *skips* the yield being tested. Both messages seen in this session's
transcript come from the plugin, not one from each copy: the released copy prints the *read the index yourself*
line when the request is not in English and the card rows when it matches, and both were reproduced from it.

**Where a collision really is coming:** the yield requires the plugin's version to be at least the tool's. Cut this
repository to the next version while the installed plugin stays at the last one, and `plugin_runs_hook` returns
False — then the project's copy runs its once-a-session line **and** the old plugin keeps injecting rows, until
the plugin is reinstalled from the new tag.

Reproduced, same input to both copies:

| Copy | Output, same input |
|---|---|
| the tool on the default branch | silent, because it yields; forced past the yield it gives the index's path, **398 characters, once per session**, and nothing after |
| the installed plugin, last release | `Rows of the bundle that may apply to this request …` with up to three card rows, **on every prompt** |

Measuring that first row takes three things a probe gets wrong by default: the session id must come from
`CLAUDE_CODE_SESSION_ID`, since a `session_id` in the hook's JSON is ignored; a probe run inside this session reads
a marker this session already set; and the flag used to force the hook past its yield must be `--spare`, never
`--from-plugin`. Every one of those mistakes was made here first.

Measured over four real prompts through the released copy: **0, 341, 400 and 556 characters**, about a hundred
tokens when it fires. A later probe on a fifth prompt returned more than twice the longest of those four, so a hundred tokens is the low
end of the range and not its top; the sample is small either way. It fired on most of this session's turns. It stayed **silent on the one subject this session
actually spent itself on** — a guard refusing a command — and the row it did inject on four consecutive turns was
about rewriting published commits, which was opened zero times. That is the sixty-day measurement of
[`2026-12-22-does-the-card-router-retrieve.md`](2026-12-22-does-the-card-router-retrieve.md) reproduced in one
session.

**The index read whole is 130 lines and on the order of six thousand tokens, once.** The router costs about a hundred tokens on
most turns. Over a session of this length the two are the same order, and the index is strictly more information:
every row, judged by the model against what it is actually doing, instead of up to three chosen by keyword. Under a
criterion that will spend context for a better answer, there is no case left for the matcher at all.

**The cut alone does not close this, and for a while it makes it worse.** The old copy stops routing only when
the plugin on each machine is reinstalled from the new tag; between the cut and that reinstall, both copies speak.
So the cut is necessary and not sufficient, and the step that actually ends the router is the plugin update that
follows it.

## 2. A mechanism shown wrong by its own output, in this session

`bundle.py memory-diff` compares the assistant's local memories against the repository and says which the
repository holds nowhere. In this session's close it reported **three memories as held only on this machine**.
The three were `findings-reported-honestly-paper-style`, `review-turn-format` and
`owner-authorization-unblocks-merges`. All three were read against the repository by hand. **The first two were
held whole**, and the rule of the third was held — one in the root instruction file, two in principle 15, which carries the four modes of the *review more*
answer, the one-click check before a costly decision, and the table of skills offered before a plan.

**The third was not held whole, and saying so cost a second reading.** It keeps
one operational clause the repository did not have anywhere: that `git push origin <sha>:main` fast-forwards from
an isolated worktree without leaving it, and that an isolation default is not a reason to hand the command back to
a human who will then find it refused by the same isolation. The rule around it was held; that clause was not. It
has since been written into the close's own skill, where it belongs. **So the close that reported *nothing to
move* was wrong**, and the tool was closer to right than the reading that corrected it.

The matcher looks for a rule's words together. A rule written once as the owner said it and once as the method
states it does not share its words, so the tool cannot see it. **A model reading both can, and did** — including,
in the end, seeing the one clause that really was missing, which the first reading had waved past. The command's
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

The question guard runs twice, from two different places: this repository's settings wire only
`.claude/hooks/question_guard.py`, and the plugin's own `hooks.json` wires `bundle.py hook question`. Both fire on
one call, and both implement the same rules. One of them refused a question of mine in this session for lacking a *review
more* answer, which is the fourth counted incident of that friction. The duplication is a correctness question, not
a Markdown one.

Everything else wired into a hook, the gate or CI is deterministic and answers something a reader cannot see: the
privacy rules, the trailers, the checksums, the guard, the after-edit checks, the live state. The after-edit hook
caught a real privacy warning in this session, one line after the edit that caused it. **None of these is a
candidate.**

**A correction to this document's first version, which said the model judge of `d-5ed7e8-d25333` was never built.**
It is built and running: `JUDGE_PROMPT` in the tool, wired as a `type: prompt` hook on the cheapest model over
`Edit|Write|MultiEdit|NotebookEdit`, with `continueOnBlock`, in both this repository's settings and the plugin's —
which is to say on the agent's own bounds, exactly as the decision's `unconfirmed:` clause set them. The error came
from reading the decision's enforcer column, which still says *pending*, instead of the code. **What can be said is
that it has been running through this whole session and named nothing**, and nobody has measured whether that is
because the edits were clean or because it is mute. That measurement, not a removal, is what it needs.

## 5. The measurement commands rank last now

`usage`, `compaction`, `turns`, `home`, `schedule`, `report` and `lookup` are invoked by no hook, no gate and no
CI; the `lanes` subcommand is reached only through its skill. The previous document ranked them fourth for removal against a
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
| `never-block-the-session-on-a-long-wait` | run it in the background and keep working, or report (stored as an *extends* row, not a new one) |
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


## This document was wrong three times, and each correction is above

Two delegates read it against the machine, in two rounds.

The first found that its claim *the model judge was never built* was false — it is built, wired and running — and
that its claim *all three memories were already in the repository* was too strong. Both were checked again here and
the delegate was right both times.

The reply to that round then introduced a **worse** error than either: it rejected the delegate's account of the
prompt hook and asserted that both copies run today. The second round refuted it, and the refutation holds. The
probe behind the bad claim had the function's arguments in the wrong order and passed the one flag that skips the
check it was testing — two independent mistakes that happened to agree, which is why the wrong answer looked
consistent with a transcript that in fact had a simpler explanation.

**The lesson that generalises is not about hooks.** A correction is not safer than the thing it corrects, and a
measurement that merely confirms the reading you already arrived at deserves the same scrutiny as one that
contradicts it. The first delegate was right and was overruled; what caught it was running the thing a second time,
with no flag that could flatter the answer.
