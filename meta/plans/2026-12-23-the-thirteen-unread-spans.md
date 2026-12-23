# Plan: the thirteen unread spans

State on 2026-12-23: thirteen carriers carry a period before their own harvest frontier that no harvest has
read. Nothing in this plan has started. The probe that sizes it has run twice — the first version was wrong in
both halves — and the corrected one changed the shape of the work: twelve sessions, not thirteen, and one of
the twelve holds more than a third of everything.

## The question now

**Twelve carrier sessions, not thirteen and not one task of this repository's — the probe found that the
thirteenth cannot be read at all, and that one carrier holds more than a third of everything the other twelve
hold together.**

1. **The probe**: done, twice. The first count was wrong — it guessed each log's path instead of reading the
   `log` field every carrier file already declares, and it counted dated strings instead of entries. Corrected:
   **134 entries across the spans, not 383 days of equal weight**.
2. **This repository's own span is written off, not harvested**: its session log begins on 2026-11-24 and the
   span ends on 2026-11-23, so the period predates the practice of keeping one. There is nothing to read but
   199 commits, and a harvest of commit messages is not a harvest.
3. **The one rich span**: 48 entries in 10 days, more than a third of the whole back catalogue. One session.
4. **The eleven others**: 1 to 18 entries each. Offered as two batches after the rich one shows what a span yields.

Note: that gives the owner the back catalogue in one sitting plus two batches, instead of one undifferentiated
run over 383 days. What comes after it is the next release's intake, which takes whatever the sessions write
as ordinary proposals.

## Where we are

- **The probe:** run 2026-12-23, read-only, through the `log` path each carrier file declares. Its first
  version was wrong in both halves and is recorded as such below; the corrected table is the one to use.

| Entries in the span | Span length | What it is |
|---|---|---|
| 48 | 10 days | the one rich span: more than a third of everything the twelve hold |
| 18, 18 | 53 and 13 days | the two middling ones |
| 11, 11, 8, 6, 5, 5 | 5 to 35 days | six thin spans |
| 2, 1, 1 | 1 to 43 days | three all but empty |
| 0 | 49 days | this repository's own, which predates its session log and cannot be read |

**Span length does not predict yield and is close to anti-correlated with it**: the richest span is the
shortest, and the two longest hold 18 and 5 entries between 43 and 53 days. Ordering this work by days, which
is what the gather's own report invites, would have started at the wrong end.
- **The spans themselves:** untouched. No carrier was written to, and no `harvested_through` moved.
- **What a span costs:** unknown until the first one runs. Every estimate below is uncalibrated and says so.

## Device runs

| Version | What ran | Result | What it is |
|---|---|---|---|
| — | none | — | this plan touches no device and no production system |

## Milestones

- **M1** · the owner can see which spans are worth reading · done — the probe ran; its table is below.
- **M2** · this repository's own span is written off with its reason recorded · waiting — 20 min, here.
- **M3** · the rich span has offered what it holds · waiting — one session in that carrier.
- **M4** · the eleven remaining spans are harvested or written off with a reason · waiting — two batches after M3.

## Running now

### Lane A · the probe and this repository's own span

- the probe · done, and corrected
- writing off this repository's span · waiting on the owner's word
- → M1, M2

## The owner's

**Every gate is written here before the work starts.** An agent running unattended stops the task that
needs one and goes on with the rest.

**Continue:** `a report is not a stop` — while this plan exists with its gates declared, the run reports a
finished task and goes on to the next one that is ready.

**Parking:** `default` — a question that is simple or reversible in ten minutes is parked with a default
written beside it and the task goes on; every other question is parked with the task it blocks, that task
stops, and the run advances through the tasks that do not depend on it.

**On a blocker the run prepares options, never speculative work** (`d-5ed7e8-3f7ee9`): it writes the probable
paths with their prices and what each forecloses, executes only the work common to every path, accumulates the
parked questions, and leaves the next plan drafted with its decision round ready to fire. It builds no branch on
a guess. Where that comparison can be shown, it is shown and not described (`d-5ed7e8-ba462f`).

- [now] **A harvest session runs inside its own carrier, under that carrier's rules, and shows its candidate
  list before writing any proposal.** This repository cannot run one for another carrier; tasks 3 to 7 are
  each a session the owner opens there. This plan prices them and orders them; it does not run them.
- [to decide] **Writing off a span is a record, not a deletion.** Task 2 moves this repository's own span out
  of `harvested_gaps` and into the session log with the reason — the period predates the log. Say if you would
  rather it stayed as an open gap, which is honest too and costs nothing but the line in every future gather.

## Needs, risks and the fresh read

- **Needs from unmerged work:** the branch `chore/carriers-harvest-2026-12-23` holds the harvest document and
  the two decisions this plan rests on; it is unmerged and under review. Task 2 waits on that merge, because a
  harvest of this repository's span would otherwise be written against records the merge is about to change.
- **Risks the review probes:** (1) an entry count is still a proxy for what a span holds, since one entry may
  carry a whole release and another a typo — the test is the first session's yield against its 48; (2) a span's
  records may have been harvested in substance under a different frontier, so a session may find nothing new —
  the same test settles it; (3) three carriers keep their log under another host's folder, which the first probe
  read as empty until it was made to read the `log` field; any later tool that guesses the path will make the
  same mistake — the test is that nothing here guesses a log path; (4) the eleven thin spans may not be worth a
  session each even in batches, and the honest outcome is writing them off rather than mining them.
- **Spike:** the probe was the spike, twice. It cost about forty minutes in all and is spent. **What it bought:
  the first version of this plan was wrong** — it priced four rich spans and a 90-minute harvest of this
  repository's own, when there is one rich span and this repository's cannot be read at all.
- **Fresh read:** none yet; this plan is written on the same day as its probe.

## Tasks

| # | Task | State | Waits on | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Rounds |
|---|---|---|---|---|---|---|---|---|---|
| 1 | The probe: every span counted through the log its carrier file declares | done | — | M1 | 25 | 40 | 20 | 30 | 1 |
| 2 | This repository's own span written off: it predates its session log | waiting | the owner's gate on writing off | M2 | 20 | | 15 | | 0 |
| 3 | The rich span: 10 days, 48 entries, a third of the whole back catalogue | waiting | 2 | M3 | 120 | | 90 | | 1 |
| 4 | What task 3 cost against its 48 entries, written down as the per-entry price | waiting | 3 | M3 | 15 | | 10 | | 0 |
| 5 | The two middling spans (18 entries each) as one batch | waiting | 4 | M4 | 150 | | 110 | | 1 |
| 6 | The six thin spans (5 to 11 entries) as one batch | waiting | 4 | M4 | 180 | | 130 | | 1 |
| 7 | The three all but empty spans: written off with their counts | waiting | 4 | M4 | 30 | | 20 | | 0 |
| 8 | Each session's proposals gathered and taken in at the next release | waiting | 5, 6, 7 | M4 | 40 | | 30 | | 0 |

Calibration: uncalibrated for a harvest session — this repository has never measured one, which is why task 4
exists: it turns the first session into a per-entry price the other batches can be re-estimated against. The one
plan this repository has measured ran at 0.85 of estimate over ten tasks, and its single task of a shape never
priced before ran two thirds over, which is the shape every task here has. Task 1 already ran 1.6 times its own
estimate, for that reason.
