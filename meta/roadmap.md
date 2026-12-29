# Roadmap — how this bundle itself improves

**What is planned for the method and the knowledge base, and what each item will collide
with.** Not a promise: a ledger of accepted work on the bundle, in the same five states the
method uses for a repository's roadmap. Work on a *repository* goes in that repository's
roadmap; this file is only about `.agents/` itself.

Newest first within each state. Each item names its **collision** — what it will touch that
something else depends on — because that is what decides its order.

| State | Means |
|---|---|
| **Next** | accepted, and nothing blocks it |
| **Later** | accepted, waiting on something named |
| **Blocked outside** | depends on a decision or a party outside the bundle |
| **Closed by measurement** | was proposed, and a number said no — kept so it is not proposed again |
| **Done** | shipped in a named version; kept one release, then removed |

## Where we are

**Read this first when resuming.** Rewritten at every close, within 500 words; the one it replaces goes whole
into `meta/archive/roadmap-states.md`. The session log lives in **this machine's store**, not in git: its last
entry is `s-5ed7e8-9e0cba`, 2026-12-29, *The hooks that reformulate, and a second home*, and holds what this
leaves out.

**State: 0.0.49 is cut, tagged and pushed**, 55 commits and 30 changes. `main` is clean, CI green, nothing
unpushed. The installed plugin still runs 0.0.48, which the session start now says out loud.

**The hooks stopped refusing what they can repair.** The guard asks where it used to refuse, gained a third
answer that informs without stopping, and keeps no credential in its failure record. The question hook
reformulates where that takes no invented word and says the rest beside the question, refusing only what the
host cannot show.

**A second home exists**, forked whole from this line — 774 commits of history, its own identity, private,
released at 1.0.1 and pushed. Homes do not know each other: the person says which one a session works with,
and they may share something as a one-off operation, never as a standing link
(`meta/reviews/2026-12-29-two-homes-that-do-not-know-each-other.md`). Standing it up found **five defects,
none hypothetical**: the own-version exemption hardwired to `0.0.x`, which would have failed this project's
own gate at 1.0.0; a push re-checking proposals in commits that cannot be edited; four functions choosing
"the home" by position; four tests passing only on a developer's git configuration; and `red-check` replaying
history a runner cannot run. All five fixed and released.

**Versions, digests and hashes raise nothing**, by the owner's instruction, and the rule went with its three
accumulated exemption lists.

**What waits for the owner.** Nothing blocks. Three threads are open and none is urgent: the guidance
protocol (how a turn teaches the developer what the agent is really doing) was decided to live "in how each
turn is written" and has not been designed; `i-5ed7e8-b9628b`'s measurement half — re-running harvest and
update on fresh copies to count the guessed steps again — needs two disposable carriers and about 250k
tokens; and the confirmatory efficacy study still has not run.

**To continue, on another machine.** Clone, `git config core.hooksPath .githooks`, create
`~/.config/agent-guides/private-terms.txt` and `~/.config/agent-guides/carriers.toml`. The second home is
**not** reachable from here and must not be registered as a carrier of this one; it is opened and worked in
its own session. None of the organisation's repositories is cloned on this machine, so none can adopt yet;
its `agents-template` is the natural vehicle for the ones that will. First concrete step: read this section,
then `meta/reviews/2026-12-29-the-loose-pieces.md`, whose shortest open thread is giving the live state a
writer.


## Standing rules and facts

**Rules the user set, which every step keeps:** content has at least two forms, marked in every file:
the full original, edited here, and the release, generated from it by code and never edited; compression
is a build rule over the original. Industry formats over home-grown ones. Everything derivable is
generated. Nothing leaves the candidate queue by age. The user is the sole author of commits and tags. A
prediction is written before a measurement, and a refuted one is stated, not moved. Where a local
checkout and its remote disagree after a rewrite, the remote is the record. Carriers are updated only when the owner asks, and only
the ones named; a session never offers to update another repository's `.agents/` on its own. Questions run in
modes (principle 15): a decision review one decision per turn, everything at once before the owner leaves. Findings are reported as they fall, candidly, in a form comparable to a
published study. A long background agent is announced with its estimate of time, tokens and model, then compared with
its actual. Usage data stays on its machine; only a generalised figure the owner approves enters a record.

**Templates** (not carriers, no `carrier.toml`): two template repositories are open on this machine; both were
refreshed to 0.0.30 and tagged `v0.0.30` on 2026-10-08, the knowledge template from 0.0.28 and a second one
scaffolded the same day from empty. Each is refreshed from the tag by `prompt-sync.md` Phase 3 step 6, when its
clone is open here.

**This machine's record of its carriers** is the local manifest (`~/.config/agent-guides/carriers.toml`),
never committed; the names of private carriers are in the local private-terms list. The history before
`v0.0.20` exists only on a local backup branch, never tagged or pushed.

## Next
- **`i-5ed7e8-2cf3f2` · A hook the home changes is not the hook the home runs.** Found 2026-12-29 at the close,
  while verifying `i-5ed7e8-a33a53`. The installed `ag-core` plugin wires `AskUserQuestion`, `Bash` and the
  delegate events to **the bundle inside its own installed release**, and the project's settings wire some of
  the same events to the working tree's copy. Both fire, and a refusal from either wins. So every change made
  here to a hook — the delegate ceiling, the guard's log, the question's repair, all of them this week — is
  **inert in this repository until a release is cut and the plugin updated**, however green the tests are.
  Measured at this close: the plugin stood three releases behind the tree, at 0.0.45 against 0.0.48, and the
  version gap was invisible: nothing reports it, and a session reads its own source and believes it. *What to
  build:* the session-start line, or `bundle.py close`, says which release each installed plugin runs and
  whether it is behind this tree. *Guard against:* reporting a difference as a failure — a carrier behind the
  newest tag is the normal state (`release.py align` already says so); here it is only reported.
  *Collision:* the session-start hook and `close`. *Estimate:* about an hour. **Done 2026-12-29:** the session start now carries `plugin_level_line`, which names the release the installed plugin runs beside the one this tree holds, and says that a hook, a skill or an agent changed since then is not what a session runs. It reports and never fails. Seen live in this repository the day 0.0.49 was cut: *the installed plugin runs 0.0.48 and this tree holds 0.0.49*. It is said in a home too, which `plugin_ref_warnings` never was, and a home is where hooks are edited.
  **Half done 2026-12-29** (`a0a919b`): the tie now goes to the tree, so a plugin level with it no longer takes
  the hook, and a test walks the whole matrix — every hook, every event it is wired to, the plugin older, level
  and newer — asserting the copy that answers is the newest available. **What is left is the reporting:** nothing
  yet says, at a session's start, which release the installed plugin runs and whether it is behind. Until that
  exists the gap is invisible again the moment the versions diverge the other way.
- **`i-5ed7e8-602fe4` · The guard warns when a check is read through a filter that drops its exit status.**
  **Third incident, counted across three sessions** by searching the logs rather than from memory: 2026-12-23,
  2026-12-28 and 2026-12-29, each one a gate or a check whose output was piped — usually into `tail` to keep
  the reply short — so a failure printed its verdict under a successful exit and was read as a pass. The
  2026-12-29 one came within the hour of relying on the card that names the shape. A card and a proposal
  (`p-374db91eca`, `refusal-must-not-read-like-an-answer`) already exist and have not stopped it: three
  incidents with the rule loaded is the argument for the next rung, as `i-5ed7e8-a33a53` was. *What to build:*
  the Bash guard already parses the command; when a pipeline's first element is one of this repository's
  checks or gates and the command carries no `set -o pipefail`, it asks, naming the status that would be lost.
  *Guard against:* firing on an ordinary `git log | head`, which loses nothing that is read. *Collision:*
  `bundle.py hook guard`. *Estimate:* under an hour, one test file.
  **Done 2026-12-29** (`c124e0d`), and **it does not ask**. The item said *ask*; the owner's same batch asked for
  refusals that interrupt autonomous work to become questions, and a question costs the same turn a refusal does
  for a command that is almost always the one the agent meant. So the guard gained a third answer instead: a
  **note**, handed to the host as context beside the command, which then runs — nothing blocked, nothing approved.
  It fired on its author's own commands twice within the hour of being built, both times correctly.
