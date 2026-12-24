---
slug: "a-retry-loop-needs-a-ceiling-and-a-dead-letter"
topic: "failure-behaviour"
claim: "A queue that retries everything it has not classified as permanent has no ceiling. Two policies are needed and they are different: a classification deciding what is worth retrying at all, and a ceiling that ends the attempts and moves the item somewhere a person can see."
confidence: "reasoned"
phases: ["implement", "review"]
check: "feed the consumer a permanent rejection the producer does not label as permanent; the item must stop being attempted and appear in the dead-letter destination, not merely keep a rising counter"
about:
  - {do: "Retry a failed message, job or request", wrong_when: "there is no maximum, so an item that can never succeed is attempted for ever and the counter is the only record"}
  - {do: "Translate another service's rejection into your own status", wrong_when: "a permanent refusal becomes a generic server error, which every consumer downstream reads as retryable"}
rests_on: "Dead-letter queues in message-broker design; the distinction between retriable and terminal errors in RPC status codes"
strength: "settled"
our_evidence: "one repository, three distinct unbounded loops named in one session, with a field measurement on one record"
seen_in: ["web-service"]
boundary: "A loop whose work is free, bounded by an external clock, and whose failure has no consumer — a poll that is the system's own heartbeat"
cues: ["max_attempts", "retry_count", "requeue", "nack", "dead letter", "DLQ", "visibility timeout", "backoff", "while True", "500 on validation", "raise HTTPException(500", "attempt += 1"]
---

# A retry loop needs a ceiling and a dead letter

## Why it works

Retry policies are usually written as *backoff*: how long to wait before the next attempt. Backoff answers the wrong question. It spaces the attempts; it does not end them. An item that can never succeed under any schedule is attempted for ever, politely.

Two separate decisions are needed, and conflating them is what produces the unbounded loop:

- The classification. Which failures are worth retrying at all? A transient one — a timeout, a lock, a dependency restarting — is worth another attempt. A permanent one — a malformed payload, a reference to something that does not exist, a rejection on content — is not, and retrying it burns capacity while the item will never move. Classification is the policy that decides *whether*.
- The ceiling. Even transient failures need an end: a dependency can be down longer than the item is useful. A ceiling is the policy that decides *when to stop*, independent of what the failure was, and its other half is a destination — a dead-letter queue, a table, anything a person actually looks at. A ceiling with no destination is deletion, and deletion looks exactly like success.

The failure mode that creates these loops is specific and worth naming: **a permanent rejection that does not announce itself as permanent looks transient.** When a service translates another service's content refusal into a generic server error, every consumer downstream is correct to retry it — the status says the server had a problem, and that is retryable. The classification is right, the input to it is wrong, and the loop that results is nobody's bug in particular.

What makes this costly rather than merely untidy: the attempt counter rises and nothing reads it. A loop like this is invisible in metrics that count *failures* rather than *items that have exceeded a sensible number of attempts*, which is the quantity nobody graphs until the first incident.

## When it does NOT apply

- The work is free and self-limiting. A poll that is the system's own heartbeat has no item to abandon and no consumer to mislead.
- The item has no expiry and the dependency is certainly coming back, as with a local write that must eventually land. Even there, the ceiling is usually a visibility rather than a correctness mechanism.
- A human is already watching, as in an interactive retry a person is choosing to press.
- The queue is the dead letter. Something has to be last.

## What it costs

A maximum and a destination, and the discipline of mapping other services' refusals to statuses that mean what they say. The real cost is the second one, because it means reading each dependency's failure vocabulary rather than wrapping everything as a server error.

## Where it came from

One repository. Three distinct unbounded loops were identified in a single session's close: a notice retried for ever; an evidence request repeated every half minute with no end; and a rejected upload turned into a server error, which the consumer then correctly retried, since that is what a server error means. A measurement on one record in the field showed the shape clearly — hundreds of attempts on an item that could never succeed.

Three loops of different kinds in one codebase in one session is the part that generalises: this is not a bug that appears once, it is a default that was never decided.

## Literature

Dead-letter queues are standard in message-broker design, and the retriable/terminal split is explicit in mature RPC status vocabularies. The established material covers the mechanism thoroughly. What it does not emphasise, and what the occurrences here turn on, is that the classification's *input* is usually another system's status, so a service that maps content refusals onto generic server errors silently converts a terminal failure into a retriable one for everyone downstream. See also `retry-over-irreversible-effect`, which is the other half: this note is about whether the loop terminates, that one about whether repeating the work is safe.

## Evidence

One repository, three distinct loops, one field measurement showing hundreds of attempts on a single unsucceedable item. No second repository, so the rate is unknown; the mechanism is standard and the occurrence count is what argues it is a default rather than an accident.
