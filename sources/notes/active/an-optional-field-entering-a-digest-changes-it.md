---
slug: "an-optional-field-entering-a-digest-changes-it"
topic: "data-correctness"
claim: "A field added to the input of a digest must be absent from it when it is empty, and ordered when it is a set. Otherwise every record stored before the field existed reads as stale on the first deploy, and an unordered set gives a different digest on every process restart."
confidence: "measured"
phases: ["implement", "tests"]
check: "digest a request without the new field and the same request with it empty — the two must be equal; digest a request with a multi-element set twice in separate processes, and the two must be equal"
about:
  - {do: "Add an optional field to a structure whose digest decides cache validity", wrong_when: "the empty value is serialised, so every previously stored digest changes at once"}
  - {do: "Put a set, map or any unordered collection into a hashed representation", wrong_when: "iteration order comes from the process's hash seed, so the digest differs between restarts"}
rests_on: "Canonical serialisation for hashing (JCS, canonical CBOR); hash-order randomisation as a documented language default"
strength: "settled"
our_evidence: "one repository, one change adding two optional set-valued fields, caught before deploy"
seen_in: ["web-service"]
boundary: "A digest whose purpose is to change whenever the schema changes — a version stamp rather than a content key"
cues: ["hashlib", "sha256(json.dumps", "cache_key", "digest(", "etag", "fingerprint", "sort_keys", "set(", "frozenset", "PYTHONHASHSEED", "canonical", "stale"]
---

# An optional field entering a digest changes it

## Why it works

A digest over a request or a record is a promise: the same inputs give the same bytes, for ever. Adding a field to what the digest covers breaks that promise for everything stored before the field existed — and the breakage is total, immediate and silent, because a digest that differs means *stale*, which is a legitimate state the system handles smoothly. Nothing errors. Everything is simply recomputed, at once, on the first deploy.

Two distinct mistakes produce it, and they need different fixes:

- The empty value is serialised. A new optional field dumped as an empty list, an empty map or a null is still bytes in the input, so the digest of an old request computed under the new code differs from the one stored. The fix is that absence and emptiness must hash alike: a field with no content is omitted from the digest's input entirely. This also keeps the digest stable in the other direction — a client that starts sending an explicit empty value does not invalidate anything.
- A set is serialised in iteration order. For unordered collections that order may come from the process's hash seed, which several languages randomise per process by default. The digest is then stable *within* one process and different after every restart, which is the worst version: it passes every test run in one process, and in production each instance disagrees with every other and with itself after a deploy.

Both are invisible at the time the field is added, because the field is a small, obviously-correct addition, and the digest code is somewhere else. The cost lands on a cache, a de-duplication table or a staleness check — all of which degrade rather than fail.

## When it does NOT apply

- The digest is meant to change with the schema. Where it is a version stamp, invalidating everything on a schema change is the behaviour, not the bug.
- The structure is already serialised canonically, with sorted keys, omitted empties and ordered collections, and the new field inherits that treatment.
- Nothing is stored against the digest, so there is no past to invalidate.
- A full recomputation is cheap and the cache is small, which makes the first mistake affordable — though the second, the unstable set, is never affordable.

## What it costs

A canonical form for the digest's input — omit empty, sort keys, order collections — and two tests: one asserting that absent and empty hash alike, one asserting that a set hashes equally in two separate processes. The second has to run in two processes to mean anything.

## Where it came from

One repository, one change. Two optional set-valued fields — a set of enabled options and a set of marked items — were added to the request whose digest distinguishes a stored result from a stale one. Both were serialised as they were: the empty lists included, and the sets unsorted. Either alone would have been enough. Together, every stored result would have read as stale on the first deploy, and the digest would then have differed again after each restart.

It was caught before deploy by asking what the digest of an existing stored request would be under the new code — which is the check, and which is not a test anyone writes by habit.

## Literature

Canonical serialisation for hashing is a solved and specified problem: JSON Canonicalization and canonical CBOR exist precisely because "serialise and hash" is underdetermined. Hash-order randomisation is a documented default in several languages, introduced as a denial-of-service mitigation. Both are known; what this note joins them to is the *schema-evolution* moment, where an optional field is added by someone who is not thinking about the digest at all, and where the empty case and the unordered case arrive together.

## Evidence

One repository, one change with both faults, caught before deploy by computing an old request's digest under the new code. No second repository, and no measurement of impact, because the impact was avoided — the counterfactual is a full cache invalidation plus per-restart instability.
