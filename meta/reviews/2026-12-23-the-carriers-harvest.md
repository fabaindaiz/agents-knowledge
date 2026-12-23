# The carriers' harvest — what twenty-four repositories offered, and what the gather itself found

**In one paragraph.** A harvest was run over every carrier this machine holds: twenty-four were read, one
could not be. They offer 185 proposals, of which 114 were already taken in at an earlier release and are
waiting in their own repositories for a prune that has never run, and **71 are new**. Of the 71, 43 are
further occurrences of 31 ideas the home already holds, and 28 are 25 ideas it has never seen. Nothing was
written into the queue: an intake belongs to a release, and the release is the owner's word. What the run
found besides the proposals is worth more than most of them: a shipped tool that reports zero in silence,
two ideas whose content the home shipped without recording that it had, and a structural reason why half
of a 333-row queue cannot move.

## What ran

`release.py gather --out <a directory outside the repository>`, read-only, over the twenty-five paths this
machine's local manifest lists. It reads each carrier's `.agents/`, compares its proposals against
`meta/tracking/received.md`, and reports what no harvest has read yet. The verdicts below were assigned by
reading each new proposal and resolving its target slug against the notes, the queue and the history.

## The funnel

| Stage | Count |
|---|---|
| Carriers listed on this machine | 25 |
| Carriers read | 24 |
| Carriers that could not be read (no bundle on disk) | 1 |
| Proposals held across the carriers read | 185 |
| Already received at an earlier release, awaiting the carrier's own prune | 114 |
| **New to the home** | **71** |
| New proposals that are a further occurrence of an idea already held | 43 (31 ideas) |
| New proposals that are an idea the home has never seen | 28 (25 ideas) |
| Carriers offering anything new | a quarter of those read |
| Privacy warnings the gather raised over what is offered | 0 |

A quarter of the carriers read account for every new proposal. Eighteen offered nothing this time, and
thirteen of those still hold proposals the home took in at an earlier release: the prune is the step that
has not run.

## The verdicts

**A further occurrence of an idea already held — 31 ideas, 43 proposals.** Each adds evidence to a note,
a queued candidate or a row in the history; none creates a slug.

`a-cache-key-names-its-invalidators`, `a-check-must-be-seen-to-fail` (3 sites),
`a-credential-pasted-into-the-conversation-is-spent`, `a-guardrail-states-its-real-status` (2),
`a-request-accepted-is-not-an-effect` (2), `a-surviving-guard-mutation-means-a-missing-input` (2,
experiment), `a-typed-callable-can-be-the-unbound-declaration`, `a-worktree-check-needs-its-own-environment`,
`absence-is-a-third-value` (2), `an-idempotence-key-coarser-than-the-write-unit-drops-data`,
`an-isolated-copy-is-not-the-working-checkout`, `count-both-sides-and-use-a-control-window` (2),
`data-location-is-part-of-the-deploy`, `derive-state-from-one-clock`, `docs-drift-is-checked-not-reviewed`,
`documented-defaults-drift-from-code`, `fix-at-the-call-site-leaves-the-others` (2),
`gate-sequence-stops-at-the-first-red-step`, `kill-by-command-line-pattern-matches-own-shell`,
`never-block-the-session-on-a-long-wait`, `no-simultaneous-deploy`, `progress-lines-on-a-long-run`,
`ratchet-in-a-pinned-environment`, `readout-per-silent-outcome` (2), `ready-is-stated-in-the-humans-terms`
(2), `refusal-must-not-read-like-an-answer`, `report-coverage-before-findings` (2),
`reproduce-the-checkout-not-only-the-environment`, `test-double-fidelity`, `timeout-is-not-an-outcome`,
`unrunnable-system-moves-the-gate` (2, experiment).

**An idea the home has never seen — 25 ideas, 28 proposals.** Each would be a new row in the queue, except
the two ruled otherwise below.

