---
slug: "batch-get-is-unordered"
topic: "data-correctness"
claim: "A batch read answers a set of keys, not a sequence: carry the key on every result and join by it, never by position, and do not assume the order of the fields inside one result either."
confidence: "reasoned"
phases: ["implement"]
check: "reverse the order of a test double's batch reply, and shuffle the field order of one returned record; every assertion that passed before passes again"
about:
  - {do: "Read several records at once and pair them with what you asked for", wrong_when: "the results are zipped with the requests by position, or a missing key silently shifts every later pair"}
  - {do: "Build a table, a frame or a row from the fields of a returned record", wrong_when: "column order is taken from iteration order rather than from a list written down"}
rests_on: "Set semantics in query languages: SQL results are unordered without ORDER BY"
strength: "settled"
our_evidence: "occurrences in two repositories of different kinds; no count"
seen_in: ["data-pipeline", "tooling"]
boundary: "An interface whose contract states the reply is positional and the same length as the request, and whose tests pin it"
cues: ["batch_get", "batchGet", "mget", "zip(", "multi_get", "in_bulk", "find({$in", "WHERE id IN", "results[i]", "for req, res in zip", "pipeline.execute", "columns=", "DataFrame(", "dict order"]
---

# A batch read is unordered

## Why it works

Asking for several records at once is asking a question about a *set*. Almost every interface that answers such a question — a key-value `mget`, a `WHERE id IN (...)`, a document store's `$in`, a remote batch endpoint — is free to answer in any order, and most of them do something reasonable but unstated: the order the shards replied, the order of a hash bucket, the order the cache was warm in. Nothing promises the order you asked in.

Pairing by position turns that freedom into a silent mis-assignment:

- **Nothing fails.** `zip(requests, results)` yields the right number of pairs. Every record is real, every field is populated, every type checks. The only thing wrong is *which* record went with which key, and no assertion written about shape can see it.
- **A missing key shifts everything after it.** Most batch interfaces simply omit what they did not find rather than returning a hole. One absent key does not produce one wrong pair; it produces one wrong pair and then every subsequent pair wrong by one. The failure's size has nothing to do with the cause's size.
- **The blast radius is the join, not the read.** The wrong pairing is written down — into a derived table, a cache, a rendered page, a bill — and from then on it is data, not a bug in flight. Reading the source again cannot tell you what was written with the wrong partner.
- **The same assumption appears one level down.** The *fields* of a single returned record are a mapping, not a sequence. Building a frame, a row or a CSV header from whatever order they arrive in gives an arbitrary column order that is stable in testing, because one implementation is consistent with itself, and changes under a library upgrade or a different serialiser. Write the column list down.

The fix costs almost nothing at the time: ask the interface for the key with each result, or build a map from key to record and look each one up. What makes it worth a note is that the cost of *not* doing it is paid much later, by someone who cannot reconstruct which rows were affected.

## When it does NOT apply

- The contract says positional, and a test pins it. Some interfaces do promise a reply of the same length and order as the request, including holes for what was not found. Where that is written down and exercised by a test that would fail if it changed, position is a legitimate join key.
- A single-key read. There is no pairing to get wrong.
- An ordered query. A result set that carries an explicit `ORDER BY`, or a cursor over a sorted index, is a sequence by construction, and position within it is meaningful — though position still does not tell you which *request* a row answers.
- A sequence that was never a set. A stream, a log tail or a paginated scan answers "what came next", not "what about these keys".

## What it costs

A key on each result, and a map instead of a `zip`: a line or two, and one more allocation. Where the interface cannot return the key, one lookup table built from the request. The test costs a reversed double.

## Where it came from

Two repositories of different kinds. In a data-analysis repository a test double that returned a batch reversed exposed a join by position that had been correct only because the real service happened to answer in order; the same repository later found the second form, where the fields of one returned record came back in no order and a frame built from it had arbitrary column order. In a document-processing repository a generator mapping rendered pages back to their source units paired them by position, while the source order and the render order differed; it now matches on an identifier carried through the render.

Both were found by changing an order nothing promised, not by reading the code.

## Literature

Set semantics are the established form of this: a relational result without `ORDER BY` is a multiset, and the standard does not define its order. The practitioner literature for key-value and document stores states the same for multi-key reads, usually in one line that is easy to pass over. Nothing here is a new claim; the note exists because the *consequence* — a silent mis-join that is written down — is not what the one line in the manual makes vivid.

## Evidence

Two repositories, two kinds (a data pipeline and a tooling repository), three distinct occurrences counting the field-order form. No count of how often it was avoided, so the rate is unknown; what is known is that in all three cases nothing failed at the time and the pairing was discovered by perturbing an order the interface never promised.
