---
slug: "a-text-rule-is-not-a-boundary"
topic: "adversarial-controls"
claim: "A rule that matches a command's text holds the usual spelling of that command, not the act: another form of the same act passes it. A rule meant as a boundary needs an enforcer that reads the act — a hook that parses the command, or the operating system — and is called held only once that enforcer is seen to refuse."
confidence: "reasoned"
phases: ["plan", "review", "verify"]
check: "write the rule's own act another way — a flag before the subcommand, an interpreter running it inline, a wrapper script, a different spelling of the target — and run it; the rule is held only if something still refuses"
about:
  - {do: "Write a permission rule, a deny list or a pattern that is meant to stop an action", wrong_when: "the pattern matches the spelling the author had in mind, and the act has other spellings the author did not enumerate"}
  - {do: "Record that a risk is covered, closed or mitigated by a rule", wrong_when: "no enforcer has been seen to refuse the act, so what is recorded is the author's intent and not the system's behaviour"}
rests_on: "the host's own permissions documentation, which states that text-matching permission rules are not a security boundary"
strength: "stated by the implementer of the mechanism, and matched by published bypasses of several comparable tools"
our_evidence: "one occurrence here, read rather than measured: a text deny was written and described as withholding the means, and the documentation read the same hour contradicted it"
seen_in: ["tooling"]
cues: ["permission", "deny", "allow list", "deny list", "matcher", "glob", "pattern", "hook", "sandbox", "PreToolUse", "command parsing", "shell", "wrapper", "boundary", "mitigated by policy"]
---

# A text rule is not a boundary

## Why it works

A text rule and the act it names are two different things. The rule holds a string; the act is whatever the
machine ends up doing. Between them sits every freedom the shell and the tool allow, and that space is far
larger than the author of the rule was thinking about when they wrote it.

The same act is reachable by many spellings, and a matcher has to enumerate them all to hold:

- **The flag moves.** A subcommand matched in one position is written with a global flag before it, or with
  the repository given by an option rather than by the working directory.
- **An interpreter carries it.** The command is handed to a language runtime as inline code, or to a shell
  as a string, and the text the rule reads no longer contains the act at all.
- **A wrapper carries it.** A script, an alias or a build target the rule says nothing about runs the act.
- **The target is spelled differently.** A path reached through a symbolic link, a remote named rather than
  spelled out, a refspec that denotes the same branch another way.
- **The command grows.** A long compound command, an unusual field separator, or an expansion the rule's
  own parser reads differently from the shell that will run it.

So a matcher is a **habit-shaper, not a boundary**: it catches the spelling a careful actor would type, which
is exactly the case that was never the risk. The thing that holds is an enforcer that reads the act: a hook
that parses the command before it runs and decides on what it means, or the operating system, which refuses
the write whatever name reached it.

The practical rule follows: every block should name its enforcer beside its rule. Then the gap between
*denied by text* and *held* is visible on the page, and a block is called held only once the enforcer has
been seen to refuse.

## When it does NOT apply

- **Where the rule is meant as a reminder and is recorded as one.** A matcher that exists to make the usual
  spelling pause for a confirmation is useful and cheap, and nothing here argues against it. The defect is
  only in calling it a boundary.
- **Where the actor is not adversarial and the cost of the other spellings is the point.** A rule that
  catches the easy path, with the hard paths left open on purpose, is a speed bump chosen deliberately.
- **Where the matcher is the enforcer.** Some mechanisms match on a parsed form rather than on raw text —
  a system call filter, a capability check inside the tool itself. Those are not text rules, and the
  question to ask of them is what parses the input, not what matches it.

## What it costs

An enforcer that parses every command costs time on every command, and it has to be kept correct: a parser
that reads a command differently from the shell that will run it has the same defect one level down. The
operating system's own refusal costs nothing at run time but has to be arranged in advance, and it is
coarser — it refuses a whole kind of write rather than one act.

The honest cost of the discipline, rather than of the mechanism, is a column: each block naming its
enforcer, and somebody keeping that column true.

## Where it came from

A session wrote a text deny for a push to one branch and described it, in its own records, as withholding
the means to do it. Read within the hour, the documentation of the mechanism it had used said plainly that
such rules are not a security boundary, and showed a different spelling of the same push passing one. The
rule had never been tested against a second spelling; what was recorded as a control was an intention.

## Literature

The mechanism's own documentation is the primary source, and it is unusually direct: the implementer states
that text-matching permission rules do not constitute a security boundary. Published bypasses of
command-parsing layers in several comparable agent tools — reaching a path through a symbolic link, hiding
an act inside a very long compound command, exploiting a field separator the parser and the shell read
differently — are the same shape arriving from outside.

The separation-of-duties strand in usable-security work points the same way for a different reason: the
party who writes the rule should not be the party the rule constrains, because the writer's model of the act
is the thing under test.

## Evidence

**Reasoned, not measured here.** One occurrence in this repository, read rather than constructed: no second
spelling was executed to see it pass, so what is established is that the rule was *believed* to hold and the
documentation says it does not. That is weaker than a demonstration and is recorded as such.

What would raise it: take each rule written as a boundary, write its act a second way, and run it. A rule
that refuses both is held; a rule that refuses one is a reminder; a rule that refuses neither is a note in a
file. That test has not been run here across the whole set.
