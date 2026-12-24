---
slug: "a-shared-vocabulary-hides-opposite-defaults"
topic: "identity-and-naming"
claim: "Two systems that name the same roles, routes or flags may resolve a missing entry in opposite directions, so a table read in one is not evidence about the other. Before reporting a defect in a system you have not read, find the line where its lookup resolves an absent key and read it."
confidence: "reasoned"
phases: ["review", "debug"]
check: "in each system, locate the lookup's fallback for an absent key and quote it; a claim about a missing entry's effect names that line, or it is a claim about the other system"
about:
  - {do: "Audit a second system whose configuration uses the same names as one you just read", wrong_when: "the convention just verified next door is carried over, and the absent-key direction is opposite"}
  - {do: "Report a missing row in a permission, routing or feature table as a hole", wrong_when: "the table's lookup denies by default, so the missing row is the closed state"}
rests_on: "The open-world and closed-world assumptions as distinct, system-chosen semantics"
strength: "settled"
our_evidence: "one episode: two sibling front-ends with the same role and route names and opposite absent-key resolution, each with a comment stating its own direction"
seen_in: ["interactive-client"]
boundary: "Systems that share the lookup implementation itself, not merely its vocabulary"
cues: ["get(role", "defaultdict", "|| true", "?? true", "fallback: allow", "return false", "missing route", "unknown role", "permission map", "feature flag default", "allowlist", "denylist"]
---

# A shared vocabulary hides opposite defaults

## Why it works

Shared names are strong evidence of a shared intention and no evidence at all about semantics. Two front-ends, two services, two deployment targets can list the same roles and the same route keys — because they are modelling the same world — and resolve *a key that is not in the table* in opposite directions, because that decision was taken separately, often in one line, often correctly for each.

The inference that fails is specific and feels safe: having read one table and understood how absence behaves there, a reader carries the understanding to the next table, whose rows are recognisably the same. The rows are the same. The missing-row behaviour is not a property of the rows.

The consequence is a finding that is exactly backwards. Where one system denies by default, a missing row is the *closed* state and adding it would open access; reported as a hole, it invites a change that creates the vulnerability the report claimed to find. Where the other allows by default, a missing row genuinely is a hole. The same observation, the same vocabulary, opposite meanings.

Two things make it worse than an ordinary mistake:

- The default is usually documented in place and nowhere else — a comment on the fallback line, meaningful only if read. Each system can be perfectly honest and the pair still misleading.
- The reader is at their most confident immediately after auditing the first system. Familiarity with the vocabulary is what produces the error.

The remedy is cheap and mechanical: before saying anything about an absent entry, quote the line that resolves it. A claim about a missing row that does not name that line is a claim about a different system.

## When it does NOT apply

- One lookup, shared. Where both systems call the same implementation, the semantics are shared too, and the note dissolves.
- A contract that fixes the direction across implementations, checked by a conformance test both must pass.
- A table with no fallback, where an absent key raises. The behaviour is then neither open nor closed but loud, which is its own design.
- A vocabulary too small or too specific to be mirrored elsewhere.

## What it costs

One lookup per system before asserting anything, and the discipline of quoting it in the finding. A conformance test, where the direction is meant to be the same, costs more and removes the problem.

## Where it came from

One episode. Two sibling front-ends listed the same role names and the same route keys. One returned true for a route with no row and the other returned false, each with a comment on its own fallback stating the direction. A reviewer who had just finished auditing the first reported a missing row in the second as an open hole reachable by an unprivileged role. It was the opposite: in that system the missing row was the denial, and adding it would have been the change that opened access.

The sequence is the mechanism. The audit of the first system is what made the claim about the second feel verified.

## Literature

The open-world and closed-world assumptions are long-standing and well described, and the security practice of defaulting to deny is standard. Neither body addresses the comparative case, where the error comes from carrying a correct understanding sideways. The addition here is procedural: the finding must quote the fallback line, because the vocabulary looks like shared semantics and is not.

## Evidence

One episode across two sibling systems in one repository, with the incorrect finding caught before it was acted on. One occurrence, so the rate is unknown; the mechanism is clear enough from the single case that the check costs a lookup.
