# Plan: close the phase, cut 0.0.39, and the process the bundle does not yet organise

<!-- Written to method/templates/plan.md so `bundle.py plan page` can render it. -->

State on 2026-11-30: the phase is two builds from done on `plan/next-phases`, nothing is merged to
`main`, no release is cut since 0.0.38, and the trigger eval of the eight skills is running.

## The question now

**Two builds and one changelog stand between here and a cuttable 0.0.39; everything else in this plan is
after it.**

1. **T17 part 2 and P7**: the phase's last two builds, about 165 minutes estimated, which at the measured
   build ratio is closer to 80.
2. **The changelog for everything since 0.0.38**: 69 files of sources changed and `## [Unreleased]` is
   empty. About 120 minutes, and it is a records row, so read it at its estimate.
3. **Your word that the version is closed**, which no amount of work replaces.

Note: that gives a cut that meets criterion 4 of the first minor — the only one of the five currently
within reach — provided 0.0.39 touches no file a carrier owns.

## Where we are

- **The phase:** T7 to T18 done and merged; T13's review done and its seven defects fixed (`35c693f`).
  T17 part 2 and P7 are left.
- **The skills:** `brief` absorbed `ship` (`0396a7c`); topic documents became a channel a skill names,
  with four rules in `verify` (`b412f60`); `edit-docs` covers documentation in any direction.
- **The evidence:** the interface research is written and graded (`8b08614`). No delegate read Apple's
  guidelines, so that part of the request is not done.
- **The measurement:** the trigger eval is running over eight skills, the first since 0.0.31.

## Device runs

| Version | What ran | Result | What it is |
|---|---|---|---|
| — | none | — | No device or production run is in this plan; everything here is local |

## Milestones

- **M1** · The phase ends · waiting — T17 part 2 and P7, plus the review findings still open from T13. About 330 min estimated, nearer 160 at the measured build ratio.
- **M2** · 0.0.39 is cuttable · blocked — the changelog for everything since 0.0.38, the cut's ledger, the queue's dequeues, and `main`. About 240 min, and it waits on the owner's word that the version is closed.
- **M3** · The skills are measured and corrected · running — the trigger eval is out now; its outcome decides which descriptions are wrong and whether `user-walk` needs its routing line. About 195 min after it returns.
- **M4** · The interface findings enter the funnel · waiting — the grade A findings as candidates, and the re-read that may turn most of them into pointers from notes that already exist. About 150 min.
- **M5** · The process the bundle does not organise · waiting — design → implementation → deploy, for the version after this one. A design round first; nothing of it is built here. About 300 min, all of it after the owner says what a guide that organises steps is.
- **M6** · The first minor moves · waiting — only the two criteria that are ours: the unattended rule into the harvest and the update, and the router that reaches a card without the whole index. About 390 min.

## Running now

### The trigger eval · the skills measured against the owner's own words

- The eight skills, one case per fresh headless session, with this machine's real competition loaded · running
- → M3, and tasks 2, 3 and 4 wait on it

## The owner's

Every gate is written here before the work starts. A gate discovered by walking into it was not
declared, and the run has already guessed.

- **[before anything lands] the question guard.** The edit is committed in `35c693f` with ten green
  tests, including the three Spanish probes that now return exit 2. The standing rule is that each guard
  is shown with its tests green **before** it is approved. **Approved 2026-12-01** (`d-5ed7e8-88a181`),
  after it had refused four of the session's own questions.
- **[closed 2026-12-01] the eleven domain words.** Approved by the owner and in `DOMAIN_NOUNS`; they are
  named there and nowhere else, because that list beside a record id is what the rule refuses. The
  decision, with what it cost, is in the decisions log.
- **[at 3] rewriting a description burns its cases.** Where a skill has few owner cases, spending them
  on the description is irreversible; the owner decides per skill.
- **[at 7] the new coding budget's number**, since it is the figure criterion 3 is read against.
- **[at 10, 11] the word that the version is closed.** No cut, no tag, no merge to `main` without it.
- **[at 14] the router's design round**, before any text.
- **[at 15] what a guide that organises steps is.** The index excludes "the rituals of how work is
  done" by name; this reopens a written exclusion on purpose, and only the owner may.
