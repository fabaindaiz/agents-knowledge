---
slug: "review-copy-in-its-rendered-company"
topic: "verification"
claim: "User-facing text is read together with whatever is on screen beside it, so review it as rendered combinations rather than one string at a time: a table of every line with its meaning and the contexts it can appear in, read in each language shipped."
confidence: "measured"
phases: ["review", "verify"]
check: "take the table of lines and contexts and read each line beside every state and label it can appear with, in each language; a pair that says together what neither says alone is a finding"
about:
  - {do: "Review or translate the text a product shows", wrong_when: "strings are reviewed in a list or a resource file, where each is correct and no pair is ever seen"}
  - {do: "Add a line to an existing screen, dialog or notification", wrong_when: "the new line is written against the mock-up's state and not against every state the screen can be in"}
rests_on: "Gricean implicature: adjacent utterances are read as related, and the relation is inferred"
strength: "settled"
our_evidence: "one repository, one full review: about fifteen collisions found by the table after two were found by a person using the product"
seen_in: ["mobile-app"]
boundary: "A single line that can never be rendered beside another piece of product text, such as a full-screen fatal error"
cues: ["strings.xml", "Localizable", "i18n", "en.json", "copy review", "empty state", "error message", "toast", "snackbar", "placeholder", "tooltip", "label +", "translation"]
---

# Review copy in its rendered company

## Why it works

People do not read interface text as a list. They read what is on the screen, at once, and infer a relation between the parts. A reviewer working through a resource file reads each string alone, in file order, with no state and no neighbours — which is the one arrangement in which no collision can be seen.

Two lines, each correct, can say a third thing together. The mechanism is ordinary conversational inference: adjacent statements are assumed to be related, and the reader supplies the relation. An empty state beside a promotional label, a progress line beside an error, a time-of-day greeting beside a notification about a failure — none of these is wrong in a file, and the combination can be unintentionally comic, alarming or insulting.

Three things follow:

- The collisions are combinatorial, so sampling does not find them. They live in pairs, and pairs are where the count explodes; reviewing every string twice as carefully finds none of them.
- They are found by users, not by reviewers. The reviewer sees the list; the user sees the screen. That is why the first report usually arrives from someone using the product rather than from the review that just passed.
- Translation multiplies them. A pair that is innocuous in one language can collide in another, because the inference depends on the words actually chosen, and a translator works from the same list the reviewer did.

The tool that works is a table: every line, what it means, and the contexts, states and labels it can appear with. It is a dull artefact and it is what turns a combinatorial problem into a readable one.

## When it does NOT apply

- A line that is alone by construction. A full-screen fatal error that replaces everything has no company.
- Text nobody reads as prose, such as a dense table of values where the reader is scanning for a number.
- Before there are states. Early, when a screen has one state and one language, the list and the render are the same thing; the cost arrives with the second state.
- A product with no text worth reading together, which is rarer than it sounds and should be checked rather than assumed.

## What it costs

Building the table once, then keeping it: a line added without its row is a line that will be reviewed alone again. The reading itself is slower than a pass over a resource file, because it is a pass over combinations.

## Where it came from

One repository, an application with an on-device test suite, in three steps. First a person using the product reported that two texts, each fine alone, read together with an unintended and unwelcome meaning. Later, another line appeared in a context where it made no sense, and the same person asked for the table. A full in-context review using the table then found about fifteen collisions — among them a line about one time of day shown in another.

The sequence matters more than the number: two were found by use, and fifteen by the table, after the list-based review had already passed.

## Literature

The underlying mechanism is standard pragmatics — Grice's maxim of relation, where a hearer assumes an utterance is relevant to what precedes it and constructs the relation if none is given. The localisation industry's practice of supplying context with each string, and the fact that this is the most common complaint translators make, is the applied form. Neither says anything about *reviewing in combinations*, which is the part this note adds.

## Evidence

One repository. About fifteen collisions found in one table-driven review, against two found in use beforehand and none found by the preceding list-based review. One repository is one occurrence: the claim is held as a knowledge candidate on its measurement, and a second repository would strengthen the rate, not the mechanism. See also `sweep-the-rendered-extremes`, which makes the parallel claim for layout rather than meaning.