| Idea | Kind | Sites | Verdict |
|---|---|---|---|
| `a-budget-that-forces-a-degradation` | M | 1 | a new row in the queue |
| `a-declared-response-window-is-sized-on-the-hanging-failure` | K | 1 | a new row in the queue |
| `a-deleted-regression-test-names-its-new-holder` | K | 2 | a new row in the queue |
| `a-mechanism-whose-every-member-destroys-its-access-needs-an-inert-one` | K | 1 | a new row in the queue |
| `a-memoising-runner-makes-a-case-pass-by-being-skipped` | K | 1 | a new row in the queue |
| `a-mutual-exclusion-test-proves-the-overlap-first` | K | 1 | a new row in the queue |
| `a-publish-is-judged-by-what-the-target-gains` | K | 1 | a new row in the queue |
| `a-reader-of-hand-written-structure-accepts-the-markup-it-invites` | M | 1 | a new row in the queue |
| `a-reader-that-refuses-its-own-documented-example` | M | 1 | a new row in the queue |
| `a-search-that-found-nothing-has-not-measured-absence` | K | 1 | a new row in the queue |
| `a-string-dump-corroborates-presence-never-absence` | K | 1 | a new row in the queue |
| `a-text-assertion-reads-its-own-comments` | K | 1 | a new row in the queue |
| `a-user-facing-message-is-a-claim-about-the-system` | M | 2 | a new row in the queue |
| `delegate-with-a-stop-rule-and-a-partial-rule` | M | 1 | a new row in the queue |
| `delegated-implementers` | M | 1 | a new row in the queue |
| `delegation-briefs` | M | 1 | a new row in the queue |
| `delegation-cost-is-set-by-search-not-by-model` | M | 1 | a new row in the queue |
| `each-commit-of-a-split-is-built-alone` | M | 1 | a new row in the queue |
| `index-read-not-routed` | M | 1 | a new row in the queue |
| `last-one-wins-memory-loses-the-unreleased-predecessor` | K | 1 | a new row in the queue |
| `measure-before-designing-the-fix` | M | 1 | a new row in the queue |
| `one-sided-log-of-a-two-sided-exchange` | K | 1 | a new row in the queue |
| `three-review-angles-find-disjoint-defects` | M | 2 | a new row in the queue |
| `m-standing-limits-live-in-the-repository` | M | 1 | **not a candidate: already admitted, see below** |
| `plan-calibrate` | M | 1 | **not a candidate: a defect report, fixed, see below** |

Three of the new ideas arrive from two carriers at once
(`a-deleted-regression-test-names-its-new-holder`, `a-user-facing-message-is-a-claim-about-the-system`,
`three-review-angles-find-disjoint-defects`), and so do seven of the ideas already held. That is normally
the corroboration the queue waits for. It is not, here, for the reason in the third finding.

## What the gather found that is not a proposal

**1. A shipped tool reported zero in silence, and a written figure was wrong because of it.** One carrier
offered, as a proposal, that `plan calibrate` reads a tasks table by the position of its columns, while the
template the same release ships puts a `Waits on` column before them. Confirmed here by reading the
function against the template: the header never matches, no table is found, and the command prints *0 tasks
with an estimate* and exits 0 — the output a plan with no actuals would produce. Fixed: the estimate column
is found by its name, with a test that is red on the old reader. Run against this repository's own plan of
2026-12-22, which had been measured by hand on the day, it reports **0.85 of estimate over ten finished
tasks**. The hand measurement was wrong: nine tasks ran under, the tenth ran 150 minutes against 90 — two
thirds over, and the only task whose shape the plan had never priced before. The session log of 2026-12-22
is corrected and says so.

**2. Two proposals whose content the home shipped, with no row saying it did.** `p-f6936c42e5` is cited in
this repository's own instruction file and in the shipped tool as *admitted 2026-12-01*; its content shipped
at 0.0.40. `p-68a70c4f52` is cited in the changelog of 0.0.44. Neither has a row in
`meta/tracking/received.md`. The consequence is not cosmetic: the carrier holding the first still offers it,
this harvest counted it as new, and no carrier will ever prune it, because the ledger the prune reads has
never heard of it. `release.py receive` exists for exactly this and had not been run; it has now.

