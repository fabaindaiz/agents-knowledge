---
slug: "a-relayed-closed-enum-turns-an-unknown-value-into-a-refusal"
topic: "evolving-contracts"
claim: "Typing a field another service owns as a closed vocabulary turns every value that service adds later into a refusal here. Carry a relayed value verbatim with the flag as received, log it when unrecognised, and refuse only when the meaning is yours to decide."
confidence: "reasoned"
phases: ["implement", "review"]
check: "send a value of that field the code has never seen; the relay passes it through with the accompanying flag unchanged, logs it as unrecognised, and does not fail — and the consumer's behaviour on it is stated, not inferred"
about:
  - {do: "Model a field whose values another service defines", wrong_when: "it is typed as a closed set here, so a value added there becomes a parse failure or a rejection"}
  - {do: "Decide what a consumer does when verification could not be completed", wrong_when: "\"could not verify\" is read as permission to proceed, so the refusal fails open"}
rests_on: "Postel's robustness principle and its documented hazards; the must-ignore-unknown rule in extensible wire formats"
strength: "settled"
our_evidence: "one episode seen across two repositories of one owner, counted as one occurrence and its copy"
seen_in: ["web-service"]
boundary: "A vocabulary this service owns and defines, where an unknown value really is a defect"
cues: ["Enum(", "Literal[", "match reason:", "case _: raise", "unknown value", "ValueError", "strict=True", "oneof", "sealed class", "when(else -> throw", "relay", "passthrough"]
---

# A relayed closed vocabulary turns an unknown value into a refusal

## Why it works

A field whose values are defined by another service is that service's vocabulary, on that service's release schedule. Typing it as a closed set here says something stronger than intended: *these are all the values that will ever exist*. The other service adds one — which is a normal, backward-compatible thing to do — and this code fails. Nothing was broken on either side: one side extended a vocabulary it owns, the other asserted a completeness it was never in a position to assert.

The second half is what makes it dangerous rather than merely brittle. The refusal has a consumer, and the consumer's reading of it is usually not specified:

- Where the consumer treats "could not verify" as a hard no, the failure is a loud outage on values that are perfectly legitimate.
- Where the consumer treats it as permission to proceed, the refusal **fails open**: the relay could not interpret a reason it had never seen, and the decision defaults to allowing the thing the reason might have forbidden.

The second is the worst of both: the service is strict enough to break on new values and permissive enough that breaking grants permission. Neither property was chosen; they are the interaction of a strict type here and an unstated default there.

The remedy is a division of ownership rather than a looser type. A value this service does not define is carried verbatim, together with whatever flag accompanied it, and logged when unrecognised so the vocabulary's growth is observable. A refusal is issued only where the meaning is genuinely this service's to decide — and where an unrecognised value does reach a decision, that decision is written down rather than inherited from whichever branch happens to be the fallback.

## When it does NOT apply

- The vocabulary is yours. Where this service defines the values, an unknown one is a defect and should refuse loudly.
- A security boundary where an unrecognised value must be denied by policy. Then the closed set is the point, and the design is to deny — explicitly, not as a side effect of a parse failure.
- A contract that promises the set is closed and versioned, so a new value arrives only with a new version you adopt deliberately.
- Where the relayed value is never read downstream, in which case carrying it is all there is to do.

## What it costs

A looser type on the relayed field, a log line on the unrecognised path, and one explicit decision about the consumer's behaviour when the value is unknown — which is the part that was free only because nobody had made it.

## Where it came from

One episode, seen across two repositories of one owner, so it counts as one occurrence and its copy rather than two. A relay of a spending decision typed the owning service's reason as a closed set. That service deploys on its own schedule, and the first version of the relay refused an unknown reason — which meant a screen would have offered a top-up on a transaction that the unknown reason may have been refusing. The strictness here and the default there combined into the fail-open case.

## Literature

Two established bodies apply and point in opposite directions, which is why the rule has to name who owns the field rather than choosing one of them. Postel's robustness principle argues for accepting what you do not fully understand, and the documented critiques of it argue that this accumulates ambiguity and divergent implementations. The must-ignore-unknown rule of extensible wire formats is the narrower, sounder version: unknown *fields* are carried, not interpreted. Extending it to unknown *values of a field another party owns* is the step this note takes, with the added requirement that the consumer's behaviour on the unknown be stated rather than defaulted.

## Evidence

One occurrence and its copy across two repositories of one owner, on a live integration with an independently deployed service. No second independent occurrence, so the frequency is unknown; the fail-open interaction was identified before it reached users, by reading the consumer's handling of the refusal rather than by an incident.
