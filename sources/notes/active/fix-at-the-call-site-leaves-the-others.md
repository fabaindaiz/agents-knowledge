---
slug: "fix-at-the-call-site-leaves-the-others"
topic: "evolving-contracts"
claim: "A defect worked around where it was noticed stays at every other call site of the same interface. Fix the contract so no caller can get it wrong, or count the sites and say which ones are still exposed."
confidence: "reasoned"
phases: ["implement", "review"]
check: "grep the interface's name across the repository and count the call sites; the fix either removed the hazard for all of them or the report names the ones left exposed, with their count"
about:
  - {do: "Work around a surprising value an interface returns", wrong_when: "the correction lives at the caller, so every other caller of the same interface keeps the defect"}
  - {do: "Close a defect report after one reproduction is fixed", wrong_when: "the reproduction was one call site of many and the count was never taken"}
rests_on: "Design by contract: an invariant belongs to the supplier, not to each client"
strength: "settled"
our_evidence: "occurrences in two repositories of different kinds; one with about fifteen call sites, one with tens"
seen_in: ["web-service", "data-pipeline"]
boundary: "An interface with exactly one caller, or one whose other callers are known to want the raw value"
cues: ["normalize(", "workaround", "// fix for", "coerce", "as_utc", "tz-naive", "str(", "wrapper around", "patch the response", "if backend ==", "defensive copy"]
---

# A fix at the call site leaves the others

## Why it works

An interface that returns something surprising — a timestamp without its zone, two storage backends that disagree, a value that is sometimes a string and sometimes a number — presents the same hazard to every caller. The first caller to be burned writes a correction next to its own call, the symptom goes away, and the report is closed. Every other call site still has the original defect, unchanged and now less likely to be found, because the known instance is marked fixed.

What makes this worth a note rather than an obvious observation:

- The correction at the call site is *locally correct*. Reviewing it in a diff shows a sensible normalisation beside a sensible call. Nothing in the change indicates how many other places need it; the diff cannot show what is not in it.
- The remaining sites fail later and look unrelated. They are different features, different authors, different symptoms. Nobody connects them to the closed report, so the same root cause is rediscovered several times, each time fixed locally again.
- The count is almost never taken, and it is the whole decision. Fifteen call sites is a contract fix; one is a call-site fix. Both are fine, and choosing between them without the number is how the fifteen-site case gets the one-site treatment.
- A per-caller correction drifts. Each site's version of the normalisation is written from its own understanding, so after a few of them the corrections themselves disagree, and now there are two defects: the original and the divergence between workarounds.

The remedy is not always to fix the supplier — sometimes you cannot. It is to make the choice explicitly: fix the contract so no caller can get it wrong, or count the exposed sites and say so in the report, which turns an invisible backlog into a visible one.

## When it does NOT apply

- One caller. There is no other site to leave behind, and the distinction is academic until a second appears.
- The other callers want the raw value. Where the surprising value is correct for some uses, normalising it in the supplier breaks them; the fix is then a second, named operation, not a change to the first.
- You do not own the supplier and cannot wrap it. Then the call-site fix is the only option, and the count is the deliverable: a wrapper that every caller is migrated to, or a report that names what remains.
- The hazard is already impossible to express. Where the type system or the schema prevents the wrong value, later callers cannot reproduce the defect.

## What it costs

A grep and a count, usually minutes. The contract fix costs whatever the supplier costs to change plus the migration of existing callers, and it is the expensive option precisely when there are many sites — which is also when it is the right one.

## Where it came from

Two repositories of different kinds. In an edge service, a decision resolved a divergence between two storage backends at one of about fifteen call sites of the same interface; the others stayed exposed until the interface itself was fixed, days later. In another repository, a document store returns timestamps without their zone and a normaliser is called at tens of read sites; several were found missing it, one at a time, over weeks.

In both, the first fix was correct where it was and the count was taken only after the second or third recurrence.

## Literature

This is the client/supplier split of design by contract: an invariant the supplier guarantees is checked once, while an invariant each client must remember is checked as many times as there are clients, and forgotten at least once. The practitioner form is the "shotgun surgery" smell, which names the shape but frames it as a maintenance cost rather than as a correctness one. The addition here is the operational rule: take the count, and if you do not fix the contract, publish the exposed number.

## Evidence

Two repositories, two kinds. One with about fifteen call sites, one with tens. No measurement of how long the remaining sites stayed exposed in the second case, because they were found one at a time; in the first, the gap between the local fix and the contract fix was days.
