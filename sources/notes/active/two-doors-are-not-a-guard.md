---
slug: "two-doors-are-not-a-guard"
topic: "failure-behaviour"
claim: "A guard placed where its designer was thinking covers the uses that were enumerated, and a value that must not travel reaches the uses nobody enumerated; the remedy is a check over the source that finds every use of the protected name and requires the guard in its scope, not another guard."
confidence: "measured"
phases: ["plan", "review", "verify"]
check: "a test that searches the source for every use of the protected identifier and fails on one whose enclosing scope does not apply the guard; it must fail when a new use is added"
about:
  - {do: "Add a guard, a kill switch or a sanitiser for a value that must not travel", wrong_when: "the guard is placed at the uses the designer had in mind, and the value is also read by a builder, an interpolation or a logger nobody listed"}
  - {do: "Review a change that introduces a sentinel or placeholder standing for 'not usable'", wrong_when: "the sentinel is an ordinary value of its type, so every interpolation accepts it and nothing downstream can tell it apart"}
rests_on: "taint analysis, whose source and sink specifications are written by hand and are documented as incomplete; the Clang Static Analyzer's own taint checker lists the sinks it does not cover"
strength: "established for the mechanism, practice for the remedy"
our_evidence: "one change, counted: two guards, both correct and both tested, left four builders of one credentialed string unguarded; three independent reviews and the author all found it, none of them by reading the guards"
seen_in: ["web-service", "tooling"]
cues: ["sentinel", "placeholder", "redact", "sanitise", "f-string", "interpolation", "connection string", "kill switch"]
---

# Two doors are not a guard

## Why it works

A guard is a decision taken at a place. The value it protects is not confined to that place: it is an
ordinary value of an ordinary type, and every operation its type supports — concatenation, formatting,
interpolation into a template or a connection string, serialisation into a log — accepts it without
asking. So the guard covers the uses its author could name, and the value travels through the ones
nobody named. Adding a third guard moves the line by one place and leaves the property unproven.

What changes the outcome is enumerating the uses **mechanically** rather than by recall: a check that
reads the source, finds every occurrence of the protected name, and requires the guard in the enclosing
scope of each. That converts "the places we listed" into a property of the tree, and it fails the day a
new place appears, which is the day it is needed. The cost is one test; the benefit is the next sink.

A sentinel standing for *this is not usable* makes the failure worse rather than better. Being a plain
truthy value of the host type, it is accepted exactly where a missing value would have raised, so the
system proceeds with the literal sentinel instead of stopping. The behaviour the sentinel was introduced
to prevent is replaced by a quieter one.

## When it does NOT apply

- **The value is confined by its type, not by a guard.** Where it is wrapped in a type whose only way
  out is a method that applies the rule, the compiler is the enumeration and no search is needed.
- **One use, in one scope, that the test suite already covers.** A search costs more than it finds.
- **A real taint checker is in the build.** Then the enumeration already exists and is sounder than a
  text search; add the sink to its specification instead of writing a second mechanism beside it.
- **The protected name is spelled many ways.** A search over one identifier proves nothing where the
  value is also reached through aliases, dictionaries or reflection; there the check must be read as
  partial, and said to be partial, or it becomes the third guard it was meant to replace.

## What it costs

One test, and the discipline of naming the protected identifier in one place so the test can find it.
The search is a few milliseconds. The recurring cost is false alarms where a use is legitimate and must
be marked as such, which is the same cost every enumerating check carries.

## Where it came from

A change in one carrier, 2026-12-23: a design with two guards — the environment handed to a subprocess,
and the file written to disk — both correct and both tested, let a sentinel reach four separate builders
of a credentialed connection string. The system would have authenticated with the literal sentinel rather
than failing. The design's own documentation named the two guards as the whole design. Three independent
reviews ran over the change; all three found the gap, by different routes, and the author found it as
well, by asking who else reads the protected field. **None of the four found it by reading the guards**,
because the guards were correct: the gap was in what they did not reach.

A second occurrence in this repository, 2026-12-29, of the same shape with no sentinel in it: two copies
of the same hook were wired on one event, and which of them decided was settled in a third place — a
version comparison — that neither copy's author had enumerated. Bringing the two copies level silenced
a day of work in the newer one, and nothing reported it. Found by probing the real system, not by reading
either copy.

## Literature

This is taint tracking, and the established part is the mechanism: a value that must not reach certain
operations needs those operations specified, and the specification is written by hand. The literature's
own instruments say the hand-written part is where it leaks — the Clang Static Analyzer's taint checker
documents sinks it does not cover, including common string-handling functions absent from its default
configuration, and work on inferring source and sink specifications statistically, and more recently with
language models, exists precisely because hand-written lists are incomplete. Checking *placement* rather
than listing sinks is also practised: analysers verify that a guard dominates its sink in the control-flow
graph, within the same function, rather than trusting that one was written somewhere.

What we take: the incompleteness of a hand-written list is the normal state, not a defect of a particular
list, so a design that rests on one should say which uses it covers. Where we go further: in a codebase
with no taint checker in its build, the cheap form of the same idea is a test over the source that names
the protected identifier and requires the guard in scope — weaker than dataflow, and honest about being
a search rather than an analysis. Cited from a 2026 LLVM developers' meeting talk on the taint checker's
gaps and from an analyser implementing dominance-based guard checks; both were read, neither is
peer-reviewed, and the underlying taint-analysis literature was not read for this note.

## Evidence

Two occurrences in two repositories under one owner, of different kinds — one a service's credential
handling, one a tool's hook wiring — which makes the claim one about where guards are placed rather than
one about a stack. The count that matters is the four-to-zero in the first: four readers found the gap,
none of them by reading the guards. No measurement of how often the check fires once written, and none of
how many legitimate uses it would flag; both are unknown and would decide whether the cost holds.

Related here: [[kill-switch-reaches-every-path]] states the same remedy for a flag and is the note to read
first for one; this note is about the general case, where the thing that must reach every path is a value
rather than a switch. [[sanitised-value-must-replace-the-raw]] removes the need for the search by leaving
no raw value to find. [[a-text-rule-is-not-a-boundary]] is the failure one rung up: a rule that matches
spellings, where this is a guard that covers places.