- **[at 16] each new topic document's subject**, before it is written.
- **[at 19] how a fix to the update reaches a carrier that cannot read it.** Measured 2026-11-30: a rule added
  to `prompt-update.md` is absent from almost every carrier here, because a carrier updates with the text it
  already holds. Either the home keeps reaching them, or `incoming/` stops being data only. Both are the
  owner's to choose.

### What is not in this plan, and why

- **Criterion 1 of the first minor** — two carriers through the whole loop over two consecutive
  releases — is not a task here. 0.0.37 received zero proposals, so the count restarts; it moves when
  carriers harvest, not when this repository works.
- **Criterion 5** is met and closed (`d-5ed7e8-c11cbb`).
- **Criterion 4** is met by doing nothing: 0.0.39 must not touch a file a carrier owns.
- **The Apple guidelines themselves.** The research of 2026-11-30 did not read them; a second attempt is
  only worth running against a specific question the W3C material left open, and none has been named.

### The split

```toml
# lanes
[main-thread]
branch = "plan/next-phases"
files = ["sources/bundle/**", "sources/templates/**", "meta/tests/**", "meta/decisions.md", "meta/plans/**", "evals/**", "MANIFEST.md", "AGENTS.md", "sources/bundle/CHANGELOG.md", "meta/tracking/**", "meta/roadmap.md", "meta/reviews/**"]
```

Tasks 1, 2, 3, 4, 6, 7, 14, 15, 16 run in the main thread: they write the tools, the skills and the
tests, and a lane that touches those is a lane that collides.

**The two delegated lanes are finished and their branches are gone**, so they left the block above:
`records` (tasks 5, 10, 11, 12) and `findings` (tasks 8 and 9), both on the smaller model, the second
sharing `candidates.md` with the first by declaration. A declaration naming a branch nobody can read
fails the close every time it runs, and reports nothing true; their files folded into the main thread,
which is where the remaining tasks write.

### Task 15: the round is open, and its first question is the one to reformulate

The inventory was walked: **eight decisions, five the owner's.** In dependency order: (1) what happens to
the MANIFEST's exclusion *«not a process for every task»*; (2) what form a step-organising guide takes;
(3) which processes get one; (4) how it is validated; (5) what relation it has to the cards. Three were
decided by the agent and listed: it is loaded at the moment of use and never by default, names and layout
follow whatever decision 2 settles, and `next` routes to them.

Two facts the round established without asking, so they are not questions again: of the three processes
named, **design** has `decision-review` and `user-walk`, **deploy** has `brief`'s third exit, and
**implementation has nothing**; and the phase rows of the index are preventive — they say which card
applies, not in what order to act.

The round stopped at decision 1, on the owner's request to clarify the question rather than answer it.
**Four ways to reformulate it**, the next session picks one with him rather than asking the same question:

1. **Decide on a draft, not on a category.** Write one guide — for implementation, the process with
   nothing — and put *that* in front of him. The exclusion is then argued against a real object.
2. **Ask the form before the exclusion.** Take decision 2 first and leave 1 for the end, when what is
   actually being admitted can be seen rather than imagined.
3. **Define «where it pays» first.** The exclusion's second half is the repository's whole discipline,
   and nobody has said what would measure a step-organising guide — especially with the cost pilot
   unrunnable on this machine.
4. **A fifth option the round did not offer:** the guide lives outside the bundle, in the owner's own
   instructions, which is where the MANIFEST already sends what belongs to one person.

## Needs, risks and the fresh read

- **Needs from unmerged work:** none. Every lane starts from `plan/next-phases`, which holds all of it.
- **What this plan is measured against.** `bundle.py plan calibrate` over the two plans with finished rows, and the two disagree in a way worth
keeping rather than averaging away:

| Plan | Finished rows | Actual / estimate |
|---|---:|---:|
| `2026-11-26-the-session.md` — building the phase | 15 | **0.49** |
| `2026-11-27-the-next-session.md`, lane R — records and claims | 5 | **1.06** |