- **`i-5ed7e8-682b1c` · The shared guard spare cannot tell a tree with unreleased work from the release it
  declares.** Found 2026-12-29 while sweeping for the shape behind `i-5ed7e8-2cf3f2`. One spare copy of the tool
  serves every repository on a machine, and `refresh_guard_spare` declines to overwrite it only when the running
  tool's **declared** version is older. Two repositories at the same declared version — the usual state, since a
  tree declares the release it was last cut at and holds everything written since — overwrite each other by
  whoever ran last, so the fallback guard can silently become an older copy. **Not fixed, and the reason is
  worth keeping:** no comparison of declared versions can separate them, so the fix needs a different
  discriminator (the file's own time or length, or a counter the build writes), which is a design choice rather
  than a patch. *Impact:* low — the spare runs only when the main tool cannot start. *Estimate:* 20 min once the
  discriminator is chosen; the choosing is the work.
- **`i-5ed7e8-fb52db` · Every skill and agent exists under two names here, and nothing says which one a session
  gets.** Measured 2026-12-29: the home holds thirteen skills in its own folder and the installed plugin ships
  eight of the same names, and **all four compared differ** — the plugin's are the shortened forms the release
  ships. **Half of this row was wrong when written, corrected the same day** against the host's own
  documentation (`meta/reviews/2026-12-29-the-hosts-integration-surfaces.md`): the host *does* say which copy a
  bare name resolves to — a project skill beats a bundled one, and a plugin's skills are namespaced, so both
  load and neither shadows the other. What is real is smaller: both names are offered, the two bodies differ,
  and nothing stops a session from invoking the namespaced one and reading an older text. A routing risk, not
  an ambiguity. The measurement was right and the conclusion drawn from it was not. The same holds for the reviewer agent. This is the
  shape of `two-doors-are-not-a-guard` one layer up: the hooks were given a rule on 2026-12-29 and the skills were
  not. *What to build:* the same property, stated once — for each name the copy that answers is the newest
  available — and, where the host decides and the tool cannot, a line at the session start naming which copy will **Answered 2026-12-29 by the same line** (`i-5ed7e8-2cf3f2`): the host decides, and it decides plainly — both copies load, the bare name is this repository's own, `plugin:<name>` is the release's — so what the session needs told is which release the plugin runs, which the session start now says. There is no ambiguity left to resolve, only a version to report.
  answer. *Guard against:* a carrier that holds only the plugin's copy, where there is nothing to compare.
  *Estimate:* an hour, after reading how the host resolves a name it sees twice — which is not documented here and
  must be measured, not assumed.
- **`i-5ed7e8-29884d` · The review turn's format has no home in the repository.** `bundle.py memory-diff` at the
  2026-12-29 close listed it as held only in this machine's memory: short blocks, one *review more* answer that
  opens a tree of modes, teach-back on a costly decision, and the skills offered as a table before a plan. The
  *review more* half is now a decision with an enforcer (`d-5ed7e8-0fec6e`, the question hook); the other three
  are nowhere, and nothing in `sources/` holds the words. A rule in one machine's memory is reverted silently on
  every other machine. *Why it is not simply written:* the owner's standing rule is that anything about how they
  are asked is designed with them, one decision per turn, before it is written — so this is a short
  `decision-review`, not an edit. *Estimate:* one round with the owner, then under an hour.
- **`i-5ed7e8-c22ccf` · The gate hands every test process its own `GIT_INDEX_FILE`.** Found 2026-12-28 while
  measuring the gate: `commit_files` sets `GIT_INDEX_FILE` so its steps read the export's index, and the
  environment passes through the test runner into every test process, where each test builds its own
  repository under a temporary directory. Those repositories then have an index file named for them from
  outside. **Measured, it costs nothing in time** — the suite ran 106 s without the variable and 108 s
  with it — and the suite passes either way, so nothing is known to be wrong; what is wrong is that a
  test's git state is set by its caller. *The fix is small:* the runner drops `GIT_INDEX_FILE` from the
  environment it passes on, since no test wants the gate's index. *Guard against:* dropping it for the
  steps themselves, which do want it. *Estimate:* 20 min. *Collides with:* `commit_files` and
  `run_tests`.
  **Done 2026-12-28** (`958888b`): `run_tests` builds each test subprocess an environment without the
  variable; `commit_files` still hands it to the gate's own steps, and the test that pins that was
  already there and still passes. Seen red first on a fake test module that asserts the variable is
  absent.
- **`i-5ed7e8-fb2558` · A note written by hand repeats the same frontmatter mistakes; there is no scaffold.**
  Counted 2026-12-24, while admitting nine notes in one session: the build refused `phases: ["implement",
  "operate"]` **twice**, once per batch, for a value that is not in the vocabulary — and once a bold lead-in
  under *When it does NOT apply* collided with a `boundary:` field, a rule nothing states until the build says
  so. Each cost a build, a read of the message and an edit. The error messages are good; what is missing is a
  starting point. *The fix is small:* `release.py note new SLUG --kind K|M` writes the frontmatter with every
  field present, the vocabularies as comments, and the five section headings, so the shape is right before a word
  is written. *Guard against:* a scaffold that encourages filling fields that should be left out — `boundary:`
  and the prose lead-ins are alternatives, not both. *Estimate:* 40 min. *Collides with:* the note build rules.
  **Done 2026-12-28**: `release.py note-new SLUG` writes the frontmatter with every field present, each closed
  vocabulary beside its own field — the phases, the confidence levels, the repository kinds, and the topics
  already in use, read from the tree — and the six sections empty. The guard this item asked for holds: the
  scaffold offers the boundary once, as the section's bold lead-ins, and names `boundary:` only in a comment.
  Fields are left blank, so the build still refuses a note nobody filled.
- **`i-5ed7e8-91ea25` · The queue can be drained now; `release.py candidates` says by how much.** Measured
  2026-12-24 over the queue: **86 rows a release may decide without new evidence**, the oldest waiting since
  **0.0.20** (first measured as 128, corrected the same day: the second-repository relief is a *knowledge* candidate's, and for a method candidate the owner's own instruction file is the common cause, so 42 method rows were offered that the rule denies) — a third of the queue asks only for a second carrier, which `sources/README.md` already overrides
  (*the release makes its own judgement*), and a tenth says nothing is lacking at all. The queue looked blocked
  on evidence while most of that part was blocked on nobody re-reading it, because the table showed the proposing
  harvest's view and nothing showed the release's. The command now exists; **what remains is the reading**: each
  of the 128 still has to pass the five steps in a release's own judgement, and `dequeue` records the verdict
  either way, admitted or refused. *Estimate:* **a note is a document, not a row** — frontmatter of fifteen fields, why it works, when it does not apply, what it costs, where it came from, the literature, the evidence. Two were written on 2026-12-24 and took about an hour together, so the first fifty are days, not a day. *First step:* the oldest twenty, since 0.0.20 and 0.0.24.
  *Note:* three counts of "admissible" circulated in the hand-off before this (fifteen, forty, three hundred and
  forty-five); none was reproducible, because none of them was asking the five steps.
- **`i-5ed7e8-15711c` · The close does not end with a verdict, so it gets asked for again.** Counted 2026-12-23:
  the close was run **three times in one session**. The first did a full pass; the second found one real thing —
  a hand-off that said *three things wait* and listed two; the third found nothing at all, with a clean tree,
  nothing unpushed and every check green. Each run ended in a long report of what each step did, and **none ended
  in the one line that answers the question being asked**: whether the repository is closed and what, if anything,
  is still owed. A reader cannot tell a close that did nothing from a close that was not run. *The fix is small:*
  `bundle.py close` already knows every answer it needs — let it print a final verdict line (closed, or the named
  things outstanding), and let the close's report lead with that line instead of ending with it. *Observation, not
  a complaint:* a repeated instruction is evidence about the tool, which is why it is counted here rather than
  recalled. *Estimate:* 30 min. *Collides with:* `bundle.py close` and the `close` skill's own ending.
  **Done 2026-12-24** (`783184f`): the close opens and ends in a verdict.
- **`i-5ed7e8-0da804` · A splice leaves the host's skill copies stale, and `verify` fails until `install-skills`
  runs.** The host's `.claude/skills/` are generated from the release's bases plus each repository's `LOCAL.md`,
  and nothing regenerates them when `.agents/` changes. **Counted 2026-12-23: thirteen of fourteen carriers
  failed `verify` immediately after the splice, for this and nothing else**, and the same thing had failed in
  this repository earlier the same day after one source edit; two earlier sessions name the command too. The
  carry cannot be committed until it is run, so every splice pays it once per carrier, by hand. *The fix is
  small:* `release.py splice --write` runs `install-skills` in each carrier it wrote, and `release.py build`
  does the same here — both already know they changed the bases. *Guard against:* a carrier whose `LOCAL.md`
  holds a hand edit, which `install-skills` is designed to preserve and which the test must cover.
  *Estimate:* 1 h. *Collides with:* `release.py splice` and `bundle.py install-skills`.
  **Done 2026-12-24** (`f31a988`): the splice installs the skills it changed.
- **`i-5ed7e8-14398a` · The full gate's median sits just under the host's tool timeout, and a quarter of commits
  cross it.** Measured 2026-12-23 over this machine's transcripts
  (`meta/reviews/2026-12-23-where-the-friction-actually-is.md`): `release.py commit` at the full gate has a median
  of about 102 s and a p90 of about 164 s against a 120 s tool timeout, so **about a quarter of full-gate commits
  time out and must be moved to the background** — every integration point costs a second turn. Gate-family calls
  are about **88% of all time spent inside shell calls**. The fast tier is four times quicker (median about 25 s)
  and is already the answer for a feature's own commits; what is unanswered is the integration point itself.
  *Options, none decided:* run the full gate in the background by default and report when it lands; split it so
  the slow half runs after the commit rather than before it; or cut what it repeats, since `build --check`,
  `check` and the suite each re-derive work the others did. **Measure before designing** — the breakdown of where
  the 102 s goes has not been taken. *Estimate:* 1 h to measure, then the design. *Collides with:* `release.py`
  and every commit path.
  **Measured and done 2026-12-28.** The breakdown this item asked for, taken before designing anything:
  the full gate is about **260 s**, not the 102 s measured five days earlier — the suite is **231 s of
  it**, `check` 29 s and `build --check` under a second. So the gate does not cross the host's timeout
  when something is slow; it crosses it **every time**. Of the suite, two of thirty-one modules are
  **about seven tenths**, and one module spends 30 s in five tests. The modules are independent, so the
  fix is one process per module: **four at a time gives about 110 s**, eight gives no more, because the
  critical path is the slowest module. **A prediction of mine was refuted by measuring it:** splitting
  by test class instead (215 processes) was expected to reach 30-60 s and gave **87-99 s**, with each
  class *slower* under contention — the interpreter's start-up is the floor, so finer is not faster. The
  gate's steps also stopped waiting for each other, which costs `check` nothing on the clock.
  **The item is not closed, and an earlier line of this entry claimed it was.** Measured end to end on a
  real commit, the gate is **150 s**, not the ~110 s its own two steps measure when they are timed in an
  export (107 s for the suite, 26-34 s for `check`, run together 110 s). It is two fifths faster and
  **still over the 120 s timeout.** Where the other 40 s go is not known: two hypotheses were measured
  and both refuted — a cold bytecode cache in the export (107 s cold, 105 s warm) and the exported
  `GIT_INDEX_FILE` the test processes inherit (106 s without it, 108 s with). Every run of
  `release.py tests` names its three slowest shards on every run, and **that line answered it the first
  time it was printed**: `test_bundle` was **114 s of the 147**. The suite's wall clock was one module.
  A module with more than thirty classes now runs one process per class — here that is three modules of
  thirty-one, and the other twenty-eight hold nine classes or fewer — and the suite is **87 s**, with the
  critical path fallen to a 32 s module. **A recommendation of mine had to be reversed by the data:** the
  same split was measured earlier in the day and dismissed for being only 14 s faster than splitting by
  module, which compared the options by speed when the question was which of them crosses the 120 s line.
  **The item stays open, with a smaller question.** Timed end to end over two
  real commits the gate was 115 s and then 140 s: it is no longer always over the host's timeout, and it
  is not reliably under it. A shard is slower while the other step runs beside it — one was 21 s alone
  and 34 s inside the gate. More processes do not answer it: six and eight each gave about 81 s against
  four at 87 s, so the floor is the slowest shard. *What is left is three shards*: a five-test module of
  about 32 s and two classes of about 20 s each, whose own fixtures are the next thing to measure. The
  two options this item listed — running the gate in the background, and cutting what the steps repeat —
  are **not needed yet** and are the fallback if those three do not give enough. *Guard kept:* the shards were checked to run exactly the same tests as the
  modules, id for id, with nothing missing and nothing run twice.
  **Measured 2026-12-28 by a lane sent to measure the fixtures, and the premise was refuted**
  (`meta/reviews/2026-12-28-where-the-three-slow-shards-spend-their-time.md`). The fixtures cost under a
  millisecond each; a once-per-class fixture would have saved almost nothing. What the time was spent on
  is one function called again and again: the experiment harness re-executed the shipped tool as a module
  several hundred times inside a single test, where the loader beside it had been cached all along. One
  cached loader took that shard from about twenty seconds to **under half a second**, and the suite from
  **87 s to 49 s**, every test passing. The three shards the item named are no longer the critical path.
  **What is left of the item is one option, not yet taken:** the same report measures a second re-parse,
  of the shipped tool inside the privacy and verify checks, worth about ten and five seconds more. That
  one is a cache **inside the shipped tool**, where a stale entry would let the privacy check pass a line
  it should flag, so it needs a key over every shipped file's size and time and the owner's word before it
  ships. The cheap half is done; the item waits on that decision.

- **`i-5ed7e8-76e883` · An experiment branch twenty days stale holds eleven confirmatory tasks that reached no
  release.** `plan/next-phases` carries **26 commits that are not on the default branch** — 245 files, some thousands of lines added — last touched 2026-12-03, while the default branch has moved by about two hundred commits since. Twelve directories under `evals/tasks/` exist **only there**: eleven tasks — the clean confirmatory set
  built blind and the isolation work — plus a `_review` directory, which is why the heading says eleven and this
  says twelve. One of them also sits in the working tree of the default branch as an
  **untracked partial copy** (`evals/tasks/isolated-copy-not-checkout/`, holding only its `repo` directory),
  which is how it was found. **No live roadmap item tracked any of this**, though the archived hand-offs
  (`meta/archive/roadmap-states.md`) and the plan of 2026-12-01 do name the branch, and one session-log entry of
  2026-11-26 says the work was not cut. Nothing says whether the branch was superseded by the five releases
  that followed it or simply abandoned mid-run. *First:* read the branch against the default branch and say which
  of the 26 commits still has a subject — that is a reading task, not a merge. **A merge of 245 files that no
  review has read is not the agent's** (`d-5ed7e8-2bb865`). *Estimate:* 2 h to read and report; the merge is a
  separate decision. *Collides with:* `evals/`, and `sources/bundle/tools/bundle.py` where the branch changed it.

  **Found 2026-12-23, and it is worse than a stale branch: one task's fixture is complete nowhere in git.** The task `isolated-copy-not-checkout` teaches that a copy made from the default branch misses what the version control ignores; its reference solution exists to carry a directory the fixture's own ignore file excludes, and **that directory is tracked on no branch**. It survives only as untracked files in one machine's working tree, which is how it was found. On any other machine the naive and the reference solutions behave identically and **the task passes without measuring anything** — the exact failure the task was written to teach, instantiated in the task. The files were copied to this session's scratch folder before anything else; **they are not in git and a clean of that tree loses them.** First act of whoever takes this item: restore them into the task on its branch and add a check that a task's fixture is complete from a fresh clone. The other ten tasks may have the same hole; nothing has looked.
- **`i-5ed7e8-8989a4` · The thirteen spans no harvest has read, sized and planned.** **Re-measured 2026-12-23 with the repaired
  reader: one task of the plan has finished, at 1.6 of its estimate, so the 555 minutes left are about 890 at the
  ratio the plan itself has measured.** The estimate stays as it was made; the ratio is the correction to apply.
  `meta/plans/2026-12-23-the-thirteen-unread-spans.md`. The gather reports them as 383 days, which invites
  ordering the work by length; a probe through the `log` path each carrier file declares counted **134 entries**
  instead, and the ordering inverts: the richest span is the shortest (48 entries in 10 days, more than a third
  of the whole back catalogue), while the two longest hold 18 and 5 between 43 and 53 days. **This repository's
  own span cannot be read at all**: its session log begins on 2026-11-24 and the span ends on 2026-11-23, so the
  period predates the practice, and the honest outcome is writing it off rather than harvesting 199 commit
  messages. Twelve carrier sessions remain, each one that carrier's own to run, with its candidate list shown to
  the owner before anything is written. *Collision:* each carrier's `harvested_through` and `harvested_gaps`.
  *Estimate:* 555 minutes over eight tasks, uncalibrated for a harvest session — which is what task 4 of the plan
  is for.

- **`i-5ed7e8-a33a53` · The question composer carries the *review more* answer, not only the guard that refuses
  without it.** Second occurrence, counted: the guard was written because a session asked four of its own questions
  without it (`d-5ed7e8-88a181`), and on 2026-12-22 it refused three more from a session that had the rule loaded
  and enforced. A rule broken with the rule loaded is a rule on the wrong rung: the guard catches it after the
  message is composed, costing a turn each time, where the composer could never emit one without it. **Fourth
  incident, 2026-12-23**: the hook refused one more, in the first batch of questions a session composed, with this
  very item open and the rule loaded. Four incidents across three sessions is no longer a habit to watch; it is the
  argument for the rung. *Collision:* `bundle.py hook question` and whatever composes a question message.
  *Estimate:* under an hour.
  **Counted 2026-12-23 over this machine's transcripts: twelve firings in 127 questions, about one in ten, which makes it the most-tripped rule in the whole system** — more than the entire guard (`meta/reviews/2026-12-23-where-the-friction-actually-is.md`). It has been carried as a second, then a fourth occurrence; it is twelve, and the agent trips it repeatedly *within* one session, which is the repetition the alert literature says destroys a warning. **Promote it: it is the one rule whose fix is backed by a count.**
  **Done 2026-12-29** (`203546a`), after a day held unverified.
  A lane established from the host's own binary, and from `meta/reviews/2026-12-07-secrets-and-agent-software.md`,
  that a pre-tool hook here can rewrite a tool's input, and used it: a decision question with room for another
  answer gets the missing one appended and goes through, and only a question that cannot be repaired — already
  at the host's cap, or a multiple-choice one — is still refused, now with the exact text to paste. That is the
  promotion the item asked for. It was held one day because it had never been run against the host, and a
  repaired refusal that the host ignores is worse than the refusal it replaces — this repository's own
  `a-text-rule-is-not-a-boundary`, arriving on the day it was admitted.
  **Verified 2026-12-29, against the host and not by argument.** A pre-tool hook was wired for one command to
  return `permissionDecision` with a rewritten `updatedInput`; the rewritten command is what ran. The host
  applies a hook's rewritten input, so the repair reaches the dialog.
  **The held item's own reason was wrong, and finding that out was worth more than the item.** It said the
  repaired path could not be tried here because this repository runs its own question guard for that tool. It
  runs both: the installed `ag-core` plugin wires the same tool to **the bundle its own release ships**, and
  that copy stood at 0.0.45 while the tree was at 0.0.48. **The hook a session actually obeys is the plugin's,
  not the working tree's** — so no change to the question, delegate or guard hooks takes effect in this
  repository until a release is cut *and* the plugin updated. The plugin was moved to 0.0.48 at this close.
  The appended answer is now written in the owner's questions language, which the guard's messages already
  were; both read the preference in one place.
- **`i-5ed7e8-15c154` · A figure an agent writes is run through the privacy rules before the line is written, not
  at the commit.** Third occurrence of the same shape, now counted across sessions: the `exact-count` rule refused
  commits on figures the agent had just written, twice on 2026-12-22 alone (a test count in a plan, a cap in a
  decision row and a changelog fragment), after the same surprise on 2026-11-26 and the pair recorded in
  `i-5ed7e8-c7e6b2`'s neighbourhood. The fix already proposed elsewhere — run the rules over a row before it is
  written — answers all of them. *Collision:* the privacy check's callers. *Estimate:* about an hour.

  **Counted 2026-12-23: twenty-nine of about 104 failed build, check and commit runs were privacy warnings on figures the agent itself had just written** — the second-largest cause of a failed check, behind only the tool's own self-measured cells going stale (41). It was carried as a third occurrence. **Promote it.**
  **Mostly already served, and the real gap is elsewhere, 2026-12-28.** The `after-edit` hook already runs the
  privacy check over each edited file and already reports the `exact-count` kind, over every file here since
  this carrier is public; it was verified by running it on a file holding a figure. What it gave back was the
  bare figure and nothing else, which is plausibly why it was not acted on, so each finding now names the line
  and says to reword it as a ratio or an order of magnitude. **The gap that stays open, and it is the larger
  one:** the hook fires on the editing tools, and **a file written through the shell — a heredoc, a stream
  editor, an inline script — reaches the commit unchecked.** This very session wrote most of its files that
  way. Covering it means reading paths out of shell commands, which is a second mechanism and a decision, not a
  fix. A smaller one found beside it: a bare four-digit count in the range a year occupies is read as a year
  and not flagged at all.
- **`i-5ed7e8-a9c026` · Score the card router against a held-out set** (`d-5ed7e8-467666`). The router fires on every prompt and injected on the order of a thousand card citations over sixty days; about 2% were followed by the card being opened, the ten most-cited hold about 70% of the citations and were opened none, and eleven of the fifty-three cards were never cited at all (`meta/reviews/2026-12-22-does-the-card-router-retrieve.md`). Build about thirty real requests from this machine's transcripts, label each with the card that applies — the agent's labels first, marked as its own, the owner correcting only the disagreements — and score hits, misses and declines on requests the index had the vocabulary for. **Superseded in part by `d-5ed7e8-6bf821`**, which removed the router from the prompt hook without waiting for the number; the held-out set is still what would say whether the index's rows themselves are the right ones, and is kept for that. *Collision:* `bundle.py lookup` and the `UserPromptSubmit` hook. *Estimate:* about two hours.
- **`i-5ed7e8-3eb141` · 0.0.45 leftovers, minor.** The second review's minor findings left out of the cut: the parsed "what" phrases stay English inside the Spanish guard messages, and `GUARD_FALLBACK` is English only; a `test_guard` case reading the user's local settings fails when `CLAUDE_CONFIG_DIR` points elsewhere. Also: the close counted five delegates overlapping in one session against a declared three, and the `delegate` hook refused none; find why. **The opposite failure was reproduced on 2026-12-28, and it is the same mechanism read from the other side:** asked for three lanes at once, the hook allowed all three and then refused the next two launches, saying three already ran when one did. Its `pending` list holds a slot from the moment a launch is allowed until that delegate's `SubagentStart` arrives, and **the host fires the hook twice for one launch** — seen on two separate launches in one session, each printing two consecutive running-count lines where one Agent call was made — so each launch consumes two slots of the ceiling and a batch at the ceiling is impossible. The slots clear by themselves after a minute (`DELEGATE_PENDING_S`), which is why nobody noticed: the refusal looks intermittent. *The fix:* a pending slot is keyed, not counted, so a repeated fire of the same launch does not take a second one. This is the first incident with evidence that can be checked again; the 2026-12-01 recollection still must not be counted as evidence. **A second overrun was read on 2026-12-23 from a live-state file of 2026-12-01** — the close there reported four delegates at once against three declared — but it says nothing about this hook, which did not exist until 2026-12-08 (`664a5f4`), and the file has since been deleted, so nobody can check it again. It is recorded as an unverifiable recollection and must not be counted as evidence. What does bear on the question is `meta/blocks.md`: on 2026-12-07 the *host's* own `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` refused a fourth launch, so the first thing to establish is which of the two ceilings is acting. *Collision:* the guard's message table and its tests; the delegate hook. *Estimate:* about an hour.
- **`i-5ed7e8-b14c1a` · Branch protection on the remotes, the firm backstop for `main`.** The guard reads a push of
  `main` in every spelling twelve review rounds found, but each round found a rarer one (a matching push `+:`, a
  `--prune` with globs); the remote's own branch protection, refusing a forced push and a deletion of `main`, holds
  whatever the spelling, now that the agent pushes `main` (`d-5ed7e8-2a5a73`). Setting it is the owner's, on the
  forge, per repository. *Estimate:* minutes per repository.
- **`i-5ed7e8-c23685` · 0.0.44: the automatic flow reaches the carriers, and they ask less.** The review of 2026-12-08 (`meta/reviews/2026-12-08-carriers-flow-and-asking.md`) found no carrier running the session-start hook, their `main` at 0.0.40 or older, rules left from older releases that make them ask, and between about fifteen and four hundred questions per carrier's recent sessions. The owner's answers (`d-5ed7e8-232dd8`, `-5c15bc`, `-d0c281`, `-2cf493`, `-0dae16`) set the scope, on `plan/0.0.44` over `feat/activate-on-arrival` (`d-5ed7e8-254d5b`, which reopens `i-5ed7e8-51f863`): a command that writes the four hooks into a carrier's settings beside its own; the activation offer naming a waiting carry branch instead of the version held when that is older than the tool; a `verify` warning on the stale rules, and each carrier's leftovers rewritten on its carry branch, the deliberate ones listed for the owner; the session start injecting *Where we are* and the hand-off, and warning of an accepted decision a newer one contradicts; the question guard and the one batch in the carriers, the stops counted at the close; `bundle.py prune` in every carrier; the per-message context inventory (A.4); D3, the daily plugin update (`d-5ed7e8-b7b946`); the home's own decisions pruned of superseded, clashing and off-direction rows (the owner, 2026-12-08: "las decisiones solo aumentan y no quiero que se vuelvan excesivas, que se choquen o que no representen la visión del proyecto que ahora buscamos"). Then the cut, the plugin installed from its tag (`d-5ed7e8-708ef4`), and one carry with the merges. *Estimate:* about two working days of agent time, unmeasured against earlier plans.
- **`i-5ed7e8-b4d81b` · `cycle --cut` still ends with "push when the owner says".** Since `d-5ed7e8-2a5a73` the agent
  pushes; the line should name the push as the next step. *Estimate:* minutes, with its test.
  **Found already done 2026-12-28, and the item was the stale record, not the tool.** `6fe688a` had
  changed the line and `CutNamesThePush` pins it; nothing in the tool says "when the owner says". A lane
  sent to implement it reported the premise false and changed nothing, which is the outcome its brief
  named as a success. The cost of the item was the reading, not the work.
- **`i-5ed7e8-d3be83` · Records out of the repositories: where each kind lives.** First item of 0.0.42, walked right after 0.0.41 is cut and carried (`d-5ed7e8-46db3b`). Planned, the owner's observation of
  2026-12-07, paraphrased: move changelogs and general records out of the repositories (a chat channel, for
  example), weighing where each file or record belongs, so that logs stop polluting repositories and causing merge
  conflicts. Measured the same day here: `meta/` is larger than the release, and the roadmap, the decisions log, the
  reviews and the changelog are each touched by a sixth to a third of all commits. A research delegate weighs, per
  kind of record, fragments in the repository, a union merge driver, a records branch or repository, the forge, a
  chat channel and a per-machine store. **First:** the research, then a `decision-review` with the owner, kind by
  kind; nothing moves before. **Researched and measured 2026-12-09** (`meta/reviews/2026-12-09-records-per-kind.md`):
  step a is in 0.0.45; steps b (decisions as files) and c (the roadmap split) conflict most and come first in their
  review, which also considers three ideas from a public ADR skill set: an eligibility filter, a routing test between
  decision, policy and procedure, and a review of a diff against the accepted decisions
  (`meta/reviews/2026-12-09-adr-skills-against-decisions.md`). *Estimate:* research under an hour; the move, a release of its own. *Collides with:*
  the session log, the decisions log, the roadmap and every carrier's own records.

- **0.0.41 · The new direction, all at once** (`d-5ed7e8-c20d99`). The talk's summary and the twelve decisions are in
  `meta/reviews/2026-12-03-ideas-from-a-talk.md`; `MANIFEST.md` carries the direction. Next: the plan, priced, with
  the owner's gates; two figures to confirm in it (the new export cap, the model judge's bounds).
  Parked from the talk's slides (turn 12 there), each with its recommendation, for the owner's batch at the cut:
  a check gamed by an agent that keeps its letter (a home proposal extending the ladder); a deny for a push to `main`
  outside an asked fast-forward, since the irreversible is held by withholding the means; skill descriptions read
  against the phrases a person would say, in the trigger evaluation; principle 7 noting that the host now loads tool
  definitions on demand; D3 reading where an agent wakes (closed: D3 built in 0.0.44, `d-5ed7e8-b7b946`); plugins pinned to a release tag rather than auto-updated (closed by `d-5ed7e8-e1791d`).

