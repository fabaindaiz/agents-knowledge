---
slug: "per-build-retrained-inputs-defeat-delta-updates"
topic: "measurement"
claim: "A component retrained on every build — a compression dictionary, a learned index, a generated ordering — makes successive artefacts share almost nothing at the byte level, so delta updates save nothing. Pin it across builds and retrain only when the content changes shape."
confidence: "measured"
phases: ["implement", "verify"]
check: "build the same input twice and diff the two artefacts with the differ the delivery path actually uses; a retrained component shows as a near-total rewrite of pages the input did not touch"
about:
  - {do: "Ship an artefact as a delta against the previous version", wrong_when: "something inside it is retrained or regenerated per build, so unchanged content lands at different bytes"}
  - {do: "Measure how well two builds delta against each other", wrong_when: "the differ is fixed-offset, which reports nothing where a rolling one would find the shared runs"}
rests_on: "Content-defined chunking and rolling-checksum differencing (the rsync algorithm)"
strength: "settled"
our_evidence: "one repository, measured on two real consecutive builds, with both differ kinds compared"
seen_in: ["data-pipeline"]
boundary: "An artefact delivered whole, where no delta path exists and the retraining buys real size"
cues: ["zstd dict", "train dictionary", "delta update", "bsdiff", "xdelta", "patch size", "rebuild artifact", "reproducible build", "page-level", "block alignment", "rolling checksum"]
---

# A per-build retrained input defeats delta updates

## Why it works

Delta delivery rests on an assumption nobody states: that unchanged content lands at the same bytes in the next build. Anything regenerated per build breaks it everywhere at once, not locally. A compression dictionary trained on this build's corpus differs from the last one; every page compressed against it differs; the delta is the whole artefact. The input that changed may have been one record.

Two things make this hard to see:

- The component looks like an optimisation, and it is one. A trained dictionary genuinely shrinks the artefact. The cost it imposes is not on the artefact's size but on the *difference between consecutive* artefacts, which is a quantity nobody measures unless they are already shipping deltas.
- The measurement depends on the differ, and the two kinds disagree wildly. A fixed-offset differ, comparing block *n* to block *n*, reports nothing useful the moment anything shifts alignment: it finds no savings at all and looks like proof that the artefacts share nothing. A rolling-checksum differ, which finds shared runs wherever they moved to, can find most of an artefact unchanged in the same pair. Measuring with the wrong one turns "we shifted the bytes" into "there is nothing to save".
- The decision is a trade, and it is a small one. Pinning the trained component costs some compression ratio, because it is now trained on older content; in the measured case that cost was a small percentage of payload size, against deltas that go from useless to most of the artefact. The retraining is then scheduled on a change of *shape* rather than on every build.

The general rule behind the specific case: for a delivery path that ships differences, every per-build regenerated input is a global change, and its cost belongs in the delta budget, not in the size budget.

## When it does NOT apply

- No delta path. Where the artefact is always delivered whole, the retraining is free and the size win is real.
- The content genuinely changed shape. Retraining is the right answer when the corpus has moved; the claim is about retraining on every build regardless.
- The artefact is small enough that the whole transfer is cheap, so the delta's size is not the constraint.
- A format whose framing already resists alignment shifts, where content-defined chunk boundaries follow the data rather than the offset.

## What it costs

Some compression ratio, measured rather than assumed — in the one measured case a small percentage of payload size. Operationally, a decision about when to retrain and a record of which build the pinned component came from, since a pinned artefact that nobody can rebuild is its own problem.

## Where it came from

One repository, measured on two real consecutive builds. A fixed-offset differ across the pair saved nothing, which read at first as evidence that the two artefacts shared nothing. A rolling-checksum differ over the same pair ranged from most of an artefact saved to almost nothing, varying by artefact — the spread itself being the clue that alignment, not content, was the variable. The cause was a compression dictionary retrained on each build. The decision was to pin it and retrain only when the content shifts.

The differ comparison is the transferable part: the first measurement would have supported the opposite conclusion.

## Literature

Rolling-checksum differencing (the rsync algorithm) and content-defined chunking exist precisely because fixed-offset comparison fails under insertion and shift; this is textbook. The reproducible-builds work makes the same point from the other end — that unintended per-build variation is pervasive and is found only by building twice and diffing. Neither says anything about a trained component as the source of that variation, which is what this note adds, together with the warning that the measurement tool decides the answer.

## Evidence

One repository, one measured pair of consecutive builds, two differ kinds compared on the same pair. The pinning cost is a single measurement of a small percentage of payload size, so it is an order of magnitude and not a rate. No second repository.
