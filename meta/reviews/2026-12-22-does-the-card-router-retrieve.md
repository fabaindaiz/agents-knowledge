# Does the card router retrieve, or does it just inject?

Measured 2026-12-22 over this machine's session transcripts of the last sixty days, read-only, after the owner
narrowed the question from "mechanised rules" to the thing they actually doubted: **methods that inject prompt text
by code**, and whether the knowledge cards work as a retriever at all.

## The method

The router fires on every prompt (`bundle.py lookup`, wired as a `UserPromptSubmit` hook). Each firing either
injects index rows naming cards, or declines. A card counts as **consulted** only when a later tool call in the
same session actually opened that card's file — not when its name merely reappears in the text.

## The numbers

| What | Count |
|---|---|
| Router firings in the window | about 700 |
| …that injected card rows | about 570 (82%) |
| …that declined | about 125 (18%) |
| Card citations injected into prompts | about 1,500 <!-- privacy-allow: agent: a rounded count of the router's own output over this repository's own cards, identifying nothing --> |
| Citations followed by the card actually being opened | **11** |
| Distinct cards that exist | 53 |
| Distinct cards ever cited | 42 |
| Distinct cards ever opened after being cited | 4 |

**The rate at which a cited card is opened is about 2%.** The ten most-cited cards account for roughly 70% of all
citations, and between them were opened **zero** times. The three most-cited account for about 40% of citations on
their own.

## What this does and does not show

**It does show** that the router's output is almost never followed to its source, and that its output is heavily
concentrated: a handful of cards are injected again and again across sessions in repositories of quite different
kinds. A retriever whose top results barely move with the query is behaving closer to a constant than to a search.
Eleven of the fifty-three cards were never cited at all.

**It does not show** that the injection has no effect. The injected row is not a pointer alone: it carries the
card's one-line claim and its *wrong when* clause, so an agent can act on the row without opening the file, and the
instruction to read the card may simply be redundant with what the row already said. Nothing here measures whether
behaviour changed.

**Known limits of the measurement.** A card opened by a subagent, or opened through a path spelled differently from
the one the row printed, would not be counted; the true rate is therefore at least 2% and plausibly somewhat
higher. Sixty days, one machine, a few dozen real sessions.

## The live case, recorded because it is the clearest one

In the session that ran this measurement, the router fired five times on this repository. It declined three times,
on requests it had the vocabulary for. Twice it injected rows, and both were off-topic: a request to research
agent memory formats drew cards about parsing untrusted archives, about copying an instruction from another
repository, and about rewriting pushed commits. None was read, and none applied.

## What follows

Three readings are open, and the measurement does not settle between them:

1. **The row is the product, and the card is the archive.** If the injected line already carries the claim and its
   exception, a 2% open rate is the system working as designed, and the instruction "read the card before acting"
   is the part that is wrong.
2. **The matcher is the problem.** Concentration this high, and declines on in-vocabulary requests, point at the
   matching rather than at the cards. That is testable: a held-out set of real requests, each with the card a
   person says applies, scored against what the router returns.
3. **Injection on every prompt is the problem.** Something injected unconditionally gets read as furniture. A
   router that fired a tenth as often, only where it was confident, might be read when it did.

Nothing is changed by this document. The next step, if the owner wants one, is reading 2: build the held-out set
from real requests and score the router against it, which is the only one of the three that produces a number.