- **`i-5ed7e8-c06ecf` · A secret typed by the owner into a dialog, used by path, never seen by the agent.** **Built in 0.0.44** (lane B, `d-5ed7e8-e377bc`: `bundle.py secret`, the admission and redaction hooks); the two personal-settings items below still wait. The owner's idea of 2026-12-07; researched in `meta/reviews/2026-12-07-secrets-and-agent-software.md` §1 (no host offers it; a design: `bundle.py secret ask NAME` opens a hidden-input dialog, writes outside every repository readable by the owner alone, prints the path; `secret run NAME -- CMD`; the guard refuses reading the folder). **Waits on** the owner's decision-review of the design; §3 of the same review compares four mechanisms and recommends a `secret run NAME -- CMD` command in a plugin's `bin/`, with a PreToolUse admission hook and a PostToolUse redaction hook, plus the host's credential mask for HTTP APIs. Two of the owner's personal-settings items wait on it (2026-12-07): wider Read deny rules (every environment file in any folder, the cloud credentials) and the host's subprocess environment scrub. *Estimate:* 3 h. *Collides with:* the guard.
- **`i-5ed7e8-41200f` · What each settings layer holds: one shared format, part of the method.** The owner's note of 2026-12-07 on a repository's local settings file left empty: keep it only for an appropriate use, and define a global, shared format for what goes in the user, project and local settings, proposed as part of the protocol (the blocks template is its likely home). **Waits on** a proposal. *Estimate:* 1 h. *Collides with:* `method/templates/blocks.md`.
- **`i-5ed7e8-a353f4` · Language preferences asked once, stored, and changed with one command.** Done 2026-12-07 (`d-5ed7e8-3e4701`, `d-5ed7e8-ddf99b`, `d-5ed7e8-cd4bf8`): `bundle.py prefs` and the `prefs` skill. Three categories at most, by the owner's word the same day: conversation, questions, documentation.
- **`i-5ed7e8-4d13bb` · The host refuses an agent's push that the owner asked for, and `AGENTS.md` says never hand the command
  back.** Counted: a fast-forward of `main` refused at an earlier session (`meta/archive/roadmap-states.md`), and two on
  2026-12-01/02 — a template's push and six pushes to other repositories' integration branches, each run by the owner
  with `!` after the refusal. The rule and the host disagree, so every incident costs a turn and a hand-back the rule
  forbids. Options for the owner: a permission rule in the user settings allowing a fast-forward push to the remotes
  the owner names (`d-` row needed: it widens what an agent may send out), or the rule reworded to say that a
  refused push is handed back with the exact command. *Estimate:* 15 min either way. *Collides with:*
  `AGENTS.md` §*Rules that are easy to break here*, the global instruction file's same rule.
  **Decided 2026-12-23 (`d-5ed7e8-d27c22`): the owner takes the permission rule.** Three more incidents that day bring it to six — a chained merge-and-push, a bare branch switch, and a push of a merge the gate had already passed. **Waits on the owner and on nobody else**: the host refused the agent both the push and the skill that edits permissions, and that refusal is correct, so this one cannot be closed from inside a session. **Walked and confirmed 2026-12-24** in the three-rule form, with the guard probed to show what stays closed; the three lines are in the decision row, ready to paste into the owner's own settings. **Done 2026-12-24**: the owner applied the three lines, and the whole path was exercised on real work — a branch switch, a fast-forward of the default branch and its push, all three passing with no turn lost, where the six counted incidents had been exactly those three commands. Checked immediately after that what the rules do not reach still refuses: a forced push and a mirrored push still ask, and a commit skipping the hooks is still denied. The gate ran in full before the merge and before the push, as it must now that it carries this alone.
- **`i-5ed7e8-443cff` · Three lows the closing review of 2026-12-01 left, none breaking today.** (1) The trigger eval's listing
  check strips a plugin prefix, so a plugin skill of the same name satisfies it where the project's own was dropped
  (`evals/skills/trigger.py` `session_error`; `judge` strips the same way). (2) The bare-path rule in `release.py`
  reads only whole code spans in the skills, not paths inside a longer command or a link, nor `agents/*.md`, which
  is copied to `.claude/` too; a wider grep finds none today. (3) `SkillPathsCheckedAtHome` now runs the rule on a
  tree, but nothing runs `release.py check` itself against a bare path. *Estimate:* an hour with tests.
  *Collides with:* the trigger harness, `release.py check`. **Done 2026-12-29**, all three. (1) The listing check demands the **bare** name: a plugin's namespaced copy of the same name no longer stands in for the project's own, whose body differs, and the run names the copy it did find. The test that pinned the old behaviour was corrected with its reason. (2) The bare-path rule reads a path wherever it would be followed — inside any code span, however long, and in any link target — and over `agents/*.md` as well as the skills; prose is left alone, since nobody runs prose. It finds none in the tree today, as predicted. (3) `release.py check` itself is now seen to refuse a bare path, planted and removed by the test.
- **`i-5ed7e8-889468` · A backgrounded command reports its wrapper's exit status, not the command's: the fifth incident of the
  shape `i-5ed7e8-602fe4` names, and the first the note does not cover.** 2026-12-29: a test suite was started in the
  background as `<tests> > file 2>&1; echo "exit: $?"`, the harness reported *exited with code 0*, and the suite had in
  fact ended `FAILED (errors=36)`. The zero was the `echo`'s. It was caught only by going to look for the `Ran N tests`
  line instead of trusting the status — the same reflex the filter note asks for, applied by hand. The note and the
  guard's `filtered_check` both read a **pipe**; neither reads a command list, where the status reported is the last
  element's. *What to build:* extend the check to a command list whose last element is not the command whose result is
  being read — an `echo`, a `tail`, a `true` after a `;`. *Guard against:* firing on an ordinary sequence where the last
  command is the subject. *Estimate:* an hour with tests. *Collides with:* `guard_findings` and the filter note.

- **`i-5ed7e8-79b1d8` · The zsh guard let through a command it refuses when replayed: the fourth incident of
  `i-5ed7e8-4cf7df`, the first since the guard was wired.** On 2026-12-01 a command built a list in a loop
  (`L=""; for r in …; do L="$L $S/$r"; done`) and expanded it unquoted (`register . $L`); `register` received one
  path instead of eleven. Replayed afterwards through `.claude/hooks/privacy_guard.py gate`, the same command is
  refused with exit 2, and the project's settings route every `Bash` call through that hook. **It happened again
  at the same session's close** (`U="python3 … usage add"; python3 $U …`), also unrefused. **Why it ran is not
  known.** Wanted: a log line from the hook for each call it lets through, so the next escape can be read rather
  than guessed. *Estimate:* half an hour with a test. *Collides with:* the hook's cost on every command.
  **The instrument is built, 2026-12-28, and the cause is still not known.** Both decision points — the zsh
  lint and the main guard — now append one line per call to a file in this machine's own configuration folder,
  outside every repository and never committed: the time, which guard, the decision, the rule that matched or
  `none`, and the command, cut and passed through the credential redactor. It caps at a quarter of a megabyte
  and keeps one previous file; a failure to write it is swallowed, since a guard that breaks the session is
  worse than one that forgets. **A candidate cause, found while building it and NOT confirmed:** the lint
  returns silently unless it believes commands run under zsh, and it decides that from the shell named in the
  environment it is handed. This machine's login shell is not zsh although its commands run under zsh, so a
  hook process handed the login shell would skip the lint entirely. Checked from a tool shell the same hour,
  the detection answered correctly, so the hypothesis is live and unproven — which is precisely what the log
  now settles, since it records `skipped: shell is X, not zsh` for that case. The behaviour was not changed.
- **`i-5ed7e8-44591b` · Two rulings of the owner before the first minor** (`meta/reviews/2026-11-26-harvest-and-a-proposed-minor.md`).
  *Settled by the owner on 2026-11-26, at the opening questions of the build.* (1) An optional table **does** reset
  criterion 4, against the recommendation: `d-5ed7e8-79ed41`, written into the criterion. (2) The A/B pilot **may** send a
  private carrier's code to another provider as oracle and judge, after a protocol registered in `evals/` with a budget
  cap and only on tasks that carrier's owner approves one by one: `d-5ed7e8-79a26e`. Nothing left open here.

- **`i-5ed7e8-876368` · `release.py check` compares `MANIFEST.md`'s *Today* cells with what it already
  computes.** Counted 2026-11-27: the four measured cells were all wrong at once, the decision that answered it
  (`d-5ed7e8-f5564d`) could only add a date, and **within one day the descriptions cell was a third low again** —
  three skills landed after it was written. The check already computes the export's size and the descriptions
  total for its own budgets, so the comparison is nearly free; the only design question is the tolerance, since a
  cell reading "about 6.9k" must not fail on its exact token count. **Proposed:** each measured cell carries its figure in a form
  the check can parse, and `check` fails when it disagrees by more than its own stated rounding. *Estimate:* an
  hour with tests. *Collides with:* nothing.
  **Done 2026-12-23, and the count that was missing is the reason why:** these cells were **41 of about 104 failed build, check and commit runs — the largest single cause** — and the *same lines* were every one of the eight new privacy warnings, because an exact figure both fingerprints and has zero slack (`meta/reviews/2026-12-23-where-the-friction-actually-is.md`). The open design question was the tolerance; the data answers it. Over fourteen commits the shipped size moved between a few hundred and about nine thousand bytes, while half the last digit of a figure that size allows five hundred, so the cell could not pass even written as `about`. The slack is now **a share of the figure** (`MEASURED_CELL_SHARE`, one percent) for a cell that rounded, an exact cell keeps its slack of zero, and the published caps carry an allowance saying they measure nothing private. **To undo:** drop `MEASURED_CELL_SHARE` from `_cell_figure` and the old rule is back.
- **`i-5ed7e8-49b3cc` · `plan page` emits a whole HTML document where the publishing tool wants a page body.**
  Counted 2026-11-26: twice in one session the rendered page had to be flattened by hand — its doctype, head and
  body wrapper removed — before it could be published, and the second time the page was rewritten from the plan
  instead of rendered at all. The command's own help says to publish the result as an artifact, so the two ends do
  not meet. **Proposed:** a flag that writes the body alone (styles and markup, no document skeleton), and the help
  text saying which form each host wants. *Estimate:* 30 min, 60k tokens. *Collides with:* the plan page's tests,
  which assert the document form.
  **Done 2026-12-28:** `plan page FILE --out HTML --body` keeps the template's styles and the markup inside
  the body and drops the document skeleton; the default is unchanged and the existing tests still assert it;
  the success line now names the flag, and the help says the default suits a file opened in a browser while
  `--body` suits a host that wraps the page itself. Seen red first: the flag did not parse. **Not verified:**
  the output was not published through a real publishing tool, only checked to carry no skeleton.
- **`i-5ed7e8-592937` · A domain word beside a record id fails the privacy check while records are written.** Counted
  2026-11-26: three incidents in one session (decision and roadmap rows naming a kind of loop, a kind of device and a
  controlling role), each reworded by hand after a commit was refused; no earlier entry mentions it. A writer of
  records does not see the rule until the check fails. **Proposed:** `bundle.py id` (or the decision-row writer) runs
  the `id-beside-domain` rule over the row it mints for, before the row is written, and prints the word to replace.
  *Estimate:* 30 min, 80k tokens. *Collides with:* nothing.
  **Done 2026-12-28:** `bundle.py id` now runs both rules over the text it mints for, before the row exists,
  and prints what to reword on standard error. It **warns and does not refuse** — the id is still minted and
  still printed alone on standard output, so a pipeline is unchanged, because refusing to mint would cost
  more than the rewrite it is warning about. Only the two rules the five incidents actually hit are run.
  **What it does not reach:** a row written as a table cell or spanning lines is checked only as the one
  string handed to the command, so the across-lines rule is not run on it. **2026-11-26, still open and narrower:** the owner
  read the whole domain-noun list and took thirty-one ordinary software words out of it (`d-5ed7e8-966ff3`), so
  the `id-beside-domain` rule now fires on far fewer rows. It does not close the item: the same close hit the
  `exact-count` rule twice on its own figures, which is the same shape of surprise from another rule, and the
  proposed fix — running the rules over a row before it is written — would answer both. **2026-12-06, again:** two more
  incidents in one session, both the agent's own figures (a budget constant in code, then an ordinal count in two
  decision rows), each found only when the gate refused the commit; the same fix answers them.
- **`i-5ed7e8-c7e6b2` · A delegated draft of method text broke the rule on the two forms: the second incident.** The rule
  (compression is a build rule on the original; text is never moved out of an original to shrink the release) was
  corrected by the owner on 2026-09-28 and again on 2026-11-26, when a delegated plan of the cut proposed deleting and
  moving text in `sources/` and this session did not catch it. A delegate does not load the owner's standing rules
  unless its brief carries them. **Proposed:** the delegate-brief form in the `brief` skill (T14) carries, for any
  brief that drafts or plans changes to `sources/`, the two-forms rule in one line. *Estimate:* 10 min inside T14.
  *Collides with:* T14.
  **Done 2026-12-28:** a brief whose own text names the originals now carries the rule as one line, and a brief
  that does not name them does not; the skill says so too.

