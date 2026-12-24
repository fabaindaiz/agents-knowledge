---
slug: "contract-checks-the-value-the-receiver-sees"
topic: "evolving-contracts"
claim: "A contract test asserting the fields a request carries can pass while the transport changes a value on the way. Assert the value as the receiver sees it, through the real client and a real server, for every field whose characters a client library may encode."
confidence: "reasoned"
phases: ["tests", "verify"]
check: "put a character the transport is allowed to encode — a plus, a space, a non-ASCII letter — in the field under test; the assertion is made on what the server received, and it fails if the client encodes it"
about:
  - {do: "Write a contract test for a request your code builds", wrong_when: "it asserts what was handed to the client library rather than what arrived, so an encoding the library applies is invisible"}
  - {do: "Send a name, path or identifier through a client library", wrong_when: "the receiver stores it as sent and the two ends disagree about whether it is encoded"}
rests_on: "RFC 7578 on multipart form-data field naming; the end-to-end argument in system design"
strength: "settled"
our_evidence: "one repository, one measured occurrence found by an end-to-end test after the contract test passed"
seen_in: ["web-service"]
boundary: "A field whose character set cannot differ from its encoded form, such as a lowercase hex identifier"
cues: ["multipart", "form-data", "filename=", "percent-encode", "quote(", "urlencode", "%2B", "%20", "Content-Disposition", "presigned", "upload", "assert_called_with", "mock client"]
---

# A contract test checks the value the receiver sees

## Why it works

A contract test usually asserts the request your code *constructed*: this field had this name, this body had these bytes. The client library then sends it, and a library is entitled to transform what it was handed — percent-encoding a file name in a multipart part, normalising a header, re-casing a token, re-ordering parameters. The assertion was made one layer above the transformation, so it passes, and the receiver stores something different from what anyone asserted.

The failure has an unpleasant shape:

- Both sides are individually defensible. The client encodes because a specification allows it; the receiver stores what it was sent because decoding what may not be encoded is its own hazard. Neither is a bug in isolation, and neither team's tests fail.
- The test that would catch it is the one nobody runs per-change. It needs the real client, a real server and the whole procedure, because the transformation lives between them. A mock of the client reproduces exactly the layer that is wrong.
- The damage is persistent and silent. The encoded form is stored, listed, linked. Later reads of the same name do not match, and the mismatch surfaces as a missing object rather than as an encoding error, which sends the investigation in the wrong direction.
- It is invisible until the data has the right character. Plain test values — `test.txt`, `abc` — pass through untouched, so the whole suite is green until a real name contains a plus, a space or an accent.

The remedy is cheap once stated: pick test values from the characters the transport is allowed to touch, and assert on the receiver's side of the wire.

## When it does NOT apply

- The field cannot change under encoding. A lowercase hex digest or a numeric id has no character a transport will touch, and asserting on the constructed request is equivalent.
- The receiver is yours and decodes explicitly. Where both ends are one codebase with one stated convention, the agreement can be checked once rather than per call — though the convention still has to be written down somewhere both ends read.
- A true unit test. Checking that your builder put the right value in the right field is a legitimate, smaller claim; the point is not to delete it but to not mistake it for a contract test.

## What it costs

A test value with an awkward character, and one test that runs the real client against a local server. The local server is the real cost where none exists yet; where an end-to-end test already runs, it is a changed fixture.

## Where it came from

One repository, one measured occurrence. A service uploaded files to a remote node through signed multipart URLs. The contract test asserted the form field and the bytes, with a plain file name, and passed. An end-to-end test that ran the whole update procedure through the real HTTP client against a local server failed at the staging check: the uploaded name had arrived percent-encoded, because the client's multipart builder encodes a file name by default, and the file server stored the name as sent — so `a+b.jar` was saved as `a%2Bb.jar` and every later read missed it.

Nothing in either component was wrong by its own specification, which is why only the end-to-end run could see it.

## Literature

RFC 7578 and its predecessors have changed position on how a multipart file name should be encoded, which is exactly why client libraries differ and why a default cannot be assumed. The general form is the end-to-end argument: a property that depends on the whole path cannot be established by checking the endpoints. Neither is new; the note exists because the *testing* consequence is usually drawn for reliability and not for a value's identity.

## Evidence

One repository, one occurrence, found by a test that existed but ran less often than the contract test. No second carrier yet, so the claim rests on one case plus the specification history that explains why client libraries disagree. Counted as a knowledge candidate, not a method one.