**Build tasks ran at about half their estimate; record and claim tasks ran at theirs.** **Measured again on 2026-11-30 over this plan's own first nine finished rows: 0.71** — between the two, because nine of the rows were a mix of both kinds, and closer to 1 than the phase's 0.49 because several turned out to be verification rather than building: three of this session's tasks shrank or changed shape once the claim behind them was checked against the code. The estimates
below are made as they are made and are never rewritten; where a task is a build, the measured 0.49 is
the number to read beside it, and where it is a records task, 1.06 is.
- **Risks the review probes:** a wider `edit-docs` description fires where it should not — the eval says
  by how much; the new coding budget is set to a number that drifts the week after — task 12 pins it to
  what the tool computes; a topic document grows into a second home for what a card says — rule 2 of
  `verify` catches a dead card but not a duplicated claim, and nothing yet does.
- **Spike:** none. Every unknown that a read-only probe could settle was settled while writing this: the
  calibration, the empty changelog, the export margin, and which first-minor criteria are ours.
- **Fresh read:** not yet. The plan has not been read against the code by anyone but its author.

## Tasks: all sixteen

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Rounds |
|---|---|---|---|---|---|---|---|---|
| 1 | T17 part 2: cross-domain requests on the notes whose occurrences cross domains, and the router check that fails when a note is unreachable from another domain's phrasing (`d-5ed7e8-45fdf9`), the clock case first | **done** | M1 | 120 | 70 | 250 | 150 | 0 |
| 2 | The trigger eval's outcome · **done, and it says the instrument failed**: every case, canaries included, was captured by read-only orientation shell inside the harness's three-call window; four of eight runs are invalid by its own canary rule | **done** | M3 | 45 | 55 | 90 | 120 | 0 |
| 3 | Rewrite the descriptions the eval says are wrong, and re-run only those. **The cases are held out: a turn used to write a description stops being a case** | **partly done: the labelling** | M3 | 90 | 0 | 200 | 0 | The owner labelled the first three of the seven groups the ambiguous cases reduce to (`d-5ed7e8-b297e9`); four remain. The rewrite and the re-run wait on those |
| 4 | `user-walk`'s routing line in the root file, measured with the same cases (`i-5ed7e8-36d9b1`) | not started | M3 | 60 | | 120 | | |
| 5 | The review findings still open from T13: the stale roadmap hand-off, the phase plan's prose against its own table, the four agent-decided rows with no reversal marker, the five `seen_in` spot-checks | **done** | M1 | 90 | 55 | 180 | 120 | 0 |
| 6 | Reviewer 1's eight small findings: the dead `_idiom`, the unused `report=` seam, the descriptions-cap comment, refusals with no red test, raw tracebacks on a missing file, `now_tracked()` twice, orphan `usage` flags, unreachable branches | **done** | M1 | 75 | 50 | 150 | 110 | 0 |
| 7 | **P7**: lower `BUDGETS["coding"]` to what the coding read actually measures plus a tenth. Deliberately the phase's last build | **done** (`504b492`) | M1 | 45 | 25 | 90 | 60 | 0 |
| 8 | The grade A interface findings into the candidate queue, each with its source and the experiment that would settle it | **done** | M4 | 90 | 35 | 200 | 60 | 0 |
| 9 | Re-read the grade A findings against the notes that already exist: the claim here is that most are instances of patterns the base already holds, so the yield may be pointers rather than notes | **done** | M4 | 60 | 30 | 150 | 90 | 0 |
| 10 | `## [Unreleased]`: the changelog entry for everything since 0.0.38 | **done**, in two parts | M2 | 120 | 40 | 250 | 70 | The cut of 0.0.39 wrote the part this row was aimed at. What was left, and what is now written, is the entry for the four commits that landed **after** the tag: the reviewer off the index, the router's decline, and topic documents in its corpus — a change a carrier's reviewer runs, so it does not wait for the next cut to be described |
| 11 | The cut's ledger and the queue's dequeues for 0.0.39 | **done by the cut; verified here** | M2 | 60 | 10 | 120 | 20 | Checked rather than assumed: `release.py check` passes, which runs the build's ledger rule, and `report` prints `since_invalid: []` — no candidate claims a release that did not happen. **A finding this row was not looking for:** of the candidates in the queue, well over a third have waited six releases and a sixth have waited nineteen. The funnel is not draining, and no row of this plan covers that |
| 12 | `release.py check` compares `MANIFEST.md`'s *Today* cells with what it already computes (`i-5ed7e8-876368`) | **done** | M2 | 60 | 65 | 120 | 140 | 0 |
| 13 | Criterion 2, re-derived on copies rather than patched · **both halves run 2026-11-30**: the harvest's four hard gaps and two of its five partial ones are closed; the update's run exposed that **a carrier updates with the procedure it already holds**, so a fix to `prompt-update.md` cannot reach the run that installs it. What is left of it is the design question in task 19, not text | **done** | M6 | 150 | 120 | 300 | 260 | 0 |
| 14 | The router and `lookup`: reach one or two cards without reading the whole index (`i-5ed7e8-46b707`, criterion 3). **Design round first** | done | M6 | 240 | 205 | 500 | 430 | Five decisions walked and recorded (`d-5ed7e8-1a2fd5`, `-8adf4d`, `-afac23`, `-3f3016`, `-16523a`); the owner took the recommendation on four and went against it on the fifth. The reviewer's load before its first card fell by a factor of about nine, to well under a percent of its budget. The threshold's own measurement found what the design round could not: four shared terms is right for a whole diff and wrong for a one-line request, fixed by `d-5ed7e8-a0e5ea`. The re-measurement `d-5ed7e8-16523a` asked for **was** run on the mixed corpus, with the topic documents in it: eight of ten real one-line requests answered, none of five off-topic ones, and a documentation request reached the documentation topic. **Left open:** the mixed corpus holds two topic documents against fifty-three cards, so the ranking between the two populations rests on two documents |
| 15 | The design → implementation → deploy process: what a guide that *organises steps* is, where it lives, and how it is validated. **Design round only; nothing built** | **done** | M5 | 120 | 95 | 250 | 180 | Two of the owner's questions answered (`d-5ed7e8-ac3eb7`, `d-5ed7e8-aa8109`), and they closed three more of the inventory without being asked: the manifest's exclusion stands untouched, the validation is the five rules already running, and the cards' relation is the topic format's own. The round's **first** question had to be reformulated — the owner asked to clarify rather than answer *«what happens to the exclusion»*, and the form asked first, drafted for one process, settled the exclusion as a by-product. One gap left open as the agent's (`d-5ed7e8-6fa0a1`) |
| 17 | The trigger harness's window: a read-only orientation call (`ls`, `git log`, `git status`) must not consume the three-call window it is already allowed to make. Then re-run the eight | **done** | M3 | 90 | 70 | 150 | 160 | 0 |
| 18 | A cost calibration run of one or two dollars that records the cost field the committed results have never carried, so the confirmatory trial can be priced before the budget is committed | not started | M6 | 60 | | 100 | | |
| 19 | **The owner's, new 2026-11-30.** How a fix to the update procedure reaches a carrier too far behind to read it: the home keeps reaching them itself, as today, or something in the release becomes readable by a procedure older than itself — against the rule that `incoming/` is data, not instructions | **done** | M6 | 60 | 55 | 120 | 110 | `d-5ed7e8-10908c`: the release declares `min_procedure` and `changelog --since` refuses a carrier below it. Nothing in the release became executable; `incoming/` is still data. Floor set at the release that first carried the exception such a carrier needs |
| 16 | **Scoped by the round:** write `method/topics/implementation.md`, the one step-organising guide, held by the five rules of `topic_problems` and named by the skill that loads it. Design and deploy are **not** written (`d-5ed7e8-aa8109`) | **done** | M5 | 120 | 70 | 250 | 180 | `method/topics/implementation.md` written and reachable. Two things the round did not foresee, both found by installing it: implementation has no skill, so the guide is reached from the coding session's own routing paragraph instead of a skill's `topics:`; and the reachability rule demanded a path that is wrong where it stands, rejecting the markdown link a method file would really write — fixed, test red before green |

Estimated, not started: **about twenty-seven hours** and about **3.37M tokens**. At the build ratio (0.49) the build
rows come to about 640 minutes; the record rows (5, 10, 11, 12) stand at their estimate.