- **`i-5ed7e8-d23f66` · An unattended mode that keeps the normal flow and spends the owner's attention once.** The owner's
  suggestion, 2026-11-26: before leaving, the session asks every pending question at once and starts the plan; a
  question that arises later is parked for the owner's return, never asked while away, and the session continues
  whatever needs no new validation, stopping a task only where its next step waits on a parked answer. The flow is the
  normal one; only the interactions are batched. **Fits:** the `plan` skill (`d-5ed7e8-4b1883`) as a mode, the live
  state (`bundle.py now`, the parked questions surviving a compaction), the question rules (T9), and the owner's own
  standing rule to ask everything before working alone. **Open for its design round:** what counts as needing new
  validation (the guards, the user-visible, the owner's content), how a parked question records the work it blocks, and
  how the return is reported. *Scheduled by the owner on 2026-11-26* (`d-5ed7e8-385da4`): the design round runs
  **inside T18**, once the `plan` skill, the live state and the question rules exist, not before the build.
  *Estimate:* a design round, then about 60 min and 150k tokens inside T18. *Collides with:* T9, T18.

- **`i-5ed7e8-837b2c` · A pilot cohort: which carriers adopt each release first, and serve as the local test beds.**
  *Chosen by the owner on 2026-11-26.* The rule: a carrier enters the cohort on **commits in the last thirty days and
  number of authors**, measured by reading each listed repository, and the owner narrows the set by hand. Eight were
  chosen. **Where the list lives:** the machine's own configuration, in a file of its own beside the carriers manifest,
  never here — a cohort ranked by activity is a description of each repository, which this repository may not write
  beside a carrier id. It is not in the manifest itself because `release.py register` and `release.py carriers` rewrite
  that file with a fixed set of keys (`meta/tools/release.py`, the manifest writer) and would drop any flag added by
  hand. **What follows:** every carrier in the cohort is six releases behind, so each needs the releases carried into it
  before its first harvest; that carry is what criterion 1 of `i-5ed7e8-3e6760` counts. **What it does not give:** they
  are one owner's repositories, so for admission they remain **one source**, whatever their number
  (`sources/README.md`). *Estimate:* the carry, about 15 min per carrier plus each one's own gate. *Collides with:* the
  phase's build, which the owner put first (`d-5ed7e8-12cb12`).

Items still here that 0.0.23 shipped move to *Done* at its close.

- **`i-5ed7e8-7cb101` · Three more routine skills, after the phase on the session.** `carry` (the release into carriers:
  gather, the one table, splice, prune, each carrier's gate, register, align), `review-rounds` (severity rounds with a
  fresh-context reviewer, until only lows, capped), `research` (a dated document, primary sources, each claim's
  strength, readers in parallel). Ranked from a keyword count of the owner's turns (rough, not incidents); each
  repeats a procedure done by hand several times. *Estimate:* about 45 min each; each description needs room in the
  descriptions' cap. *Collides with:* `meta/method/prompt-sync.md` (carry), the close skill (review rounds).
- **`i-5ed7e8-1914cd` · A delegate's isolated worktree begins at an older commit than the branch it was cut from: eight lanes of
  2026-11-25 and -26.** Each started at the remote main or the last pushed head, not at the local branch, and had to
  run `git checkout --detach <sha>` first, which every brief carried after the first time; one lane's `reset` was
  refused and it used `checkout`. Say it once in the method's delegation rule (the brief names the commit to start
  from), or have the merging session push the branch first where pushing is allowed. *Estimate:* one sentence in
  `prompt-sync.md` *Worktrees*, 5 min. **Done 2026-12-29:** the rule now says the brief names the commit a worktree starts from (`git rev-parse HEAD` before the launch), or the branch is pushed first where pushing is allowed, because a host cuts the worktree from the remote main or the last pushed head and not from the local branch. *Collides with:* the coding budget if it went into §*Long runs and delegates*.
- **`i-5ed7e8-33c9b5` · What is left of the intermittent `red-check` verdict: two lows and one decision.** **The
  verdict itself is explained and closed (2026-11-26):** the judged commit's own code built its scratch index as a
  copy of the real one, so git trusted a file changed in the same second at the same size (racy git) and exported the
  old blob, about once in fifteen runs; a later commit had already replaced the copy with an index read from HEAD,
  and `red-check` now remembers a pass by commit, so an old commit is never judged again. Left, low: a test helper
  imported through `sys.path` is not recognised as test support; `shell-check` does not see a loop variable taking a
  quoted list's words; `bundle.py ids` does not flag a roadmap item id cited and defined nowhere (2026-11-26: a hand-off cited an item whose row a refused command never wrote). **A decision for the owner:** the privacy baseline's fingerprint includes the path
  (`d-5ed7e8-af36e9`), so a known line moved to another file, as every close moves the hand-off into the archive,
  reads as new until reworded. Recommendation: keep the path and reword figures when archiving.
  *Estimate:* the two lows, 30 min, 80k tokens. *Collides with:* nothing.
  **All three were real, and all three are done 2026-12-28.** `ids` now warns of an item id cited with no row
  defining it, where a definition is any of the roadmap's own shapes found in a file **or in the history of
  those files** — without the history the check would have added dozens of warnings to every close, because
  the method removes an item's row one release after it ships, and the archives keep those items as prose and
  not as rows. Over this repository's records it gives none, which is right, and it catches the 2026-11-26
  case, where a refused command never wrote the row at all. `red-check` now recognises a test helper reached
  through the import path, which it had been reading as a genuine red and judging a commit a pass on. And the
  shell lint, which already caught the accumulator from the escape it was written for, now also catches the
  loop variable itself taking a word with spaces.
- **`i-5ed7e8-516d7a` · The 0.0.36 plan: the eight decisions of the 0.0.35 walk, task by task** (`d-5ed7e8-5dc49a`). Each task
  lands on its own with its review, by severity (`d-5ed7e8-6db1f7`), and carries its estimate in what is measured:
  agent wall minutes, tokens, review rounds, with the actual written beside it (`d-5ed7e8-9dc00d`). Calibration so
  far: this home's delegations ran at about a tenth to a fifth of their time estimate and near their token one.

  | # | Task | Decision | Est. wall | Est. tokens | Rounds | Actual |
  |---|---|---|---|---|---|---|
  | 1 | The development flow's map in `guide.md`: each step's input, output and closing check | `d-5ed7e8-cbb288` | 20–40 min | 80k | 1–2 | ~10 min main thread; round 1: 4 medium, 3 low (~0.5 min, ~70k tokens); `0685a27`, `da1b5af` |
  | 2 | A carrier's practices into the skills: the plan's dependency table and stop rule, review focus, priced spike; the plan's fresh read; the classified red; a merge-commit hook; at close, rulings promoted, merged worktrees offered for removal, roles, proposed copy | `d-5ed7e8-21f670` | 60–90 min | 250k | 2–3 | ~15 min main thread; round 1 (with task 1's round 2): 5 medium, 4 low (~2 min, ~85k tokens); `1e58405` and the fix |
  | 3 | Re-review by severity, hard stop at five, a fix's own pass (`prompt-bootstrap.md`, §21.4) | `d-5ed7e8-6db1f7` | 10–20 min | 50k | 1 | ~6 min main thread; review shared with 4 |
  | 4 | Estimates in measured units with the calibration shown (§21.1, the bootstrap, the ledger column) | `d-5ed7e8-9dc00d` | 15–30 min | 60k | 1 | ~8 min main thread; with 3: 3 review rounds (2 medium, then 1 medium, then low only, listed), ~1 min and ~55k tokens each; `e2c1f89`, `85d0389`, `09e2a92`, `538099e` |
  | 5 | The spec format (shape B): a template and `bundle.py spec` with tests; then the pilot on a carrier's real feature, which the owner names | `d-5ed7e8-cb0531` | 60–90 min + pilot | 250k | 2 | template and check ~15 min main thread, test first (5 red, then green); round 1: 4 medium, 4 low, fixed test first (the anchor check deferred, low); round 2 pending; the pilot waits on the owner's choice of feature |
  | 6 | The documentation skill and `bundle.py docs fingerprint` and `docs lint`, standard library only | `d-5ed7e8-3a85e8` | 90–120 min | 300k | 2–3 | ~25 min main thread, test first (7 red, then green), lint run on nine real documents (one false positive found and fixed); round 1: 6 medium, 9 low, fixed test first (4 red, then green); low deferred: setext headings; round 2: 9 medium (with task 9's), fixed test first; round 3: 1 medium (step-order key), fixed test first; round 4: 1 medium (a loose list split), fixed with its test beside the fix (red not seen); round 5: 1 medium (lazy numbering), fixed test first (red, then green); round 6, on the owner's word past the cap: none |
  | 7 | `bundle.py usage measure`, per machine, the approval naming its record, a refusal leaving its trace; first trial on three blocked candidates | `d-5ed7e8-7b6df4` | 60–90 min | 250k | 2 | ~15 min main thread, test first (5 red, then green); round 1: 2 medium, 4 low, fixed with tests beside the fix (red not seen); round 2: 2 medium, 2 low, fixed test first; round 3 pending; the first trial waits on the owner |
  | 8 | `meta/tracking/machines.md` and `bundle.py machine`, and the close's step for what lives only on this machine | `d-5ed7e8-5751b6` | 45–75 min | 200k | 2 | ~20 min main thread, test first (5 red, then green); round 1: 3 medium, 4 low, fixed test first (5 more red, then green), ~2 min, ~78k tokens; round 2: 1 medium, 2 low, fixed with tests beside the fix (red not seen); round 3: 4 low, fixed test first; round 4: covered by the whole-branch review and its re-review, no scoped round of its own |
  | 9 | The plan page: `plan.md`'s fixed sections, `bundle.py plan page` on an anonymised template of the layout a carrier wrote by hand, republished at pause, close and on request; it reads task 4's estimate and actual columns | `d-5ed7e8-09facc` | 60–90 min | 250k | 2 | ~25 min main thread, test first (4 red, then green); round 1: 9 medium (lanes, states, ratio, slots, sections, bold, and three in the fix rounds), 10 low, fixed test first (6 red, then green); low deferred: forget's report of dropped measures, a lone `[carrier]` table; round 2: 3 medium, 2 low, fixed test first; round 3: covered by the whole-branch review and its re-review, no scoped round of its own |

  The whole-branch review (fresh context, ~5 min, ~1e5 tokens): 3 medium (the plan template could not hold §21.1's needs, risks, spike, fresh read, tokens and rounds; `skills/README.md` lacked `edit-docs`, the spec and the fresh read; the fresh read's and the estimate's scope read "a large plan" against the decisions' "every plan"), 5 low; all fixed, the tool's ones test first (red, then green); round 2: 1 medium (the close skill still said "a large plan"), fixed (text only, no red possible), checked by a search of the method for the phrase, now absent; 1 low left (the roadmap template's "for a large item" is about items, not plans).

  Then 0.0.36 is checked against the first minor's criteria (`i-5ed7e8-3e6760`). *Collides with:* tasks 1 and 2
  write the same skills, so they run in that order, not at once; 5, 6 and 9 share the template folder; 9 follows 4.
