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
never heard of it. `release.py receive` exists for exactly this and has not been run. These are the only two
of 145 proposal ids cited anywhere in the home that are missing from the ledger.

**3. Half the queue is blocked on a thing this machine cannot supply.** Of 333 queued candidates, **174 name
a second carrier, repository, occurrence or source as what they lack**, and many name *a carrier of another
owner* specifically. Every carrier on this machine belongs to one owner, and the proposals say so
themselves: *one owner's second repository, so its agreement with the sibling measures that owner's global
instruction file, not the rule's reach*. So a harvest run here can add occurrences without ever clearing
that bar, and three of this harvest's new ideas arriving from two carriers at once does not clear it either.
Either the admission rule names what a second site of the same owner is worth, or the queue grows without a
path out. This is a question for the owner, not a ruling taken here.

**4. The harvest has never read everything it thinks it has.** Thirteen carriers of twenty-four report a
span before their own recorded harvest frontier that no harvest has read. Four report a later harvest on a
branch the checkout does not hold, together carrying five proposals the checkout lacks. One carrier could
not be read at all: it holds no bundle on disk, only on five branches, and its proposals were not gathered.

## What was not done, and why

The intake was not run. `release.py intake` writes the 25 new ideas into the queue and the 43 occurrences
against their slugs, and it belongs to the build of a release, which is the owner's word
(`d-5ed7e8-dd2ad3`). The gather's directory is kept outside the repository so the intake can run from it
unchanged. Nothing in the queue, the received ledger or the candidates table was touched by this run.

Two proposals are written in a language other than English and are translated when they are taken in, as
the home's rule requires.
