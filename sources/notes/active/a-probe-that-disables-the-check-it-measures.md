---
slug: "a-probe-that-disables-the-check-it-measures"
topic: "measurement"
claim: "A probe that is invoked differently from the real caller measures the invocation, not the system; the usual form is passing the flag that skips the very branch under test, and it returns a confident answer about nothing."
confidence: "measured"
phases: ["verify", "review", "debug"]
check: "name the branch the measurement must reach, then show it was reached — a line it logs, a counter, a deliberate failure injected into it; a probe that cannot show this is reported as not run"
about:
  - {do: "Probe a guard, a hook, a gate or a feature flag to see what it decides", wrong_when: "the probe passes the flag, the force option or the test mode that exists precisely to get past the thing being measured"}
  - {do: "Call a function directly to find out how the system behaves", wrong_when: "the real caller passes different arguments, in a different order, or through a wrapper that the direct call skips"}
  - {do: "Read two probes that agree and conclude the answer is corroborated", wrong_when: "both were built from the same wrong idea of how the thing is called, so they agree about the mistake"}
rests_on: "the manipulation check and treatment fidelity in experimental design: before reading an effect, show the treatment was actually applied; construct validity for the wider claim (Cronbach & Meehl, 1955)"
strength: "established as a practice in experimental design; named here from secondary sources, their primaries unread"
our_evidence: "one session, four probes wrong rather than the thing probed; a second session where a probe answered for a different copy of the code than the one being changed"
seen_in: ["tooling"]
cues: ["probe", "--force", "--no-verify", "skip", "bypass", "test mode", "it should have refused", "it says pass", "corroborated", "both agree"]
---

# A probe that disables the check it measures

## Why it works

A measurement is only about the system to the extent that the system was actually exercised. A flag that
forces code past a gate exists exactly so the gate does not run; handing it to a probe guarantees the one
outcome that cannot answer the question. The same hole has quieter shapes: arguments in an order the real
caller never uses, so a comparison can never match; a direct call that skips the wrapper that does the
work; an environment the caller never has. In every case the probe is well formed, runs, and prints a
result, so nothing about its output says it measured the wrong thing.

Two probes built on the same wrong idea agree, and agreement reads as corroboration. That is the trap
that makes this expensive rather than merely wrong: the second probe was supposed to be the check on the
first, and instead it doubled the error's apparent weight.

The cure is cheap and mechanical: before trusting the number, **name the branch the measurement had to
reach, and show it was reached.** A line that branch logs, a counter it increments, or a failure
deliberately injected into it and seen to come back — any of the three turns "the probe ran" into "the
probe arrived". Then compare the invocation with the real caller's, argument by argument, and remove
anything the caller would not pass.

## When it does NOT apply

- **The flag is what production passes.** Then the forced path *is* the system, and probing it is right;
  what is owed is a second probe of the unforced path, not a correction of this one.
- **The measurement is of the probe's own machinery** — a harness being debugged, a fixture being built.
  There the invocation is the subject.
- **The branch is unreachable without the flag in any environment you have.** Then the honest report is
  that the measurement is owed, naming what it needs; a forced run reported as a measurement is worse
  than no run, because it will be cited.

## What it costs

One extra step per probe, and the willingness to report a probe as not run. The step is small — usually
a log line already present, or one injected failure — and it is the only thing that distinguishes a
measurement from a confident sentence.

## Where it came from

One session in this bundle's home, 2026-12-23: a hook was probed with the flag that bypasses its yield
condition, and separately with the function's arguments in the wrong order, so the match it was testing
could never succeed. Both errors pointed the same way, which made the wrong answer look corroborated.
An isolated reviewer running the same code without the flag got the opposite result. **Four probes in
that session were wrong rather than the thing they probed.**

A second occurrence, 2026-12-29, with no flag in it at all: a hook was probed through its command-line
form to see what it would decide, and the probe answered for a copy of the tool that was not the one
being changed, because a second installed copy claimed the event first. The probe's output — a clean
pass on a command that should have been refused — was correct about the system and useless about the
change. It was caught only because the result was absurd on its face.

## Literature

Experimental design has this as the **manipulation check**: before reading an effect, demonstrate that
the treatment was actually applied to the subjects, and report the demonstration rather than assume it.
*Treatment fidelity* names the same obligation for an intervention delivered as specified. The wider
frame is construct validity (Cronbach & Meehl, 1955): whether the thing measured is the thing claimed;
reviews of software benchmarks report that construct validity is where most of them are weak, and recent
work on agentic coding benchmarks names "construct underrepresentation" — the evaluated tasks not
covering the intended construct — as the usual failure, with the harness alone able to move an
end-to-end score as much as a model generation does.

What we take: the obligation to show the treatment landed, moved from subjects to code paths. Where we
go further: in software the "treatment" is a branch, so the demonstration can be mechanical — a log
line, a counter, an injected failure — rather than a survey item. **Named from secondary sources read
for this note; the primaries behind the manipulation check and behind Cronbach & Meehl were not read,
and nothing was found stating this rule for code probes specifically.**

## Evidence

Two sessions, one repository, one kind of system — tooling — so the generality rests on the mechanism
rather than on a spread. The count that carries it is the four-to-zero: four probes in one session wrong,
against zero cases of the probed thing being wrong. No measurement of how often a named-branch check
would have caught it before the fact, since it was not in place either time.

Related here: [[a-workaround-that-writes-the-subject-destroys-the-measurement]] is the sibling failure —
there the probe *writes* the subject, here it *misses* it; read that one on a live system and this one
when the subject is a check, a guard or a flag. [[detect-by-observation-not-build-flag]] is the same
suspicion of flags, one layer down. [[a-check-must-be-seen-to-fail]] is this rule's positive form for
tests: a check nobody saw fail is a probe nobody saw arrive.