- **`i-5ed7e8-b9628b` · The harvest and update texts leave steps an agent guesses: criterion 2 of the first minor, run on copies.**
  On 2026-11-25 two agents ran a harvest and an update on disposable copies of two carriers, from `prompt-harvest.md`
  and `prompt-update.md` alone; both ended with `verify` passing and nothing of the carrier's own lost, but the
  harvest guessed about ten steps and the update about twelve. About half come from having no one to ask; the text has
  no rule for an unattended run (take the defaults and say so). The rest are gaps. *Harvest:* step 3 says a delegated
  agent writes nothing, while the last rule says never leave a refusal unwritten; no way to tell an old outbox is
  there; no carrier-side way to find a branch holding a later harvest (`gather` is the home's); "the last date read"
  when only the records were read; whether a harvest writes a log entry. *Update:* how the release reaches
  `incoming/` when no home is at hand; whether the live or the incoming procedure is followed; step 4 points at
  `prompt-harvest.md`, which its `Reads:` omits; the decisions migration needs `--migrate --write` and says nothing of
  a log's "open" section; the root-file lines "Phase 4 names" live in another document; `new entry` and `id s` mint
  different ids; nothing for a host other than Claude Code. The owner chose to record them and cut 0.0.36
  (`d-5ed7e8-e09f5f`). *Estimate:* the text fixes 45 min wall, 150k tokens, one round; the re-run on fresh copies
  30 min, 250k tokens. *Collides with:* the update and harvest sessions' token budgets.
  **Text half closed 2026-12-29, by verification rather than by editing.** Every gap listed above was read against the current text, one by one, and the thirteen releases since 2026-11-25 had already answered them: the unattended rule exists and names what it may not decide; an old outbox is named by `verify` before Phase 1; a later harvest's branch and the log entry are both covered; the update's `Reads:` omits `prompt-harvest.md` **correctly**, since the harvest runs in a session of its own and is not loaded by the update; the decisions migration names `--migrate`; the "Phase 4 names" lines are gone; and a host other than Claude Code is addressed where the agent folder is named. The contradiction that mattered — a delegated agent writing nothing against never leaving a refusal unwritten — reads *a delegated agent reports it instead*. **Nothing was edited, because nothing was wrong**; inventing a change to close an item is how a text acquires rules nobody needed. *What is left is the measurement*, not the text: the re-run on fresh copies that would count the guessed steps again and show whether the count fell. It needs two disposable carrier copies and about 250k tokens, and it is the only thing that can prove the gaps closed in practice rather than on the page.
- **`i-5ed7e8-a3a0a1` · Private channels for what does not travel between machines: research, then a pilot.** The owner's
  note at `d-5ed7e8-5751b6`: the manifest, the private-terms list and the agent's local memory never travel
  through a public repository; which private channels could carry them (a private configuration repository, an
  encrypted file, the owner's own sync) is to be researched and explored, then tried as a pilot. Nothing private
  is written anywhere before the owner chooses. *Estimate:* a research round, about 20 min wall and 100k tokens.
- **`i-5ed7e8-151456` · Push and merge what 0.0.34 left on branches.** **Done on 2026-11-25 at the owner's word,
  but for four:** the home's `main` and the tag, the template's `main` and tag, and nine carriers' `main`
  fast-forwarded and pushed; four carriers' harvest branches pushed as branches and not merged, because each sits
  on feature or integration work not yet on `main`, so a fast-forward would carry that work too. Three carriers
  refuse an agent's push in their own settings: their branches wait for the owner to push them. Each merge of a
  pushed branch follows that carrier's own flow. *Estimate:* minutes per carrier, the owner's hands.
- **`i-5ed7e8-cfd663` · What the phase-2 agents changed in carriers' own files, for the owner to read.** A pause rule
  rewritten in one carrier's local override of the close skill and its root file (to the two kinds); an empty
  decision status filled from the commit that wrote the row, in the carrier where the fixed `decisions` first read
  it; a repository settings file given the empty attribution setting; a carrier's audit exempting the docs map the
  close skill names; a root file's note count corrected. Left to each owner, unfixed: a carrier's own pause skill
  that now sits beside the close skill's with no precedence; a carrier that jumped from 0.0.25 with no skills
  section and no researcher; a test importing a package its requirements do not declare, so a fresh environment
  fails; a gate whose ratchet baseline is ignored, so a worktree cannot run it; a gate that checks trailers but
  not the author; a sibling path an audit reads that a worktree cannot resolve. *Estimate:* one read per carrier.
- **`i-5ed7e8-a6b77f` · Split the home's own commands out of the shipped tool, by who runs them.** The owner's
  proposal of 2026-11-24 (`p-7b6ae101bc`): what only the home runs lives in a file of its own that does not
  travel, so a carrier's copy is smaller to carry, to checksum and to keep in step, and the home's half has
  somewhere to grow without charging every carrier for it. This supersedes the next step of `i-5ed7e8-ee9f86`,
  whose count classified by *which file names a command* and returned zero: that measure cannot separate the two,
  because the home's own procedures are themselves described in files a carrier receives and reads. The measure
  that can is which session actually invokes a command, and the one bound taken that day puts the home's
  exclusive code at roughly four to six per cent of the file, with a further five per cent that a call graph
  reaches from no command at all. **Do the measure before the split**, command by command, and review the code as
  it is traced: the owner asked for improvements the export would gain, and a reading that is already walking
  every command is where they will be found. *Estimate:* half a session for the trace and the review, a session
  for the split itself. *Collides with:* `verify`, which checksums one tool; every session file that names a
  command; and the carriers, for which this is a breaking change in the shape of what they hold.
- **`i-5ed7e8-74cbcd` · The gate's own cost is measured, and a redundant check can be retired.** The owner's
  proposal of 2026-11-24 (`p-19e2887fcf`): the gate is the step between finishing a task and closing it, it is
  chained to every commit, and it only ever grows — every incident adds a check and nothing retires one, so a
  rung exists for adding a control and none for removing it. Four gates measured that day ran on the order of a
  minute or two each over suites of several hundred to a thousand tests, and no repository's history shows a
  check ever removed. The work: a counted run over one suite giving, per check, when it was last red and how many
  of its failures another check already catches first; then a retirement rung written beside the addition one.
  Read the literature on test-suite minimisation and on obsolete and flaky tests first, which has standard
  measures for this. Bears on the queued candidate about a gate stopping at its first red step: a check after
  that step is green by omission, so it looks useful and is never exercised. *Estimate:* a session for the
  measurement, and the rung is a paragraph. *Collides with:* the enforcement ladder, which today only adds.

- **`i-5ed7e8-23e94e` · Re-examine the export cap once the changelog can be archived again.** The cap was
  raised to 1,250,000 bytes on 2026-11-24 (`d-5ed7e8-929f2a`) after the alternative — archiving the oldest
  changelog sections into the home — was rejected on a tool defect, `i-5ed7e8-5e0415`, and not on its merits.
  When that defect is fixed the alternative returns: the changelog is 59,339 bytes, about 6% of the release,
  and `proposals/RECEIVED.md` already keeps only the last two releases' verdicts, with the rest in the home's
  ledger, so the shape is proven in the bundle. *Estimate:* nothing to build; a re-reading at the release after
  the defect is fixed. *Collides with:* `i-5ed7e8-5e0415`, which it waits on, and any carrier reading
  `--since` across the archived boundary.

- **`i-5ed7e8-dfae87` · 0.1.0, the first stable release, aimed at this month.** The owner's objective: a stable
  release in October 2026. 0.0.32 stays a patch (`d-5ed7e8-3110f3`) and is the first of the two releases in a row
  that break no format which the minor asks for; **what points at the minor is 0.0.32's own proposals and
  explorations**, the three items below among them. The release that cuts the first minor writes what the layout, the carrier
  file's fields and the tools' command names then guarantee, and the carriers it reaches share one version.
  *Estimate:* the policy paragraph and a migration note, about an hour, at the release that qualifies, plus the
  three items. *Collides with:* `CHANGELOG.md`'s own statement of SemVer §4, and every carrier's `--since`
  comparison.
- **`i-5ed7e8-d6ecfe` · Persistent delegates: an agent kept open that receives tasks one at a time.** The harness
  already allows it (a spawned delegate stays addressable, a listing shows what is active, a fork inherits the
  parent's context), so what is missing is the method: when a warm delegate pays against a fresh one, how state is
  handed to it, what a multi-task brief must carry that a one-task brief does not, how it is closed, and what a
  check could verify. It would let planning be split instead of every task being planned and launched up front, and
  it keeps the context of linked tasks. Researched 2026-10-15 (`meta/reviews/`); the design round with the owner
  comes before any text. *Estimate:* a design round and about half a session to write. *Collides with:*
  `prompt-context.md` §*Long runs and delegates*, which 0.0.32 has just changed for delegates
  (`d-5ed7e8-6069fe`), and the delegate-brief bullet.
- **`i-5ed7e8-023814` · The session proposes the split itself, after a thinking step.** The owner asked for
  parallelising to be something the session offers, not something they have to ask for — and for the method to
  carry the *reasoning* that reaches it, not only the rule. The step, as it worked in practice on 2026-10-15:
  list the remaining work; group it by the **files each piece writes**; split only where those sets are disjoint
  and nothing downstream waits on the piece; say why it is split that way, which model each piece gets and what
  it is expected to cost; name what cannot be split and why (the same files, a generated artefact two pieces
  would rebuild, a step the next one depends on). Three batches ran that way in one session — research,
  bookkeeping, review — and the only collisions avoided were file collisions. What is missing is the method
  text, where it lives (`prompt-context.md` beside delegation, or the plan's own procedure), and a check: a
  session that delegated, with no split stated, is the thing to measure. It belongs with `i-5ed7e8-55e022`
  (cost) and `i-5ed7e8-d6ecfe` (warm against fresh delegates), since the three answer one question — what a
  session spends and on what. *Estimate:* a design round and about half a session to write. *Collides with:*
  the delegation paragraphs of `prompt-context.md` and the batch and ledger candidates already queued.
- **`i-5ed7e8-55e022` · Cost as a principle, with a check.** Today the bundle holds four scattered candidates
  (a delegation priced before it starts, a plan's cost ledger, a remaining budget re-ordering the plan, a board of
  what is active) and no principle. What the owner asks for: optimising tokens, recommending how to shape tasks,
  reading the window and the kind of context available, and treating the launching of agents as a priced decision —
  as one numbered principle with something a tool can measure. Researched 2026-10-15 (`meta/reviews/`).
  *Estimate:* a design round, then a principle and its check. *Collides with:* the principles' numbering, the
  coding session's token budget (about 215 tokens of room), and the four candidates, which the principle absorbs or
  leaves as occurrences.
- **`i-5ed7e8-7e0dd7` · Traditional development and the method in one repository.** A session that uses no agent,
  or uses one without this method, changes files, takes decisions, edits procedures and merges work without minting
  an id, writing a log entry or passing the gate; today that surfaces as a red check nobody can close, or as drift
  nobody notices. The repository must hold both modes without either damaging the other or the method's purpose.
  It is the one item of the three that can break the protocol from outside. Researched 2026-10-15
  (`meta/reviews/`); it builds on the candidate that a convention only one party follows degrades to a suggestion.
  *Estimate:* a design round, then the enforcement change and its check. *Collides with:* the git hooks, the gate,
  `bundle.py ids`, `decisions`, `docs-drift`, the append-only log and the checksum manifest.

- **`i-5ed7e8-f0680a` · Parallelisation only where it lowers cost, measured.** The owner's
  short-term objective, stated 2026-10-15: improve how tasks run in parallel, **bounded to cost
  optimisation** rather than to speed. So the pilot's question is not how many agents can run at
  once but which splits pay for themselves — a delegated reading on a cheap model against the same
  reading done in the main thread, with the price quoted before the launch and compared after.
  *Estimate:* unknown until the cost pilot (`d-5ed7e8-5b183e`) has numbers; this item is its
  acceptance criterion. *Collides with:* the cost pilot, which it scopes.
- **`i-5ed7e8-be0f54` · A plan proposes decisions, prices risks and measures before executing.** The
  owner's second objective, same day: more autonomous **plan generation** — the agent proposes the
  decisions a piece of work needs, names its risks, and measures what it can before executing — on
  the condition that the plan is always shown for validation and follows the standing guidelines.
  The autonomy asked for is in the *preparation*, not in the execution: the owner was explicit that
  continuous supervision has worked better than autonomous work (see the same day's close), so what
  this item buys is a better-prepared decision, not an unattended one. *Estimate:* a procedure and
  a skill change; the measuring half is the expensive part and is where the plan earns its keep.
  *Collides with:* the planning documents a carrier keeps, and the pre-review the long skills open
  with.

- **`i-5ed7e8-36d9b1` · `user-walk` reaches its trigger gate.** 0.0.31's eval left it at a lenient fire of 0.58 and the owner's own words at 0.29, its cases taken by a debugging and a brainstorming skill that ask to run first, a
  longer description gaining nothing (`meta/reviews/2026-10-09-trigger-eval-and-audits-0.0.31.md`). Try a routing line in a carrier's root file (what a person does or meets in the app goes to `user-walk`, which opens with its pre-review), measured with the same cases. *Estimate:* an hour and a run of about ten minutes.
  *Collides with:* the root file's budget, the `user-walk` description.
- **`i-5ed7e8-6cf312` · `bundle.py new entry` refuses a missing log in one line, and the home names its session
  log.** **Half done on 2026-11-24:** this repository now names its session log, and the file exists with its first entry. The other half stands and is worse than recorded — asked to write into a log that does not exist, the command does not refuse in one line, it raises an unhandled error and prints a traceback. Today it raises a traceback; the home keeps its hand-offs in `meta/archive/roadmap-states.md`, which the
  close skill's step 3 does not know. *Estimate:* an hour with a test. *Collides with:* `new entry`, the close skill.
  **Found already done 2026-12-28, and the record was what was stale.** `9331e02` (2026-11-25) made the
  command refuse in one line and a test covers it; checked again from the main checkout against a log path
  that does not exist, it printed one line naming the missing log and what to do, and exited 2 — no
  traceback on any path tried. The hand-off half was deliberately **not** put in the close skill: a path
  that belongs to one repository must not ship to every carrier, so it is stated in this repository's own
  `AGENTS.md` map instead.
- **`i-5ed7e8-307d02` · Carriers stop re-checking the release's internals in their own audits.** Six carrier audits
  re-check the index and note layout that `bundle.py verify` owns, and each layout change breaks them all. Offer
  each carrier, at its next update, to drop those checks and rely on `verify`; or ship a documented,
  stable `bundle.py knowledge-check --json` they can call. *Estimate:* a proposal in 0.0.31, then one change per
  carrier at its update; small each. *Collides with:* six carriers' audits and their tests.
- **`i-5ed7e8-7d64ee` · A user guide to activating each process in any language, and a `next` skill that advises
  the session's next actions.** Designed with the owner in a decision walk (`d-5ed7e8-7c51a7` to
  `d-5ed7e8-befd29`): `method/guide.md` in four blocks, each entry its intent phrase, command or paste box, what
  happens and its cost; `method/skills/next/SKILL.md` reading git, the hand-off, the last log entry and the
  seconds-long checks, then three ranked actions with *review more* opening the full menu. **Still to write:** the
  trigger eval's cases for `next` and the other skills in several languages, in the pilot carrier. **A local copy of `next` sits at the owner's user level until 0.0.31 is installed there: delete it
  then**, since it is a derived copy that goes stale. *Estimate:* about a day, with the trigger cases.
  *Collides with:* `skills/README.md`, `install-skills`, the skill trigger eval.
- **`i-5ed7e8-fca056` · Cursor and Copilot support: the bundle writes and checks each assistant's surfaces from
  one source, and its efficacy is measured with their CLIs.** Scoped by the owner (`d-5ed7e8-0ff9eb`): research in
  0.0.30 (`meta/reviews/2026-10-08-cursor-copilot-support.md`). **Levels 1 and 2 shipped in 0.0.30 as experimental**
  (`d-5ed7e8-1e7a9a`, superseding `d-5ed7e8-0ff9eb`): the capability table corrected, the bootstrap neutral,
  `bundle.py surfaces` generating and checking Cursor's and Copilot's copies of `.claude/rules/` and `.claude/agents/`
  and Copilot's pointer. **Left:** the six canaries the document lists (does the Cursor IDE read `CLAUDE.md`, do
  Claude-format hooks run in the Cursor CLI on Linux, does Copilot load both a `.claude/agents/` and a
  `.github/agents/` agent of one name, …), then hooks for the surfaces that lack the import; `memory-diff` and `turns`
  for the other assistants' stores; a review bot's file, if the owner uses one; each carrier's migration of its
  hand-written rules, at its update; two limits the home's own copies show: the researcher's Claude model and its hook do not carry
  over (Cursor inherits the session's model, and `readonly` may stop its `curl` downloads, leaving it the fetch tool),
  so it is cheaper and fenced only in Claude Code. The home lists both assistants in `surfaces` since 2026-10-08.
  Level 3: an adapter per CLI in `evals/harness.py`, the same Claude model, a fresh home per trial, pilot-12's three
  tasks; Cursor documents no cost per run. *Blocked for level 3 on the owner:* installing both CLIs, a key and a
  token, and each account's terms for automated runs. *Collides with:* every carrier's update (a migration of its
  hand-written rules, compared with their sources first), `install-skills`, the reviewer's template, and the
  harness.

- **The adversarial review of initialisation, the method and the bundle's organisation (2026-10-02).**
  `meta/reviews/2026-10-02-adversarial-review.md` holds the evidence, the findings and the settled
  design answers. The redesign runs in phases, one release each at most, and a phase that its pilot
  shows costs more than it saves stops there. Phase 0, a user-level profile of the maintainer's standing
  rules, is done outside the bundle: it is personal, so it never enters `.agents/`. The phases and the
  items beside them:

- **`i-5ed7e8-578c22` · Trigger evals for `decision-review` and `user-walk`, and for `close` after its
  trigger change.** 0.0.27 shipped both skills and changed `close`'s triggers (a push is no longer one;
  the close is offered before a push that ends a plan) without a trigger eval. Run `evals/skills/trigger.py`
  in a pilot carrier with held-out phrasings in the owner's own words: fire at least four in five, misfire at
  most one in ten; near misses "execute the plan", "write tests for this function", "push", and a plain
  bug report (which must not fire `user-walk`); and check that a
  general brainstorming skill does not shadow `decision-review` on a request to review an existing spec.
  *Collision:* the skills' descriptions, which every carrier's `LOCAL.md` may override. **Runs before 0.0.30 and again after it** (`d-5ed7e8-07da79`).
- **`i-5ed7e8-54cb3f` · Act on the research of 2026-10-05** — **decided 2026-10-05** for 0.0.29, one per turn (`d-5ed7e8-bb201c` to `d-5ed7e8-ef5760` in `meta/decisions.md`): 2, 3, 4, 5, 6 and 7's tool changes applied; **1 deferred** until pilot-9's index arm and a reviewer pilot (the reviewer has room for about three more notes); still open: bring the cost profile script into `evals/` (it is not on this machine), re-weigh `i-5ed7e8-1ac328` against `i-5ed7e8-16b90a` (the update sessions and the method's size are the bigger lever), leave and document the published attribution lines in the three carriers that hold them (from the machine that has them), and run the trigger eval (`i-5ed7e8-578c22`); on 2026-10-07 the index pilots and the trigger eval were set before 0.0.30,
  and what lives on the other machine moved to `i-5ed7e8-61171e`. Each was a decision for the owner, each
  priced in its document under `meta/reviews/2026-10-05-*.md`:
  1. *Index shape* (`index-scaling`): make `INDEX.md` the lookup alone and move the phase guide to a generated
     `PHASES.md` (reviewer from about 6.6k to 3.7k tokens), measured through pilot-9 and a reviewer-only pilot; no
     topic slicing yet.
  2. *Cost* (`bundle-cost-in-sessions`): the prediction of `i-5ed7e8-a437c6` held (about 1/60 in sessions that
     consult the bundle, 1/75 overall); bring the profile script into `evals/`, re-weigh `i-5ed7e8-1ac328` against
     `i-5ed7e8-16b90a`, and decide whether `report` keeps chars/4 (about 1.4× low for bundle text).
  3. *Review evidence* (`review-panels`): narrow the offered review's evidence sentence; a proof per finding; each
     review records confirmed findings, tokens and minutes; the per-area candidate's gap restated; the experiment.
  4. *Long runs* (`long-runs-and-delegates`): the delegate subsection, one line in `prompt-sync.md`, three lines per
     brief; keep the machine awake during long meta-sessions.
  5. *Timing* (`timing-in-the-gate`): the note's threshold paragraph and one paragraph in principle 18.
  6. *Published trailers* (`attribution-in-published-history`): leave and document, or rewrite per repository with
     the procedure; a method note; `check-local` checks the attribution setting and the hooks path.
  7. *Triggers* (`skill-triggers`): `trigger.py`'s changes and the eval protocol, with the owner labelling the
     ambiguous cases.
- **`i-5ed7e8-94f262` · Review the method changes published on one carrier's evidence (0.0.26 and 0.0.27).**
  Each is marked *one carrier's evidence* in `.agents/CHANGELOG.md` and `meta/tracking/history.md`: keep it
  where a second carrier's entries or harvest show it acting, rework it where they show friction, withdraw
  it where nothing used it. *When:* at the next release that takes in harvests from carriers on 0.0.27. *Not
  triggered in 0.0.30* (2026-10-08): no carrier's harvest was taken in; it waits for 0.0.31's.
  *Collision:* the coding session's budget, if any is withdrawn from the session loop.
- **`i-5ed7e8-3a8f87` · Redesign phase 2: bases for verify, commit and state-review, and an audit
  library v1.** The three procedures every carrier rewrote by hand become bases; the structural checks
  carriers keep re-implementing (document paths, decision enforcers that resolve, a research index,
  planted-failure coverage) become a small library a carrier's audit imports. *Collision:* phase 1's
  install command; each carrier's audit. **Next after 0.0.30** (decided 2026-10-07): six carriers now carry their own commit, verify and state-review skills to draw the bases from.
- **`i-5ed7e8-46b707` · Redesign phase 3: the router, brief and lookup, and budgets measured by a
  pilot.** **The router landed 2026-12-01 and is not what this item described.** A generated block
  cannot route, because the request exists only at run time; `bundle.py lookup` is a command a session
  runs, it declines rather than always answering, and the reviewer subagent is its first population
  (`d-5ed7e8-1a2fd5`, `-8adf4d`, `-afac23`, `-3f3016`, `-16523a`). `bundle.py brief` landed at 0.0.39.
  What is left of this item is the budgets set by a pilot, which still has no credentials here. The new budgets are set by a pilot's
  measurements, not predicted. *Collision:* `i-5ed7e8-1ac328`, the main thread's cost.
- **`i-5ed7e8-4a5e6d` · Redesign phase 4: the method jobs as skills, and the reference split.**
  Harvest, update and bootstrap become skills that load only their own steps; the shared reference
  splits so a session reads what its job needs. *Collision:* `i-5ed7e8-0ae753`, `i-5ed7e8-705aa8`.
- **`i-5ed7e8-f542de` · Redesign phase 5: the bootstrap interview, optional skills and hooks.** The
  interview of `i-5ed7e8-2aabb5` as a skill; optional skills named as seams a third-party skill
  plugin fills only if installed, its version recorded in `carrier.toml`; hooks offered, never required.
  Skill evals are allowed as a capped exception while the efficacy studies stay paused. *Collision:*
  `i-5ed7e8-0d9b6a`.
- **`i-5ed7e8-211d11` · A faster intake lane for proposals at the home**, in parallel with the phases.
  The second-repository bar holds most proposals indefinitely; a lane for method changes and
  extensions with counts, decided per release, keeps the queue moving without lowering the bar for new
  notes. *Collision:* `i-5ed7e8-3e6760`.
- **`i-5ed7e8-408166` · The privacy check sees an identifier beside a description.** It matches nouns
  line by line, so a carrier id placed next to a description of that carrier's findings passed it in a
  public file; the review caught it, and history was rewritten. Flag any carrier id within a few lines
  of prose about a carrier, and plant that case in its tests. *Collision:* `i-5ed7e8-1e9567`.
  **Half stale, and the half that was real is done, 2026-12-28.** A nearby rule already existed, but its
  window was the previous line and the current one, so the recorded leak's own shape — an id, a line of
  something else, then the description — still passed. The window is now the current line and the two before
  it, within one paragraph, a blank line resetting it, and a pair is reported once, on the line that completes
  it. **Measured over every tracked file before it was called done: the widening adds no new warning at all**,
  the kind's count staying at one; a window of four would make it two and of six, three. The window lives in
  one named constant. **Still open, and it is the owner's:** the nearby rule only warns, so an id near prose
  about a carrier still passes the commit gate — only the same-line rule fails it. Whether that one should
  fail too is a decision, not a fix, and a wider window is worth nothing if its warnings stop being read.
- **`i-5ed7e8-5df552` · A topic slug for proposals that extend a method file.** A proposal that extends
  a method file takes the file's name as its slug, so `intake` collapses every such proposal of a release
  into one candidate per file (eight to `prompt-bootstrap` at 0.0.26), and a refused one is recorded under
  that name; 0.0.26 recorded them by id by hand. Give `propose` a topic slug beside the file, and have
  `intake` key on it. *Collision:* the proposal format, and every carrier's harvest.
- **`i-5ed7e8-3e6760` · What makes a release productive: the criteria for the first minor release.** *Kept by the owner on 2026-10-07:* 0.0.30 ships under its own number, with everything pending; 0.1.0 is the first monthly release that meets all five, each checked at the cut. Today criterion 3 fails (the pilots measure about ×2.1 to ×2.3) and 0.0.30 resets criterion 4 (a `log` field in `carrier.toml`). How the bundle is
  used decides what "ready" means: every coding session in every carrier loads its root line and, on a
  change that touches state, a contract, data, security or verification, the index and its cards; each
  carrier harvests before a release; the home gathers, releases and carries. So a release is productive
  when a carrier can take it and forget about it, and the first minor release (`0.y.z` with y above zero) is cut only when all of these hold, each
  checked, not asserted:
  1. **The loop has turned for real.** At least two carriers have gone through harvest, gather, intake,
     splice and prune in real meta-sessions, over two consecutive releases, with no proposal lost or
     taken in twice (`meta/tracking/received.md` against each carrier's history).
  2. **The procedure is followed without guessing.** A harvest and an update run by an agent from the
     written method alone, on a copy, end with `verify` passing and no step the agent had to invent.
  3. **The cost is known where it is paid.** `i-5ed7e8-a437c6` has measured the bundle's share in real
     sessions, and the pilot tasks cost at most twice the unaided arm on the non-trivial tasks
     (`i-5ed7e8-1ac328`), with every discriminating task still passing.
  4. **The layout held.** One full release with no change to the files a carrier owns
     (`carrier.toml`, `proposals/`, `incoming/`). **An optional field counts** (`d-5ed7e8-79ed41`): 0.0.37's
     `[red_check]` table restarted the count, so the earliest release that can meet this one is the first whose
     predecessor changed none of those files.
  5. **Nothing open that loses data.** No finding of an adversarial review of the carrying tools left
     open that can lose or duplicate a carrier's record (`i-5ed7e8-d3ee51`).
  Until then every release is `0.0.z`, where any release may change what a carrier depends on, and the
  changelog says what a carrier must run. *Collides with:* nothing.
- **`i-5ed7e8-1ac328` · Cut the main thread's cost of a consulting session below twice the unaided one.**
  0.0.23 was tagged at ×2.34 on the non-trivial tasks (pilot-8, `evals/REPORT.md` §4.10), past its own line
  of ×2.3, by the user's decision. **Where the extra goes** (pilot-8, per non-trivial trial, estimated from
  the recorded usage): about half is new context written to the cache, nearly all of it the whole
  `knowledge/INDEX.md` read to reach one or two cards; about three tenths is output (more reasoning, more
  tests, a report about three times longer); the rest is re-reading that context every turn. The neutral
  task, which no card concerns, read the whole index too. The literature says the same of agents in
  general: reads are most of the tokens, models cannot predict their own cost, and estimating the scope
  first and widening it only when a check fails cuts cost sharply (`sources/references.md`, *Cost and
  scope*). **The plan, registered in `evals/PROTOCOL.md` before any trial:**
  1. *Triage first* (after the E3 pattern): before reading anything of the bundle, the author writes one
     line: the change's weight (`trivial`, `normal`, `irreversible`), which of the five triggers it touches
     and which cards it expects to open. Trivial, or no trigger: nothing is opened. The line is what makes
     the triage checkable afterwards.
  2. *A lookup by code instead of the index:* `bundle.py lookup <actions>` prints the one to three cards
     whose *about to do* rows match, each with its claim in one line (a few hundred characters instead of
     the index's 23 thousand), generated from the cards' frontmatter. `knowledge/INDEX.md` stays, for
     browsing; the author widens to it, or to a full note, only when a card's check fails or its boundary
     is unclear here.
  3. *A short plan, as its own arm:* for a normal or irreversible change only, five lines at most — the
     files, the cards and the checks it will run. The literature suggests a precise specification cuts
     tokens; whether a self-written one pays for itself on tasks this small is what the arm measures.
  4. *pilot-9*, the design of pilot-8 (same model, isolation, two repetitions, a new seed): arms
     `minimal`, `bundle_v23b` (the released wiring, as the baseline), `bundle_v24a` (triage and lookup),
     `bundle_v24b` (with the plan); the six tasks, plus two new ones whose graders `harness.py check` sees
     fail and pass: a normal change no card concerns (the triage must open nothing) and a change across
     several files (where a plan could pay). New columns in `evals/cost_smoke.py`: characters read from the
     bundle against the repository, the overhead in tokens as well as the ratio, the report's length, and
     the triage's calibration (the weight it wrote against the diff's size, files touched and turns).
     About the cost of pilot-8, a few dollars at list price.
  *Predictions, written before it runs:* `bundle_v24a` costs at most ×1.5 of `minimal` on the non-trivial
  tasks (refuted above ×1.8) and keeps every discriminating task passing (refuted by any miss); trivial
  tasks stay within ×1.2; on the no-card task it opens no card and costs at most ×1.2; `bundle_v24b` costs
  no more than `bundle_v24a` on the multi-file task (refuted above ×1.2 of it). *Decision rule:* the
  cheapest arm that keeps every discriminating task passing becomes the wiring of the release; if none
  beats `bundle_v23b`, the release changes nothing and says so. *Waits on:* `i-5ed7e8-a437c6` for how much
  it matters; the proposals release first. *Collides with:* the INDEX template, `render_index`, the coding
  budget, the bootstrap's Phase 4 line.
- **`i-5ed7e8-ef066e` · Review the hand-written boundary of the twelve notes whose section is prose.**
  The card of 31 notes quotes their own bold lead-ins; twelve had none, so a `boundary:` was written for
  them, once, by the session that migrated them (listed by `grep -l '^boundary:' sources/notes/active/*`).
  *Waits on:* the user's review. *Collides with:* nothing but those fields.
- **`i-5ed7e8-543516` · Publish the release page for each tag**, with its CHANGELOG section, so a reader
  who does not clone sees what changed. *Waits on:* a machine with the forge's CLI, or the web.
- **`i-5ed7e8-688897` · Residuals of the 0.0.22 and 0.0.23 adversarial reviews, none of which can lose a carrier's record.**
  From `i-5ed7e8-d3ee51` (`d-5ed7e8-c11cbb`), each reproduced there (the `verify --release` one was already fixed by 0.0.2x and is pinned by a test since phase 1; `install-skills` over a hand edit fixed in phase 1, though a `SKILL.md` whose line endings git converts to CRLF no longer matches its hash and is refused): a refused-files list that can never be complete; the YAML subset proven against PyYAML only by
  `check_yaml.py`; a converted carrier's own links to moved files (its gate catches them); the banner in a `.md` opening
  with an unclosed thematic break and after a shebang's encoding line; the session loop's steps 3 and 4 citing full
  notes; the working invocation's `Reads:` not reaching the *Done* checklist (over the coding budget). From the 0.0.36 adversarial review: `install-skills` overwrites a hand-edited `SKILL.md` that keeps its banner, which `verify` flags only before the install. *Estimate:* the
  first and the banner, 20–30 min wall, 80k tokens, one round; the text ones wait on the budget. *Collides with:* nothing.
- **`i-5ed7e8-d65a4c` · An `applies_if` precondition per note, naming where its fact is usually
  found.** No pilot trial read the file that held the decisive fact; agents applied the principle by
  default, which is also how the one over-application happened. A precondition with where to look
  should turn applying by default into looking. *Prediction:* more trials read the decisive file, fewer
  over-apply; *refuted if* the reading rate does not rise. 0.0.23 shipped the field and the card's
  *Applies if* line, filled for four notes; the others wait. *Collides with:* the card columns.
- **`i-5ed7e8-8236cb` · Make `AGENTS.md` the root artifact of the method.** The artifact list in
  `method/prompt-context.md` names a root `CLAUDE.md` as the source, puts the per-change log under
  `.claude/logs/` and skills under `.claude/skills/`, while the layout survey, *Three agents, one
  source*, and this repository treat `AGENTS.md` as the source and the logs as assistant-neutral
  documents. *Collides with:* artifacts 1, 3 and 5, the bootstrap's checklists, and every carrier's
  `Reads:` lists that name those headings. **Scoped for 0.0.30** (`d-5ed7e8-6d16cd`): artifacts 1 and 5 and the bootstrap's checklists, the coding session saying "root file", the log named by the `log` field with its default kept. Measured on 2026-10-07: no `Reads:` list and no carrier names those headings, and the skills path it lists is already right. *Scope done in 0.0.30, unreleased (2026-10-08):* artifacts 1 and 5, the bootstrap's checklist and Phase 3, and the session loop saying "the root file". Left outside the scope: principles 1, 2, 4 and 5, the first-pass summary, the ids paragraph, the audit's header, the adoption table and the harvest examples still say `CLAUDE.md` (about a dozen lines of `prompt-context.md`), left for 0.0.31 by the owner on 2026-10-08.
- **`i-5ed7e8-d4f710` · Review overlapping notes as principles.** **The owner's direction, 2026-11-26 (`d-5ed7e8-caf7f3`):** complementary cards are merged into one with several boundaries, as part of the cleanup. The efficacy pilots found that
  removing one note did not remove its principle: agents used `merge-by-shared-fact-not-shared-shape`
  in place of `derived-over-chosen-identifiers`, and `order-writes-by-failure-residue` in place of
  `retry-over-irreversible-effect`. A verdict on every overlapping pair (merge, supersede, or keep both
  with the mechanism that separates them), made in `sources/notes/`. 0.0.23 shipped the `principle`
  field and named these two pairs' principles, keeping both notes of each; the verdict to merge or
  supersede is still open. *Collides with:* the index and area tables, and the experiment's ablation,
  which should remove a principle, not a file.
- **`i-5ed7e8-08c9f7` · Update the layout survey for the shared `.agents/` namespace and the assistants
  it omits.** At least one assistant now scans `.agents/skills/` in every directory, and a dependency
  tool uses `.agents/` with a manifest and a lockfile; the survey (`sources/layout.md`) compares three
  drafts and misses both. *Collides with:* the survey and `prompt-context.md`, *Three agents, one
  source*.
- **`i-5ed7e8-3fa5c5` · A release cadence.** The method moved through about two dozen versions in
  one week, each needing a meta-session, and one carrier already trails. Batch releases on a cadence.
  The discard half of this item is closed without a discard: by the user's decision of 2026-09-25
  nothing leaves the queue by age, and the generated ledger `meta/tracking/INDEX.md` keeps every idea
  already met in view, so a meta-session does not create it again. *Collides with:*
  `meta/method/prompt-sync.md` §*The cycle*.
- **`i-5ed7e8-973bd7` · Run the cheapest queued experiments** in `meta/tracking/experiments.md`, one
  per note that has none. *Collides with:* the notes' `confidence`, which moves in both directions.
- **`i-5ed7e8-705aa8` · Clean up the duplicated prose that remains in the method.** The worked
  examples are still long, and a few rules are still restated in more than one prompt. *Collides
  with:* the `Reads:` lists, which name exact headings. **Scoped for 0.0.30** (`d-5ed7e8-9f3502`): only rules restated in more than one prompt; long examples wait for `i-5ed7e8-16b90a`, which keeps every original whole. *Scope done in 0.0.30, unreleased (2026-10-08):* `meta/reviews/2026-10-08-duplicated-rules.md`; three restatements removed from evaluate, four disagreeing copies fixed, and the three disagreements the owner decided (`d-5ed7e8-1f2a69`, `-f12c89`, `-8e6a07`) applied.
- **`i-5ed7e8-13a8be` · Keep the private-terms list of each machine complete.** `bundle.py
  privacy` checks the names in `~/.config/agent-guides/private-terms.txt`, which never travels; a
  private name missing from it is caught only by the generic rules. *Collides with:* nothing in the
  bundle; it is the one list that must never enter it. Each machine's owner adds the names of private
  repositories, organisations, products and people.

## Later

- **`i-5ed7e8-2991ac` · Guard edits move from ask to deny with a draft (`d-5ed7e8-c343b6`).** **Closed 2026-12-07** (`d-5ed7e8-9d47c0`): the owner kept *ask* for good. Before that: the owner chose deny, with the agent writing a draft in an ignored folder and the owner applying it in one command, and kept the ask for now. **Reopens when** the owner says so; the guard hook's ask on Bash writes to a guard becomes a refusal in the same change. *Estimate:* 30 min. *Collides with:* the guard hook (`d-5ed7e8-5cedf9`).

- **`i-5ed7e8-17f776` · Topic-based export, deferred (`d-5ed7e8-66e39b`).** The export stays whole. **Reopens when** the `seen_in`
  field (`d-5ed7e8-ab488f`) shows a topic whose occurrences sit in one domain with two or more independent sources; then a
  carrier declines a topic in its `carrier.toml`, never by inference from its domain. *Estimate:* 45 min, 100k
  tokens. *Collides with:* nothing.

- **`i-5ed7e8-cd4d28` · `privacy --commits` and `--tracked` can excuse a quote with the working tree's own text.**
  A WARN only. *Estimate:* about an hour with a test. *Collides with:* the `quote` rule.
- **`i-5ed7e8-8fd079` · `align` still stops on a malformed carrier id, and skips the name-collision check for
  missing paths.** A hand-edited id stops it; the collision check is not applied to a path with no bundle.
  *Estimate:* about an hour. *Collides with:* `B.workspace`.
- **`i-5ed7e8-33d69a` · The cut measures the export before `set_version` and `build`.** Also tidy `manifest_problems`'
  unused `export_cap` and the `release()` docstring. *Estimate:* under an hour. *Collides with:* the cut.
- **`i-5ed7e8-91dfa5` · `export --replace`: `copyfile` follows a symlink at a listed destination path.**
  *Estimate:* about an hour with a test. *Collides with:* `export --replace`.
- **`i-5ed7e8-551b78` · `install-skills`: the skip logic lives in two places, and "an installed copy is kept" is
  said of a hand-written `SKILL.md`.** *Estimate:* about an hour. *Collides with:* `install-skills`.
- **`i-5ed7e8-198d1a` · `new entry`: the exactly-half boundary is untested, and the message should say "another
  language or format".** *Estimate:* under an hour. *Collides with:* `new entry`.
- **`i-5ed7e8-754e07` · `prompt-sync.md` Phase 2's intro also gates what is carried, yet sits in Phase 2.**
  *Estimate:* minutes of prose. *Collides with:* the cut.
- **`i-5ed7e8-0abe37` · The suite prints argparse usage for `test_bundle.py`'s `run("digest", ...)`.** Output noise,
  pre-existing. *Estimate:* minutes. *Collides with:* nothing.
- **`i-5ed7e8-16b90a` · Compress the method's release by build rules over its full originals, with a
  preservation check.** Planned after the cost release (0.0.24 went to proposals, `i-5ed7e8-13ff46`). The original is never cut: parts marked in it as rationale,
  example or history (with Markdown comment markers) are left out of the release by the build, and a check
  fails if any imperative sentence, numbered rule, `Reads:` list, paste block or heading a `Reads:` names is
  missing from the release. The markings follow an inventory made by code and approved first. Grounded in
  `sources/references.md` (SkillReducer). Its precondition, the method's originals in `sources/` with a release the build generates (`i-5ed7e8-c8b508`), shipped in 0.0.23, so it waits on nothing; it goes before `i-5ed7e8-1ac328` (`d-5ed7e8-4a03d2`). *Collides with:* the budgets.
- **`i-5ed7e8-e8dc2c` · Measure release 0.0.22 against its written predictions.** Its cost half ran as
  pilot-6 on 2026-09-28 (`i-5ed7e8-c4b9c7`, *Closed by measurement*); the efficacy half stays paused with
  `i-5ed7e8-0d9b6a`.
- **`i-5ed7e8-0d9b6a` · Measure whether the bundle changes what an agent does, and whether its
  content is the cause.** Five exploratory pilots are in the home repository's `evals/REPORT.md`: the
  cost overhead is established, a content effect is seen on few tasks and is not significant. Paused by
  the user's decision of 2026-09-25: the bundle proceeds on the literature and the pilots, and every
  change carries a written prediction. The confirmatory run waits on new tasks by another author,
  ablation by principle, and boundary tasks at distance. *Waits on:* a budget and the user's decision;
  it will measure the packaging that ships then (0.0.22 or later), not v21. *Collides with:* every
  packaging change, and the notes' `confidence`.
- **`i-5ed7e8-bf5663` · Measure whether carrying the bundle changes general performance, on tasks
  nobody chose to suit it.** The protocol is the home repository's `evals/PROTOCOL-general.md`, draft 2.
  Paused with `i-5ed7e8-0d9b6a`. *Waits on:* a budget cap, forecasts and the freeze, now of a version
  tag. *Collides with:* the default routing to the knowledge index, which 0.0.22 changed (it is
  consulted only when a change touches state, a contract, data, security or verification).
- **`i-5ed7e8-6c2aff` · Log which bundle files sessions read, locally, and prune what no session
  opens.** A hook that records only paths inside `.agents/`, in a file never committed, aggregated by
  the harvest; a note no session opened over many sessions is a candidate to merge or retire. *Waits
  on:* 0.0.23's phased session, which changes what is read.
- **`i-5ed7e8-bc5867` · Re-state the key rules at the boundaries of a session's phases**, instead of
  trimming the prose that hooks and the tool enforce. Reformulated 2026-09-28: a factorial study found no
  effect of a configuration file's size, position or structure, and adherence falling with every function
  generated in the session; and frontier models now hold far more simultaneous instructions
  (`sources/references.md`). The phases of `i-5ed7e8-863fb1` are where rules are re-stated. *Waits on:*
  `i-5ed7e8-863fb1`, and the adherence count of `i-5ed7e8-c4b9c7`.
- **`i-5ed7e8-a2f016` · Measure adherence to each directive of the working invocation from transcripts.**
  First counts in pilot-6 (`evals/cost_smoke.py`): the trigger was followed on every trivial trial; a check
  was named in the final report in only a quarter of the other trials under either wiring. A finer count
  (which card's check ran) waits for the phased session's review, which records it.
- **`i-5ed7e8-ca6ce3` · Evaluate MADR for decision records** — **closed 2026-10-05**: done, more widely, by
  the decision-record review (`meta/reviews/2026-10-05-decision-records.md`, rows in `meta/decisions.md`),
  carried to 0.0.29 by `i-5ed7e8-1bc188`. It did not wait on `i-5ed7e8-8236cb`, which collides with artifacts
  1, 3 and 5, not 6.
- **`i-5ed7e8-bf017b` · Scope decision rows by path when a log outgrows one read.** The ADR practice of
  naming the paths a decision governs, so an agent opens only the rows its change touches (declined for now,
  `d-5ed7e8-c59752`). *Reopens when:* a carrier's log passes a few hundred rows and a session is seen not to
  read it whole, or a harvest finds a decision broken because its row was not read.
- **`i-5ed7e8-7425a6` · Signed release tags.** `SHA256SUMS` shows that a copy is the release it says it
  is, not who published it. *Waits on:* a second person publishing releases.
- **`i-5ed7e8-aca224` · A host-side record-id and renumbering check in every carrier's audit.**
  `bundle.py ids` checks record ids for format, prefix and duplicates; each carrier's audit should
  call it over its own records, and check that principles, artifacts and phases are never
  renumbered. *Waits on:* one carrier adopting it first.

- **`i-5ed7e8-d60fb0` · One external benchmark run at a frozen tag (`d-5ed7e8-d47ee1`).** 60 post-cutoff
  SWE-rebench tasks, two repetitions, `minimal` against the release, through the harness framework installed outside
  every repository, with an adapter written here; capped per sitting, images pruned. *First:* its own protocol in
  `evals/`, registered before any trial; the owner checks the subscription's terms for automated runs and creates
  the token. *After:* 0.0.30, so the frozen tag carries its cost levers. Plan: `meta/reviews/2026-10-07-benchmark-measurement-plan.md` §4.

## Blocked outside

- **`i-5ed7e8-9bb815` · Seventeen proposals already received keep being offered, because three carriers have not
  pruned.** Counted at the 2026-12-29 gather: of the 26 proposals the carriers offered, only nine were new. Eleven
  and five come from two carriers still at 0.0.32, and one from a carrier at 0.0.45; all seventeen were taken in at
  0.0.46 and are waiting for `bundle.py proposals --prune` in the carrier that wrote them. **Nothing is at risk** —
  `intake` skips a proposal already in `meta/tracking/received.md`, so none can be taken in twice — and nothing here
  can fix it: a proposal is its carrier's, and this repository writes into no carrier. What unblocks it: each of
  those three carriers running its own prune in its own session, which for the two at 0.0.32 is the same session
  that would finally adopt a release. Until then every cycle will announce a number about three times the real one,
  which is itself a reason to read the *new* count rather than the offered count.

- **`i-5ed7e8-cc4f16` · Six carriers on this machine, outside the folder this carry reached, are still at 0.0.40.**
  The owner chose the ten of one folder for 0.0.41's carry; the others follow their own review routes. What unblocks
  it: the owner's word to carry them, from a meta-session where they are open.

- **`i-5ed7e8-88cd88` · One carrier's 0.0.34 update is spliced and verified but not committed.** Its gate is red
  on a concurrency test that fails about three runs in four on its own last commit, in a clean export with no
  splice, so the update did not cause it; the commit rule forbids committing on red. The splice, the prune, the
  refreshed skills and the changelog entry are uncommitted in its harvest worktree. What unblocks it: the test
  fixed first, or the owner's word for a red commit marked as such. Carriers registered below 0.0.34 and not on
  this machine are reached from the machine that holds them.

- **`i-5ed7e8-9a72da` · The method has never been validated against a carrier of another owner.** Every carrier of
  this bundle belongs to one owner, so agreement between carriers on a method rule measures the reach of that
  owner's global instruction file, not the rule's generality (`d-5ed7e8-5663c8`). Seven queued method rules rest on
  that agreement alone. What unblocks it: a repository of another owner running the method, or a measured effect of
  one of those rules in a single carrier. *Estimate:* nothing to build; it is a fact about the evidence, re-read at
  each admission. *Collides with:* `sources/README.md` §1 and every method candidate's *Lacks*.

- **0.0.31 carried to three more carriers on 2026-10-09** (the owner named them; each on its 0.0.30 branch with `main` merged in, then fast-forwarded to `main` and pushed). All three are registered and aligned (one's feature branch took `main` by a merge). Each update was then finished with the owner the same day: root-file wiring (`usage brief`, principle 15, the guide), decisions logs migrated to the Status column with the check in each gate, permission rules per 0.0.31 (two needed the owner's authorization to edit a settings file), `/next` run headless, and four proposals harvested from one carrier for the next intake. The rest of this machine's carriers (nine, two with no bundle on disk) wait until the owner names them.
- **`i-5ed7e8-61171e` · The other machine's checklist: what its next session does first.** `git pull --tags`; carry 0.0.29
  (then 0.0.30) to the carriers only that machine holds and to the three it shares with this one, whose newer work is
  unpushed there; bring the cost profile script into `evals/`; leave and document the published attribution lines in
  the three carriers that hold them; add to that machine's user-level instruction file the four conversation lines
  added here on 2026-10-08 (record ids with a name table; interaction designed as a flow with the owner; delegation
  priced, on the cheapest model; findings reported as they fall). *Blocked on:* a session on that machine.

- **`i-5ed7e8-b83f16` · Offer the current release to the carriers not reached.** At the close of 0.0.26,
  every carrier but two stays on 0.0.25 (`meta/tracking/carriers.md`): the release reached only the
  ones the owner named. At the close of 0.0.25,
  one registered carrier was found on no branch of any repository on the machine that ran it. Each gets
  the release from a session where it is open, or through its own `incoming/`, converted by hand first if
  its release has no tag, as 0.0.24's changelog says; then it adds the three root-file lines of the
  bootstrap's Phase 4 and installs the reviewer. *Blocked on:* a session with it open.
  **At the close of 0.0.29** (on the second machine), not reached: three carriers whose newer work is
  unpushed on the first machine, three the owner left out of that session after their review, and every
  carrier only the first machine holds. **At the close of 0.0.30**, none was reached: the owner deferred
  phase 2. Which carrier is which lives in each machine's local manifest, never here. **On 2026-10-08** the owner
  carried 0.0.30 by hand into one carrier: registered at 0.0.30 from its bundle branch, whose pull request is
  unmerged, so its integration branch holds no bundle yet and `align` over the manifest names it as not
  aligned with the branch that holds the bundle (`i-5ed7e8-e44264`, done).

**At the close of 0.0.33**, none of the 23 carriers reachable on this machine was spliced: the owner
  deferred phase 2 so the cut would land the same day, and the release is carried to them in the session that
  also carries 0.0.34. Two carriers hold a bundle older than the one before last — one on 0.0.25 and one on
  0.0.26 — and neither records an obstacle: nobody opened a meta-session over them. one repository holds a
  release and has never minted a carrier id, so it is not a carrier and offers nothing; another has the bundle on
  two branches that were never merged while its integration branch advanced two months without it, so `gather`
  reads no bundle on disk for it. Both wait on the owner. Every carrier only the other machine holds
  is reached from there, with its own session. *Blocked on:* a session with each open, and for the last two, the
  owner's word.

## Closed by measurement

- **`i-5ed7e8-25fd85` · `lineage` is not left unwritten by an update; closed 2026-11-25 by reading.** Every one of
  the sixteen carriers spliced to 0.0.34 records `0.0.34` with the home and the day: `proposals --prune` appends
  it, and the phase-2 report that raised the item read the field before the prune ran. No carrier lists 0.0.33,
  which is correct: none took it apart from 0.0.34.

- **0.0.22's wiring, summary before note, keeps normal tasks at most ×1.5 of `minimal`** (`i-5ed7e8-c4b9c7`, predicted
  in `.agents/CHANGELOG.md` [0.0.22]): **refuted** by pilot-6, 2026-09-28, at ×2.8 [2.0, 3.3] over four
  tasks. The trivial-task half of the prediction held (×1.0). Kept so the same packaging is not proposed as
  a saving again; what replaces it is `i-5ed7e8-1a57cc` and the phased session.

## Done

- **0.0.48, 2026-12-24: cut, tagged `v0.0.48`, pushed and carried.** The release the queue paid for. It began as
  an empty one — the session's only change, `release.py candidates`, lives in `meta/` and never ships, so a
  carrier adopting it would have received a changelog entry announcing a command it does not have. That was said
  rather than cut (`sources/README.md`: no empty releases), and the content came instead from the queue: **five
  notes admitted**, the oldest waiting since 0.0.20 — a batch read is unordered; untracking a committed secret
  fixes nothing; a fix at the call site leaves the others; a contract test checks the value the receiver sees;
  copy is read in its rendered company. Each was read against the five admission steps by the release itself, as
  the method says it must rather than taking the proposing harvest's word, with its literature cited and its
  evidence stated as it stands — two of them say plainly that they rest on one occurrence. **The command shipped
  the day before was found wrong while being used on them**: it offered method candidates the second-repository
  relief, which is a knowledge candidate's alone, since for a method candidate the owner's own instruction file
  is the common cause; its count fell from 128 to 86. One carrier took the release and verified at once.

- **0.0.47, 2026-12-24: cut, tagged `v0.0.47`, pushed, and carried to two carriers.** Five changes, all of them
  things a carrier needed soon. **Three unblock carriers directly:** a machine-written digest no longer fails the
  privacy check, so proposals written against a release stop being held back at their own gate; a splice leaves
  the carrier's installed skills current, which thirteen of fourteen carriers had to repair by hand one release
  earlier (**zero of two needed it this time**, the fix seen working on its first real carry); and an activation
  writes the `permissions` and `attribution` blocks the method prescribes, or prints them literally where the host
  refuses that file, instead of wiring the hooks and reporting itself complete. The other two: the close opens and
  ends in a **verdict** rather than a list of checks that passed, and **an edit of a guard is judged by its
  direction** — a change that only adds to `.githooks/` passes, everything else asks (`d-5ed7e8-c525eb`). Two of
  the five were reported by a carrier adopting 0.0.46; one of those two was already fixed here the same week, by
  the same defect striking this repository's own proposals. Not carried: the fourteen carriers of 0.0.46 still
  hold that carry unmerged on its branch, and stacking a second on it is worse than waiting for their own session.

- **0.0.46, 2026-12-23: cut, tagged `v0.0.46`, pushed, and carried to fourteen carriers.** Scope: twenty-four
  changes — the compound-command guard and its twenty-seven messages completed and pinned by a test; the
  stale-release refusal naming the files to add; a rounded *Today* cell held to a share of its own figure; the
  admission rule for a second repository of one owner; the plan reader repaired twice; `decide` and the decision
  page; ten candidates admitted, five of them principles that had waited as long as 0.0.33. **148 proposals the
  release lists as received were pruned** from the fourteen carriers, each carry on its own
  `chore/agent-guides-0.0.46` branch and pushed, its gate and merge left to that repository's session
  (`d-5ed7e8-d8dd95`). Not reached: two carriers holding uncommitted work that was not the session's, one whose
  name the manifest does not resolve, one with no bundle on disk, and six holding no proposals. Three measurement
  documents were written the same day — where the friction actually is, what is known about guardrails, and what
  should leave the scripts — and the first of them refuted the premise the day's work had been running on.
  Sessions `s-5ed7e8-dd7e0d` and `s-5ed7e8-22596e`, in this machine's log store.

- **2026-12-09: 0.0.44 cut and carried to the thirteen carriers open on this machine (`d-5ed7e8-9e13d3`,
  `d-5ed7e8-104a17`, `d-5ed7e8-3d6506`).** Seven lanes (five planned, two added by the owner from carriers'
  proposals), one fresh review round, the cut, the plugin from its tag, and a carry by three delegates: every carrier
  holds 0.0.44 on a pushed branch, twelve merged and pushed (one after its full gate), one held for the owner's
  unfinished work on it. One carrier's proposal held back at intake was withdrawn at the owner's word. The
  introduction was rewritten on the owner's observations and an animated talk built from it.

- **2026-11-26: two items phase 1 finished but left in *Next*, found at the next session's start**: `memory-diff` from a worktree (lane B, `9331e02`) and the update and bootstrap reads trimmed (lane A, `5924e91`). The items, whole:
  - **`i-5ed7e8-11e17f` · `memory-diff` from a linked worktree reads the repository's memory.** It reads the
    worktree's own, empty, folder; `--memory` is the workaround. *Estimate:* an hour with a test. *Collides with:*
    `memory-diff`, `close`.
  - **`i-5ed7e8-0ae753` · Trim the update and bootstrap sessions.** The update's `Reads:` names
    `prompt-context.md` §*Which document to run*, which pulls in two subsections it never uses (about 700
    estimated tokens); the bootstrap states the minting instructions twice; `knowledge/OPEN.md` is about
    half of a harvest's load. *Collides with:* the `Reads:` lists and `report --check` budgets.

- **2026-11-25: fifteen *Next* items found done, obsolete or closed by the triage** (`meta/reviews/2026-11-25-next-triage.md`, phase 1 task 1), moved here whole:
  - **`i-5ed7e8-2ebcee` · A command that carries a push is refused whole, and the writes in it never land.** **Done 2026-11-25 in 0.0.35:** the close skill and `prompt-sync.md` spell the push as a step of its own.
    Second occurrence on 2026-11-24: a push chained after a check was refused by the host's permission
    classifier, and the same push alone went through. The root instruction file already carries the rule —
    never put an edit in the same command as something a permission rule may refuse — which means the rule is
    text, and text is the ladder's weakest rung. What would hold instead: the close and the release procedures
    spell the push as its own step, so no agent composes it; and where a repository has a command that runs the
    gate and commits (`i-5ed7e8-bd65a0`), that command never takes a push. *Estimate:* a line in each
    procedure, about twenty minutes. *Collides with:* `i-5ed7e8-bd65a0`, whose shape this constrains.

  - **`i-5ed7e8-9ef5d1` · A voluntary, anonymised path for usage evidence to enter a record.** The owner's ask of
    2026-11-24. The standing rule is that usage data stays on its machine and only a generalised figure the owner
    approves enters a record. That rule has no procedure behind it, so in practice nothing ever enters: on the day
    it was raised, four weeks of local usage data were read, produced a picture of how the work actually goes, and
    **not one figure of it reached any record**, while *a measurement nobody has run* is the blocking reason on
    eight of the fifty-four oldest candidates. The rule is not wrong; what is missing is the step that lets it be
    obeyed and still used.
    **The shape, to be designed with the owner one decision at a time, not written straight out:** the tool already
    holds the local store, a consent level, a retention and a `brief`. What it lacks is a step that takes a
    question — *how often does this happen, over what* — and returns an answer already generalised to a ratio or an
    order of magnitude, with the raw figure shown only to the owner, who then approves or refuses it entering a
    named record. Three things that decide whether it works: the generalisation must happen in the tool, not in an
    agent's prose, or the rule relies on the thing it is guarding against; the approval must name the record the
    figure enters, since a figure approved once is not approved for everywhere; and a refused figure must leave a
    trace saying a measurement exists and was withheld, so the candidate's *Lacks* stops claiming nobody has run
    one. Whether a second machine's figures may be combined is its own decision, and the answer is probably no
    while each machine is one person.
    *Estimate:* a design round with the owner, then about a session to build with tests. *Collides with:* the
    standing rule itself, which this makes executable; `usage`'s consent model; every candidate whose *Lacks* is a
    measurement; and the privacy check, which must still fail on a figure that identifies anything.

  - **`i-5ed7e8-a98470` · The decisions check counts what it means.** **Done 2026-11-24**: the count now reads twenty-nine, with the agent's own nine on their own line. Two faults, found by using it on
    2026-11-24 (`d-5ed7e8-2f51c2`). A row whose status is `superseded by` or `deprecated` still counts as
    unconfirmed, though its reason is history and no person will ever be asked for it: six of forty-four. A row
    decided by an agent can never clear, because its reason is an agent's by definition, while the status column
    already says `· agent`: nine more. So fifteen of the warnings name nothing anyone can act on, and a count
    that cannot reach zero stops being read — the same failure as a warning on standard error that nobody looks
    at. The fix: skip superseded and deprecated rows, and report the agent-decided ones as their own line rather
    than inside the same number. What is left is the rows a person accepted whose reason a person never gave,
    which is what the warning was for. *Estimate:* about half an hour with tests, including one that a
    superseded row stops counting and its successor starts. *Collides with:* `release.py check`'s own output,
    which several closes quote by its totals.

  - **`i-5ed7e8-ee9f86` · Count what of the carrier tool a carrier never runs.** `tools/bundle.py` is 276,091
    bytes, 27% of the release and its single largest file, and nobody has asked which of its commands a carrier
    invokes. The question is the owner's, put on 2026-11-24: content whose only reader is a session that already
    has a home open costs a carrier nothing to lose, which is not the same as reading it from the home over a
    network — a carrier has no route to one and must not need one. So the work is a count, not a change: for each
    command, which session's file names it, and whether any of them is reachable without a home. Only then is
    there a decision to put. **Counted the same day** (`meta/reviews/2026-11-24-carrier-tool-commands.md`), and
    the answer is no: of twenty-five subcommands, none is named only by a file that exists in a home. Every command
    with a mention in the home's own method also has one in a file a carrier reads by itself, and the single command
    no method file names at all is run by the home's pre-push hook, which does not ship. So there is no home-only
    content in the tool by name, and that share of the release is not a saving. What the count does not show:
    whether a carrier runs everything it names, and whether home-only code hides in shared helpers, which are
    attributed to no command. A second, independent count the same day confirmed the verdict and
    corrected the first one's line figures, which measure dispatch blocks and understate the size of a command
    several times over; both are recorded in the review. Neither pass asked who actually *runs* a command, as
    against who names it, and a count by that measure could still find a home-only class. *Left:* nothing to
    build; the item closes at the next cut. *Collides with:* nothing.
  - **`i-5ed7e8-57358a` · Remove the product-noun check and its list.** **Done 2026-11-24**, except the changelog line, which belongs to the next cut's section. Decided by the owner on 2026-11-24
    (`d-5ed7e8-aa5d67`, superseding `d-5ed7e8-e0a56e` and `d-5ed7e8-4f76c8`), who asked whether the ban was
    wanted at all. Delete `meta/product-nouns.txt`, the `product_nouns` and `_product_cues` helpers, the cue
    problem they raise, and the tests that cover them; say so in the changelog, since a carrier's audit may
    expect a build to fail on such a cue. What replaces it is nothing: generality is step 2 of admission, which a
    person applies, and a product name that would identify a carrier is the privacy check's. *Estimate:* about
    twenty minutes with the tests. *Collides with:* `_note_problems`' signature, which several callers pass
    `nouns` into, and the changelog line that announced the check. It also closes `i-5ed7e8-6155a1`, which asked for the
    same check to stop false-positiving on punctuated and short nouns: the item was removed from *Later* when the
    check went, and its text is in the history at the 0.0.33 cut, kept here so nobody proposes it again.

  - **`i-5ed7e8-26a753` · The worktree's environment rule gains the exception its own note supports.** Decided by
    the owner on 2026-11-24 (`d-5ed7e8-381ef9`, superseding `d-5ed7e8-05fcd3`). Today the rule forbids a fresh
    environment inside a worktree outright and has every such result reported unproven; the note admitted at
    0.0.33 holds, on hermeticity literature, that an environment built for the copy is the better answer wherever
    it can be afforded. The rule becomes: build it where that is cheap and reproducible, and the result is proven;
    otherwise use the main working copy's and say the result is unproven. The two places that carry the rule — the home's
    sync method and §*4. Verify*, which is what a carrier reads — are rewritten together, and the note gains the
    cross-reference. *Estimate:* a paragraph in each, about half an
    hour, plus a line in the note. *Collides with:* every carrier update that reports a gate's result, since the
    word *proven* now means different work in different repositories and the report must say which.

  - **`i-5ed7e8-25ecc8` · `usage` drops a `.gitignore` beside its state folder.** **Done 2026-11-24**, with a test that a file symlinked out of the tool's folder leaves no `.gitignore` behind it. Decided by the owner on
    2026-11-24 (`d-5ed7e8-011bc5`, superseding `d-5ed7e8-eb2c2f`): the first write creates a `.gitignore` holding
    `*` in the tool's state folder, so a home folder that is itself a working tree cannot commit the usage data.
    The write there stays allowed and the warning stays, since it is still worth saying; what changes is that
    ignoring it no longer leaks. *Estimate:* about half an hour with a test that the file is created once, is not
    rewritten over a hand edit, and that the data is ignored by a repository rooted at the home folder.
    *Collides with:* nothing in the release; the tool's own tests of the refusal path.

  - **`i-5ed7e8-8b542b` · `bundle.py ids` resolves a note slug cited in a tracking table.** **Done 2026-11-24, and not where this item said:** a carrier holds neither the tracking tables nor the note sources, so the check lives in the home's own `check`, not in the tool every carrier runs; and it reads only rows that claim a note was admitted, a naive pass having left seventy-eight slugs unresolved that are rightly not files. Today `ids` checks the
    format of record ids and catches a decision cited and defined nowhere, but a **note slug** written into a
    tracking table is read by nobody: it is prose to the tool. On 2026-11-24 two slugs were written into the
    history table as admitted at the release being cut, from memory, and neither existed; they were plausible in
    form and in subject, and were found by a later search rather than by any check. The table is what the next
    release reads to know what was admitted, so an invented slug there is carried forward as fact. Every slug in
    those tables is mechanically resolvable: it names a file under the notes folder, in one of the three states,
    or a row of the queue. The check is therefore cheap and exact, and it is the `lacks` of the proposal this
    session wrote (`p-75679cf56f`). *Estimate:* about an hour with tests, and a first run that will probably find
    older slugs the tables already carry. *Collides with:* the tables' own retired and refused rows, whose slugs
    name files that no longer exist under any state, so the check needs the retired folder and the refused history
    in its resolution set before it can be made to fail a commit.
  - **`i-5ed7e8-5e0415` · `changelog --since` answers for a version it no longer holds, silently.** **Done 2026-11-24.** Asked for a
    version older than the oldest section the file still carries, it returns what it has and exits zero, saying
    nothing about the gap. A carrier two or three versions behind would therefore receive an answer that looks
    complete and is not, and the agent reading it has no way to tell. Found on 2026-11-24 while weighing whether to
    archive the oldest changelog sections to stay under the export cap; the archiving was rejected for this reason
    and the cap was raised instead (`d-5ed7e8-929f2a`), so the defect is now the only thing standing between the
    bundle and that option. *Estimate:* about half an hour with tests: name the oldest version held, and exit
    non-zero when the requested one is older than it. *Collides with:* any carrier update session that reads
    `--since` to decide what changed, and the archiving option this defect currently blocks.

  - **`i-5ed7e8-045188` · A delegation's estimate is written down before the launch.** **Eight pairs counted on 2026-11-24**, the first set this repository holds: every estimate was too high, the bounded read-only ones by ten to fifteen times, the editing one by about six, the reviews by five to fifteen. The direction is consistent, which is what makes it correctable; the pairs are in that day's session-log entry and in the local usage store. Counted, not remembered: the
    symptom appears twice, once in an earlier hand-off ("a large plan's estimate") and once on 2026-10-15, when
    three research agents were announced at 120–200k tokens and 15–25 minutes each and cost 19k, 55k and 69k in
    about a minute — **2.5× to 4× out**, and the announcement itself exists nowhere written, so the pair that would
    have calibrated the next one does not exist. The fix is the cheap half of `i-5ed7e8-55e022`: the estimate goes
    in the message that launches the batch *and* in the plan's ledger, and the actual is written beside it when the
    agent returns. *Estimate:* a line in the method and a column in the ledger, under an hour. *Collides with:* the
    cost ledger and board candidates already queued, and `i-5ed7e8-023814`.
  - **`i-5ed7e8-2a2e86` · A partial gather waits for the remaining carriers before intake.** Four
    carriers were harvested and closed on 2026-10-15 and offer **44 proposals** between them (17, 17,
    6 and 4); the owner holds at least one more carrier whose harvest comes separately, so the intake
    is deliberately **not** run: the pending state is the proposals themselves, committed in each
    carrier and reported by `gather` as waiting, and `gather` is read-only and repeatable over the
    full set. Verified at the time: every one passes the gathering step's privacy check, none held
    back. Worth knowing before the intake: three of the method proposals restate instruction lines
    this roadmap already records under *Blocked outside* for another machine (ids with a name table,
    the interaction designed as a flow, a delegation priced on the cheapest model) — they arrive with
    reasoning and evidence rather than as news, and the release decides whether that is enough to
    make them notes. *Next session's first step:* re-run `gather` over every carrier the owner names,
    including the one still to be harvested, and only then give the one table its verdicts.
    *Estimate:* the gather is minutes; the verdicts are the work. *Collides with:* nothing, while the
    intake is not run; a release cut before it would simply not carry them.
  - **`i-5ed7e8-b8c4b2` · The privacy check's false positives on the home's own prose.** **Done 2026-11-25 in 0.0.35,** every recorded shape with a test that the leak beside it still fails; the five allowances already written stay. **Two more on 2026-11-24, so eight over three sessions:** a decision id beside the ordinary English word for a working copy, reworded, and one beside a figure in a record. Four in one session, each worked around by rewording: a domain noun used as a unit of length beside a record id failed twice; a later release number read as a dependency pin failed once; a commit hash of digits only, and a regular expression's repeat count, warned as exact counts. **Two more on 2026-10-15, in this release's own records** (`d-5ed7e8-5663c8` beside the English word *debt*; the host's public minimum version after *requires*), and by the owner's instruction they are allowed in place with `privacy-allow` and their reason rather than reworded again — **this item is the debt, and the owner has asked that the rules themselves be fixed in a later release**, not that each occurrence be dressed around. Two were also reworded the same day (a bundle version after *cuts*, a word read as a domain noun), so the count now stands at six failures over two sessions. *Estimate:* about two hours with tests: skip a domain noun used as a unit after a number, a version after `release`, `requires` or `cuts`, and a hex hash. **A second gap found the same day:** in a table row the documented placement (the marker on that line) cannot be written at the end of the line, because the column check then counts an extra column, and the marker is not read if any backtick follows it — so it has to go inside the last cell. Both belong in the fix. *Collides with:* the rules' tests, which must still fail on a real leak, and `bundle.py decisions`' column count. <!-- privacy-allow: this item's own id beside the English word debt, the very false positive it records; allowed by the owner on 2026-10-15 -->
  - **`i-5ed7e8-780330` · In an isolated worktree, version-control calls go in plain separate commands.** The host
    refuses a compound command, a `-C` or `cd`, a variable where an option may stand, or any text naming git in a form it
    cannot verify; a script written to a file runs. Say it once in the method's worktree rule. *Estimate:* a few lines.
    *Collides with:* `prompt-sync.md`, the `close` skill.
  - **`i-5ed7e8-cc0b86` · Queue the experiments the five other new 0.0.27 notes name.** Only two of the
    seven admitted notes had their experiment queued in `meta/tracking/experiments.md`. *Collision:* none.
  - **`i-5ed7e8-d3ee51` · Close the residual gaps the adversarial review of 0.0.22 left open.** **Closed 2026-11-25** (`d-5ed7e8-c11cbb`): `note-state` made to check before it moves, in 0.0.36; the seven other residuals moved to `i-5ed7e8-688897`. Two rounds
    fixed every blocking finding; still open, each reproduced: a release's own `incoming/*.md` is not
    flagged by `verify --release` (it is never copied, so low); the list of refused configuration and
    instruction files can never be complete; the YAML subset agrees with PyYAML only as far as
    `check_yaml.py` in CI proves it; a carrier converted from the old layout may keep its own documents
    pointing at files that moved (its own gate catches them). The *card* false positive was fixed in 0.0.23.
    Left open by the adversarial review of 0.0.23, each reproduced and none reached by a current file: the
    banner goes in as a heading in a `.md` whose first line is a thematic break with no closing `---`, and
    shifts a Python encoding line after a shebang; `note-state` moves the file before the principle check
    refuses, so a refused move is left half done; the steps 3 and 4 of the session loop still cite full notes
    as background; the working invocation's `Reads:` does not reach the *Done* checklist it asks to be run
    before every report (older than 0.0.23; adding it costs the coding session more than its budget allows). *Collides with:* `bundle.py`, `release.py`, their tests.

- **`i-5ed7e8-c0341d`, 2026-11-25: the usage state folder honours an `XDG_STATE_HOME` the user set on macOS too**,
  so the three tests that steer it pass on this machine; a new test pins both platforms.

- **0.0.34, 2026-11-25: cut and tagged `v0.0.34`, spliced with 0.0.33 into fifteen carriers and the template on
  their own branches, nothing pushed.** Its scope: the harvest of this machine's carriers (90 proposals, 72
  occurrences added, 15 queued), one note boundary narrowed, six tool fixes with tests seen to fail first, the
  two-kind pause, the product-noun check removed. Sixteen carriers aligned. Session `s-5ed7e8-c1ada9`.

Entries older than two months are in [`archive/roadmap-done.md`](archive/roadmap-done.md).
