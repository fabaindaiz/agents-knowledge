---
slug: "a-parsed-value-is-never-the-truncated-one"
topic: "verification"
claim: "What is parsed is never the truncated form, and what is truncated is never parsed. A reduction made to fit a screen — a cut, a narrowed selection, a helper's formatting — is for a person to look at; code or a decision that reads it is deciding from the screen rather than from the system."
confidence: "measured"
phases: ["debug", "verify"]
check: "take the value the decision used and fetch it again unreduced, by the plainest path available; the two must be the same string, and where they differ the reduced one is never the input"
about:
  - {do: "Read a value out of a command's or a helper's output to act on it", wrong_when: "the output passed through a pager, a formatter, a width limit or a narrowed selection, so what is read is a rendering"}
  - {do: "Conclude a field is empty, null or missing from what you can see", wrong_when: "the display writes its own token for absence, so the formatting is mistaken for the data"}
rests_on: "The distinction between a value and its presentation; terminal pagers and formatters as lossy transforms"
strength: "settled"
our_evidence: "one repository, three incidents in a single day, one costing about twenty minutes of chasing"
seen_in: ["tooling"]
boundary: "A reduction that is itself the thing under test, such as asserting on exactly what a user will see"
cues: ["head -", "tail -", "| less", "cut -c", "truncate", "...", "[:200]", "pretty print", "--format", "jq -r", "console.log(obj)", "repr(", "display(", "summary="]
---

# A parsed value is never the truncated one

## Why it works

Output shown to a person is a rendering. It is shortened to a width, paginated, pretty-printed, elided with an ellipsis, given a placeholder for an empty value, ordered for reading. Every one of those is a lossy transform applied *after* the real value, and all of them are invisible in the result: the rendering is well-formed, plausible, and looks exactly like data.

So a decision taken from it is a decision taken about the screen:

- A status read from an already-shortened response is a status that may not be the one the system returned. The shortened form is valid; it is simply not complete, and nothing in it says so.
- An apparent `null`, `-` or blank may be the formatter's token for *nothing to show here*, not the field's value. Chasing it is chasing the display, and the hunt is long precisely because the system is behaving correctly the whole time.
- A narrowed selection — a filter that keeps the interesting lines — is a claim about what matters, made before the thing was understood. Code reading it inherits that claim as if it were the data.

The reverse direction fails too, and is worth stating because it is the half usually forgotten: a value produced for parsing should not be truncated for the reader's convenience on its way to the parser. One pipeline, two audiences, is the error in both directions.

The reason this is a note rather than an obvious caution is the failure's *shape*: it never errors. A truncated JSON object either fails to parse, which is loud and fine, or parses into something smaller and entirely valid, which is silent. The second is the common case for line-oriented output.

## When it does NOT apply

- The rendering is the subject. When the claim under test is about what a person will see, the reduced form is the correct input.
- The reduction is lossless and declared, such as a field projection the interface guarantees returns whole values.
- A human reading for orientation, not deciding. Looking at the first twenty lines to see roughly what is there is what the reduction is for.

## What it costs

One extra fetch by the plainest path, and the habit of not reusing a value that was produced for reading. In a shell, keeping the raw output in a file and reducing a copy of it.

## Where it came from

One repository, three incidents in a single day. A status was read from a response that a helper had already shortened, and on the strength of it a record was restored without ever having been seen whole. A field that appeared to be null was chased for about twenty minutes and turned out to be the helper's own formatting for an empty display. The third was a narrowed selection in a checking step, where the filter had already decided what counted and the check then reported on the filter.

Three in one day, in one codebase, from three different helpers, is why the claim is stated as a rule about the boundary rather than as advice about one tool.

## Literature

This is the model/view separation, which is uncontroversial, applied to a place it is usually not: the operator's own terminal. The practitioner form that exists is narrower — warnings against parsing the output of tools whose format is for humans — and tends to be framed as fragility. The framing here is correctness: the reduced form is not a fragile source of the value, it is not the value.

## Evidence

One repository, three distinct incidents in one day, one with a measured cost of about twenty minutes. No second repository. The count within a single day in a single codebase is what argues that the boundary is crossed by default rather than occasionally.