**Recounted after a review, over a wider scope** (every `.md` under `meta/` and `sources/`, the root files and
the tool — 227 files, not the ten this first said — and **not** `received.md` itself, whose 976 ids are the
ledger rather than citations of it): **166 proposal ids are cited there and one remains with no received row**,
`p-5fd7b61d19`. Counting the ledger in as well reaches 977, which answers a different question. (The file count
and the ledger count were wrong in a first draft of this paragraph — 223 and 906 — and a third review round
caught both.) It is not a third case. Its intake held it back rather than admitting it, which
is what the ledger is supposed to show, and this harvest's own sweep of the branches found it still carrying a
privacy warning. The two above are the real ones, because the home shipped their content and said so.

**3. Half the queue says it is blocked on something this machine cannot supply.** Of the 333 rows the queue's
own table held before this harvest's intake, **about 160 name a second carrier, repository, occurrence or source
as what they lack** — roughly half — and many name *a carrier of another owner* specifically.

The figure is a count of a phrase, not a measurement, and it is reported to the precision it deserves. This
document first said 174, which counted the 48 rows of the *Offered again, to merge* table as candidates as well;
recounted over the queue's own table it is 161 by the predicate *a second carrier, repository, occurrence or
source* in the *Lacks* cell, and a second reviewer's wording of the same predicate gives 160. The intake of this
harvest then took the table to 355 rows, so any later count is of a different table. Every carrier on this machine belongs to one owner, and the proposals say so
themselves: *one owner's second repository, so its agreement with the sibling measures that owner's global
instruction file, not the rule's reach*.

**The admission rule was already half of the answer, and this document first said otherwise.** Step 1 of
*The lifecycle of a note* already held that a **method** candidate restating the owner's global instruction file
counts as one occurrence however many carriers repeat it, and that such a rule is still admitted on a mechanism
plus a check or a measured effect in one carrier. So the method half was never hard-blocked. What the rule said
nothing about was a **knowledge** candidate, whose code, stack and failure are the repository's own and owe
nothing to any instruction file — and the harvests kept writing the same *lacks* line over those too. Settled
(`d-5ed7e8-e38bb4`): a second repository of one owner is a second occurrence for admission step 4 and for no
other step, so a candidate still short of its literature is still short of it; and a row's *lacks* is named as
the proposing harvest's judgement rather than a bar, so a release that finds the five steps met admits over it
and records why. Nothing in it routes a candidate to `notes/review/`, which is where an admitted note goes when
evidence turns against it — a first draft said otherwise and the second review round caught it here after the
rule itself had been fixed.

**4. The harvest has never read everything it thinks it has.** Thirteen carriers of twenty-four report a
span before their own recorded harvest frontier that no harvest has read. Four report a later harvest on a
branch the checkout does not hold, together carrying five proposals the checkout lacks. One carrier could
not be read at all: it holds no bundle on disk, only on five branches, and its proposals were not gathered.

## The sweep of the branches and the carrier that could not be read

Run at the owner's word, after the verdicts above.

| What was swept | Result |
|---|---|
| Branches of two carriers holding proposals their checkout lacked | 4 worktrees gathered; the 5 predicted proposals found |
| Of those 5, admissible | **none**: every one carries a privacy warning, so none may be taken in until its carrier generalises it |
| The carrier with no bundle on disk, gathered from three of its branches | offers 0 proposals on all three |
| Carriers changed by the sweep | none; every worktree was removed and each carrier's tree is as it was |

A proposal cannot be edited, since its id seals its content, so answering those five means the carrier deleting
each while it is unreceived and writing a new, generalised one. That is the carrier's own session, not this one.

## What was taken in

`release.py intake --version 0.0.46`, at the owner's word: **70 proposals received, 22 candidates queued, 5
refused into the history, 4 experiment runs logged, 43 recorded against slugs already held.** The seventy-first
is the orphan of finding 2, recorded by `release.py receive` before the run. Twenty-three rows carry an agent's
privacy allowance for figures and wording quoted from published literature; none was reworded, because rewording
a citation damages it.

Two proposals are written in a language other than English and are translated when they are taken in, as
the home's rule requires.

## What was left for a plan

The thirteen carriers with an unread span before their own harvest frontier. A span is not a gather: the harvest
prompt has the carrier read its own records and transcripts for that period and write proposals in its own
repository, showing its candidate list to the owner before writing any. That is thirteen carrier sessions, and
it cannot run from here.
