# Which always-rules want a hook, and which want the tool to stop asking (2026-12-02)

Task 7 of `meta/plans/2026-12-02-what-the-sessions-do-instead.md`, its analysis half. The host's own
guidance is that a rule which must hold every time belongs in a hook rather than a skill
(`meta/reviews/2026-12-02-skills-from-elsewhere.md` §2), and the instruction-pressure experiment of the same
day showed why: a session told it must use available skills fires at 0.083, barely above doing nothing. **A
rule that depends on the model choosing to honour it is not a rule that holds every time.**

The analysis finds the method's always-rules fall in three kinds, and **only one of them wants a hook**. The
evidence is this session's own record, counted rather than remembered.

## 1. Already converted, and they held

This repository runs four hooks, and three of them carry method rules that used to be prose: the privacy
rule stated at every session start and blocking a commit while it fails; the question format refused unless
every decision question carries its *review more* answer; the live state restored after compaction. **All
three fired during this session and all three did their job** — the question guard refused a malformed
question before the human ever saw it, and the privacy gate ran on every commit.

Checks of the same family, added today: a trigger figure that decides anything cannot be produced from one
run, and the export's byte cap, warned by `check` and refused by `release`.

**The pattern is established and it works.** Nothing in this section needs a decision.

## 2. Rules a tool should satisfy instead of checking — the real finding

Two rules broke repeatedly in this session, and **neither wants a hook, because a hook would only refuse
faster what the tool already knows how to get right.**

- **The manifest's measured cells.** Five times this session a commit was refused because a cell said a
  number the tools then recomputed differently: the hand-off's word count at four successive values, and
  the export's byte count once. Every one was a true statement that had gone stale within the same session,
  and every fix was transcribing a number the check had just printed.
- **The hand-off's word cap.** The *Where we are* section was trimmed eleven times across two rewrites to
  land under 500 words, each trim a guess at a count only the tool can produce, and each guess verified by
  running the whole gate again.

Both have the same shape: **the tool holds the number and makes the writer guess it.** The cost is not the
rule, it is the loop — a full gate run per guess, and in the manifest's case a refused commit per guess. The
fix is not enforcement. It is `--write` on the measurement: the tool that computes the cell writes the cell,
and the check becomes a check again rather than a quiz. The word cap wants the same: a trim that reports the
count as it goes, not a cap discovered by failing.

This is what separates them from section 1. A hook is right where the agent might *not want* to comply.
These two the agent wants to comply with and cannot, because compliance requires a number it does not have.

## 3. Rules that stay text, and are enforced by a reader

The rest are judgements, and no hook can hold them: that a missing fact becomes a question for the owner and
never a guess; that a recommendation changes only for a new fact and never for the human's mood; that a close
never skips a review nor merges work a review has not read; that a finding is reported as it falls and never
filtered. **These are the method's substance, and the experiment says the plainest thing about them: written
as an obligation a session may choose to honour, they are honoured at about one request in twelve.** What
raises that is not more insistence. Nothing here proposes otherwise, and nothing here is a hook candidate.

## What this selects

- **Nothing in section 1 needs a decision.** It is done and it held.
- **Section 2 is the work, and it is not what task 7 was written to do.** Task 7 asked which rules become
  hooks; the answer for the two rules that actually broke is that they become tool output. That is a
  smaller change than a hook and it removes a loop this session paid for sixteen times over.
- **Section 3 cannot be fixed by the lever this plan found**, and saying so is the honest end of the
  analysis rather than a gap in it.

The owner's gate on task 7 was *whether a rule that must hold every time moves out of a skill and into a
hook*. On this evidence the gate as put has no candidates: the rules worth moving already moved, and the
rules that broke want a different fix. The gate that remains is whether section 2's change is made.
