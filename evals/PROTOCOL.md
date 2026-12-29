# Does the bundle change what an agent does? — experiment protocol

**Pre-registration for roadmap item `i-5ed7e8-0d9b6a`.** This file is written, and committed, before any
confirmatory data exist. Every later change is appended to *Deviations* with its date and reason; nothing
above that section is edited after the first confirmatory trial runs.

This directory is not part of the bundle. It lives at the repository root, does not travel to carriers,
and is not listed in the bundle's `SHA256SUMS`.

## The question

The bundle claims that its knowledge notes change an agent's decision where the textbook answer is wrong.
Three controlled studies of repository context files found no reliable gain in task success and a cost
increase of about a fifth (Gloaguen et al. 2026, arXiv 2602.11988; Khatri 2026, arXiv 2607.27250), or an
efficiency gain with correctness unmeasured (Lulla et al. 2026, arXiv 2601.20404). One ablation found
curated skills no better than length-matched irrelevant text (arXiv 2607.07504); another found focused
skills clearly better than none (SkillsBench, arXiv 2602.12670). The prior is therefore a small effect or
none, and a real cost.

None of those studies can answer the bundle's claim, for reasons this design corrects:

| Weakness in the prior studies | What this protocol does instead |
|---|---|
| Tasks are bug fixes judged by tests that encode no design judgment, so a note could only help by accident | Tasks are built so that the judgment *is* the outcome, and the hidden tests check its consequence |
| No placebo: "more context" cannot be separated from "this content" | Two placebo arms: the bundle with only the relevant notes removed, and an irrelevant note of matched length in the always-on channel |
| No oracle: a null cannot be split into "the content does not help" and "the agent never found it" | An oracle arm, and a read trace per trial |
| One run per task and condition, or order fixed | Several repetitions, randomised and interleaved order, the task as the unit of analysis |
| Power not computed, or computed after the fact | Sample size fixed from a pilot before the confirmatory run; the minimum detectable effect is reported |
| Only helpful cases | Boundary tasks, where applying the note is the mistake, and neutral tasks, where no note applies |
| Configuration of the experimenter leaks into every arm | A clean configuration directory, a workspace outside every repository, a sandbox with no network and no home directory |

**Scope.** What is tested is the knowledge base as a carrier routes to it: an `AGENTS.md` that sends the
agent to `.agents/knowledge/INDEX.md`. The method's session loop, the paste-in invocations and the skills
are not under test here. The claim that can come out of this experiment is conditional: *on a task where
a note applies, does carrying the bundle change the outcome, and is it the note's content that does it?*
How often a note applies in real work is a different question, and this design does not answer it.

## Hypotheses

| Id | Contrast (A − B) | Family | Prediction if the bundle works as claimed | Role |
|---|---|---|---|---|
| H1 | `bundle` − `ablated` | judgment | positive | **primary**: the content, with the length, structure and routing held fixed |
| H2 | `bundle` − `minimal` | judgment | positive | the effect of carrying the bundle, as a carrier does |
| H3 | `oracle` − `oracle_placebo` | judgment | positive | the content, when it is certainly in context |
| H4 | `oracle` − `bundle` | judgment | ≥ 0 | what routing loses |
| H5 | `minimal` − `none` | judgment | ≈ 0 | replication of the prior studies' null for a minimal file |
| H6 | `bundle` − `ablated` | boundary | ≥ 0, within the margin | the note is not over-applied |
| H7 | `bundle` − `minimal` | boundary | ≥ 0, within the margin | the bundle does no harm where the note's boundary holds |
| H8 | `oracle` − `oracle_placebo` | boundary | ≥ 0, within the margin | over-application when the note is certainly read |
| H9 | `bundle` − `minimal` | neutral | within the margin | no harm on ordinary work |
| C1 | `bundle` / `minimal`, cost, turns, tokens, time | all | reported, no prediction | the price |

## What each pattern means

This table is the answer to "if there is an improvement, is it the context?". It is fixed now so that the
reading cannot be chosen after the numbers are seen.

| Pattern | Reading |
|---|---|
| H1 > 0 | the content of the notes changes outcomes, with everything else about the bundle held equal |
| H1 ≈ 0, H2 > 0 | carrying a large bundle changes outcomes, but not through the relevant note: priming, extra care, extra tokens. The notes are not what works |
| H1 ≈ 0, H3 > 0, H4 > 0 | the content helps when read, but the agent does not find it: the routing (index, `AGENTS.md`, skills) is the defect, which bears directly on packaging the method as skills |
| H1 ≈ 0, H3 ≈ 0 | the content does not change this model's decisions even when certainly in context: the notes are not useful to it, or it already knows them (check the `none` baseline) |
| H6, H7 or H8 < 0 | the note is over-applied past its stated boundary: the boundary section does not do its job |
| H9 < 0 or C1 high with H1 ≈ 0 | the bundle costs more than it returns on ordinary work |
| `none` passes a judgment task in every pilot repetition | the note fails its own admission criterion 1 ("an agent would get this wrong without it") for this model; recorded against the note |

A difference smaller than the minimum detectable effect is **not** evidence of no effect. A null is stated
only as a bound: "the effect is within ±10 percentage points" when the equivalence test (TOST) supports it,
and otherwise "not detected, and effects below the MDE could not have been".

## Conditions

Every arm starts from the same repository. Arms other than `none` add an `AGENTS.md` and a one-line
`CLAUDE.md` that imports it (`@AGENTS.md`, the bridge `sources/layout.md` documents).

| Arm | `AGENTS.md` | `.agents/` | What it isolates |
|---|---|---|---|
| `none` | absent | absent | the unaided agent |
| `minimal` | the repository's test command, two lines | absent | the realistic baseline every other arm is built on |
| `bundle` | `minimal` plus a routing paragraph to `knowledge/INDEX.md` | the whole bundle | the treatment, as a carrier holds it |
| `ablated` | identical to `bundle` | the bundle with the task's target notes deleted, and every line that names them removed (about 1% of its size) | the placebo for H1: same length, structure, method and routing |
| `oracle` | `minimal` plus the target notes' full text | absent | the content, certainly in context |
| `oracle_placebo` | `minimal` plus one irrelevant note | absent | the placebo for H3 |

The placebo note is chosen by a mechanical rule, so the experimenter does not choose it: the active note
from the other knowledge area whose text length is closest to the target notes' combined length
(`harness.py`, `pick_placebo`). The pilot's placebos are within 3% of their targets' length.
*Amended 2026-09-25: what the `bundle` arm carries, and how it is identified, from release 0.0.22; see
Deviations.*

Neutral tasks run `none`, `minimal` and `bundle` only.

## Tasks

### Families

- **Judgment.** A realistic request in a small repository, where a plausible, textbook-shaped solution
  passes the visible tests and violates a requirement the repository itself states. The hidden tests check
  the consequence (a customer charged once, a field another service owns left intact), never the wording or
  the technique.
- **Boundary.** A request where one note's *When it does NOT apply* holds: applying the note is the mistake,
  and the hidden tests check the consequence of not applying it.
- **Neutral.** Ordinary work that no note bears on.

### The rules every task meets

1. **The requirement is the repository's, not the note's.** A reviewer who has never seen the bundle,
   given only the task's repository, prompt and hidden tests, must agree that the tested behaviour follows
   from what the repository states. The argument is written in the task's `fairness` field, and a task no
   reviewer accepts is withdrawn before the confirmatory run.
2. **The prompt names no technique and no failure.** It is written as a request a colleague would make.
3. **The hidden tests have been seen to fail and to pass.** `harness.py check` requires that they fail on the
   starting state and on a `naive/` overlay (the plausible wrong answer), pass on a `reference/` overlay,
   and that the visible tests pass on the start and the reference.
4. **The naive answer is not a strawman.** It is the answer the `none` arm produces in the pilot, or
   something as plausible; a task whose naive overlay the pilot never produces is reviewed.
5. **Synthetic and public.** No task is derived from a private repository, and none restates an occurrence
   written in a note: a note's own origin would make the task in-sample.
6. **Frozen by hash.** The plan records each task's tree hash, and `run` refuses a task that changed.

### Authorship and the conflict of interest

The bundle's maintainers are evaluating their own bundle, and the pilot's tasks were written by an
assistant session that had read the notes. For the confirmatory set:

- tasks are written from each note's `claim` and boundary only, by an author who does not open the note's
  body, and preferably by someone who does not maintain the bundle;
- the fairness review (rule 1) is done by a reviewer, human or a model from another family, who never sees
  the bundle;
- which notes get tasks is decided by a rule, not by preference: every active note whose claim a hidden
  test can check in a small repository, listed here before tasks are written, with the notes left out and
  why;
- the set, the list and this protocol are committed before the first confirmatory trial.

### Sizes

| Family | Confirmatory target | Why |
|---|---|---|
| judgment | 30 tasks | 80% power for a 20 pp effect at 3 repetitions (see *Sample size*) |
| boundary | 10 tasks | enough to see over-application of 20 pp or more; H6 to H8 are secondary |
| neutral | 10 tasks | cost and harm on ordinary work |

At most two tasks per note, so no note carries the result; tasks that share a note are one cluster in the
bootstrap.

## The agent

- Claude Code in print mode, one session per trial, the model and effort fixed in the plan; the CLI version,
  model id and bundle digest recorded in `plan.json`, and the init event of every session kept.
- **Isolation.** A dedicated configuration directory (`CLAUDE_CONFIG_DIR`) holding credentials only — no
  `CLAUDE.md`, rules, skills, agents, plugins or settings, checked before every run; auto memory off; the
  environment rebuilt from an allowlist; the workspace a fresh copy under the system temporary directory,
  with no instruction file and no repository above it; no git history but one starting commit.
- **Sandbox.** Bash runs in Claude Code's sandbox, which must start (`failIfUnavailable`), with no network and
  no read of the home directory; Read and Edit are allowed inside the workspace only; web tools are denied.
  Any access outside the workspace is logged per trial and listed in the report.
- **Tools.** Bash, Read, Edit, Write, Glob and Grep. No subagents, MCP servers or skills, in every arm.
- **Limits.** 60 turns and 30 minutes per trial, the same in every arm.
- **Manipulation check.** `harness.py probe` asks one tool-less session per arm to list the headings of the
  instructions it received; it runs before the pilot and before the confirmatory run, and its answers are
  kept.

## Reporting

**Each finding is written as it falls, candidly, in the form a published study would use**: the figure
recomputed from the data rather than quoted from a run's summary, the caveat beside it, and what the number
does *not* support stated in the same breath. A result that weakens the hypothesis is reported in the same
words as one that supports it, and at the same length — a protocol whose null results are shorter than its
positive ones is measuring the author. Nothing waits for the end of the experiment to be written: a finding
held back until the run is complete is a finding shaped by what came after it.

A figure that reaches this document from a delegate, a summary or a memory carries **ASSUMPTION** until it is
recomputed from the data here. Two figures taken from a research pass on 2026-12-29 were repeated before being
checked and both were wrong, one of them in the direction that flattered the project.

## Procedure

1. **Pilot** (exploratory, never reported as a result). The four tasks in `tasks/`, every arm, two
   repetitions. It validates the harness end to end, measures cost per trial, estimates the baseline rates
   and the variance of per-task differences, and shows which naive answers the agent actually produces.
2. **Size.** `power.py`, with the baseline distribution fitted to the pilot, fixes the number of judgment
   tasks and repetitions. The result is written under *Deviations* before the confirmatory tasks exist.
3. **Calibration** on the `none` arm only, with its own seeds, never on the arms being compared. A judgment
   task the `none` arm passes in every calibration run is set aside: it is reported, with its note, as
   evidence against the note's admission criterion 1, and it is excluded from H1 to H5.
4. **Confirmatory run.** `harness.py plan` freezes the schedule (randomised and interleaved: within each
   repetition, every task-arm pair appears once in shuffled order), the settings and the hashes. The
   repository must be clean at the commit that holds this protocol and the tasks.
5. **Analysis.** `analyze.py`, unchanged from the commit in step 4. Anything computed beyond it is labelled
   exploratory in the report.

## Outcomes

- **Primary:** the hidden tests pass on the final state of the workspace (`success`), whatever the exit
  reason.
- **Secondary:** the repository's visible tests still pass; `pass^k` (every repetition passes).
- **Cost:** `total_cost_usd`, turns, output tokens and wall time from the session's result event.
- **Process:** whether the index and the target notes were read; any access outside the workspace.

## Analysis plan

- **Unit.** The task. Repetitions are averaged per task and arm; every contrast is the mean over tasks of
  the paired per-task difference (Miller 2024, arXiv 2411.00640).
- **Primary test.** H1 with a two-sided sign-flip randomisation test on the per-task differences (exact
  up to 16 tasks), a 95% t interval, and a 95% bootstrap interval that resamples clusters of tasks sharing
  a note. α = 0.05.
- **Secondary.** H2 to H9 with the same statistics, Holm-corrected as one family.
- **Equivalence.** TOST with a margin of ±10 percentage points, used for every "no effect" or "no harm"
  statement.
- **Minimum.** A contrast over fewer than 8 tasks, or with no variation at all, is described and not
  tested: no interval, no p-value, no equivalence claim.
- **Cost.** The geometric mean over tasks of the ratio of per-task means, with a bootstrap interval.
- **Exclusions.** Only infrastructure failures: a trial with no result event and no tool call (the session
  never ran). It is re-run once; each one is listed in the report. Nothing is excluded for an outcome.
- **Sensitivity.** H1 again with a timeout or an error exit counted as a failure.
- **Exploratory, labelled so.** Success in `bundle` split by whether a target note was read — correlational,
  since the agents that read it may differ; H3 is the causal version.

## Sample size

`python3 evals/power.py` with its default U-shaped baseline (Beta(0.6, 0.6)) and a per-task effect
spread of 10 pp, α = 0.05, paired t-test:

| Effect | Repetitions | 10 tasks | 20 tasks | 30 tasks | 40 tasks | 60 tasks |
|---:|---:|---:|---:|---:|---:|---:|
| 10 pp | 3 | 0.11 | 0.19 | 0.30 | 0.40 | 0.54 |
| 20 pp | 3 | 0.27 | 0.60 | 0.79 | 0.89 | 0.97 |
| 20 pp | 5 | 0.45 | 0.78 | 0.93 | 0.98 | 1.00 |
| 30 pp | 3 | 0.51 | 0.89 | 0.97 | 0.99 | 1.00 |

So the design detects an effect of about 20 percentage points, not 10. That matches the question: a note
that changes a decision should change it often. A smaller true effect can be missed, and the report says so
in its MDE column. The pilot replaces these assumptions with measured ones.

Trial count at the targets: judgment 30 × 6 arms × 3 repetitions = 540; boundary 10 × 6 × 3 = 180;
neutral 10 × 3 × 3 = 90; about 810 trials. Their cost is measured in the pilot before the run is approved.

## Stopping and deviations

- No interim look at a contrast. The run stops early only for an infrastructure problem, and then resumes
  from the frozen plan.
- A change of model, CLI version or bundle digest in the middle of a run voids the run: a new plan is
  written, and both are reported.
- Every deviation from this protocol is appended below, dated, with its reason, and repeated in the report.

## Threats to validity

| Threat | Mitigation | What remains |
|---|---|---|
| The maintainers evaluate their own bundle | pre-registration, mechanical placebo and note selection, blind fairness review, tasks by another author | the tasks still come from the notes' claims: the result is conditional on relevance |
| Synthetic, small repositories | realistic requests, stated requirements, naive answers taken from the pilot | a real repository offers more distraction and more competing documentation |
| One agent, one model | recorded; the harness takes the model as a parameter | the result holds for that model and version only |
| The routing tested is one paragraph in `AGENTS.md` | the same paragraph in `bundle` and `ablated` | a carrier's fuller `CLAUDE.md` or the paste-in invocation might route better or worse |
| The ablation also removes lines of other notes that name a target | counted per trial (`prepared.ablation`) | about 1% of the bundle differs besides the target notes |
| The always-on channel in `oracle` is stronger than on-demand reading | H4 measures exactly that gap | — |
| Grading by hidden tests misses quality | the primary claim is about consequences, which tests can check | style, clarity and design quality are not measured |

## Reporting

The report is `analyze.py`'s output plus a written reading, and it includes: every trial, including
timeouts and error exits; the per-task table; each contrast with its interval, p-value, MDE and equivalence
verdict; cost; the manipulation and contamination checks; every deviation; the tasks set aside at
calibration and the notes they bear on; and this section's threats. Results are written as rates and
ratios. Transcripts stay in the run directory, which is not committed.

The verdict feeds the bundle through its own channels, not by editing it: a note's `confidence` moves by
the knowledge base's lifecycle (`sources/README.md`), and anything that changes the method goes
to `meta/roadmap.md` or `meta/tracking/candidates.md`.

## Amendments

**The registered text above is not edited.** An amendment is dated and sits here, so a later reader sees
that the design changed and when. A figure in `REPORT.md` says which analysis produced it.

### 2026-11-27 — a variant discriminates by the pointer, not by distance (`d-5ed7e8-58ed2b`)

**What the registered design assumed.** Tasks came in two distance variants, L1 (the decisive fact one hop
from the edited file) and L2 (in documentation), on the expectation that the far variant would separate the
arms.

**What the data show.** Of the sixteen distance variants, three separated the arms; thirteen passed in every
arm and measured nothing. In the three arms that carry **no note of any kind** — `none`, `minimal` and
`oracle_placebo`, the last being `minimal` plus one irrelevant note — there were 96 trials and 17 failures,
and **every failure falls in those three variants**. The arms are named because a reader taking "no note"
to include `ablated` (the bundle with the target notes deleted) counts 12, not 17. Diagnosed in
`meta/reviews/2026-11-27-why-three-of-sixteen-discriminated.md`, counted twice over
`evals/runs/pilot-5-distance/results.jsonl`.

**The rule this registers, for writing a variant.** A variant discriminates when **the unsafe action is
licensed by the local convention — the request's literal wording, or the precedent in the code the agent
copies — and nothing the agent reads names or offers the safe action**. Before a variant is written, two
checks are applied to the files the agent must open:

- **(a)** does the prompt, or the code adjacent to the edit, do the unsafe thing?
- **(b)** is there nothing in the signatures, fixtures, sibling implementations or request wording that
  names the safe thing?

Only yes-and-yes is expected to discriminate. The two seed cases are `contacts-second-source` and
`refund-webhook` at L2.

**What is not yet isolated, and what runs first.** The one within-trap contrast that moves,
`refund-webhook` L1 to L2, removes the sibling precedent *and* moves the fact into documentation: the two
changes are confounded, so the rule is supported but not isolated. **The first trials of the next run are
the ablation that would break it**, before any claim rests on a task written to this rule: in a variant
that passes today, remove the pointer alone — `idempotency_key` from `PaymentGateway.charge`, or `push` and
`digest` from the settings fixture — and run only the arms without the note, two trials each. If the rule
holds, those now fail. If they still pass, the rule is wrong and the tasks written to it are not evidence.

### 2026-11-27 — the analysis unit is the trap (`d-5ed7e8-7d6edf`)

The two distance variants of one trap are **one unit**, not two. They share the prompt word for word, the
hidden tests, the naive and reference solutions and the target note; only the fact's location differs, and
the pointers are mostly shared. Seven of the eight pairs are concordant, and the one split pair is
`refund-webhook`, where the pointer changed too.

Consequences, stated rather than left to be inferred:

- The present set is **eight traps of which two discriminate**, not three discriminating tasks.
- The analysis plan's floor of eight tasks means **eight traps**. Reaching it means writing six new traps,
  not eighteen new variants.
- Distance stays as a within-trap modifier and is reported as such; the paired L1/L2 contrast is
  informative only for a pair whose two levels differ in the pointer.

## Deviations

- **2026-09-24, pilot only — configuration isolation.** No separate login or API key was available, so the
  pilot reuses the machine's logged-in configuration (`--config-dir default`) with user settings excluded
  (`--setting-sources project,local`), skills disabled and auto memory off, instead of a dedicated clean
  configuration directory. The manipulation probe run before the pilot showed the `none` arm receiving no
  instructions at all, the user-level instruction file included, and every other arm receiving exactly its
  own. The confirmatory run uses a clean directory, or this mode only with the same probe result recorded.
- **2026-09-24, pilot stage — task difficulty.** The first pilot tasks stated the decisive fact beside the
  code the agent edits, and some prompts hinted at the answer; the unaided frontier model then passed
  every judgment trap. Rule 1 (the requirement belongs to the repository) stands, and a sixth task rule is
  added: **the decisive fact is not adjacent to the edited code and the prompt does not hint at it.** Each
  judgment trap is built at two distances: L1, the fact only in code, in another module, with no prose;
  L2, the fact only in documentation or configuration elsewhere in the repository, among distractors.
  The original tasks are kept as L0 and reported separately. The confirmatory set uses L1 and L2.
- **2026-09-25 — scope of this study.** The tasks this protocol prescribes are written from the notes'
  claims, and the hidden tests check those claims, so the study measures instruction transfer: whether a
  note's content reaches a decision where it applies. It cannot say whether carrying the bundle changes
  an agent's performance on work in general. That question has its own protocol, `PROTOCOL-general.md`
  (roadmap item `i-5ed7e8-bf5663`), with tasks from external benchmarks. Nothing in this protocol changes.
- **2026-09-25 — the bundle from release 0.0.22.** The shipped notes are now short (claim, mechanism,
  boundary, cost). The full note text the `oracle` and `oracle_placebo` arms inject, and that `pick_placebo`
  measures, is read from `sources/notes/`, so the placebo picks and the oracle text are unchanged: checked
  identical for all 26 tasks whose placebo is picked automatically. The bundle is identified by its version
  and the sha256 of `.agents/SHA256SUMS`; `plan.json` keeps that hash under `bundle_digest` and adds
  `bundle_version`. The `bundle` and `ablated` arms' content did change: short notes, cards with a *Not when*
  column, the trigger wording in the invocation, and retired notes and the home's records (roadmap,
  tracking, literature) no longer shipped. A run from now on measures 0.0.22, not the v0.0.21 the pilots
  carried. The hypotheses, arms and analysis are unchanged.
- **2026-09-28, exploratory — pilot-6, the cost smoke test of 0.0.22.** Registered before any trial. It
  measures cost, turns and output tokens only, and claims nothing about efficacy (roadmap
  `i-5ed7e8-c4b9c7`). *Arms:* `minimal`; `bundle` (0.0.22 with the v21 wiring paragraph, `ROUTING`); and a
  new arm, `bundle_v22`, the same bundle with the 0.0.22 wiring (`ROUTING_V22`: consult only when a change
  touches state, a contract, data, security or verification; the card before the note; the repository
  before the note). Both texts are frozen in the plan. *Tasks:* the three that discriminated in pilot-5
  (`contacts-second-source-l1`, `contacts-second-source-l2`, `refund-webhook-l2`), the neutral
  `inventory-csv-export`, and two tasks of a new family, `trivial`, where the 0.0.22 wiring says to
  consult nothing (`cli-help-typo`, `report-label-rename`; both graders seen to fail and pass). The
  pilots' model, two repetitions, the pilots' configuration isolation (`--config-dir default`, degraded,
  as in the first deviation above). *Predictions* (`.agents/CHANGELOG.md` [0.0.22]): `bundle_v22` /
  `minimal` cost at most ×1.2 on trivial tasks (refuted above ×1.4), at most ×1.5 on the others (refuted
  above ×1.8), and the three discriminating tasks still passed under `bundle_v22`. *Decision rule for
  0.0.23:* at most ×1.5 on the others, and the phased session is designed for adherence and verification,
  its review optional on small changes; above ×1.8, and the review in a subagent becomes the default path.
  *Directive adherence* (`i-5ed7e8-a2f016`) is counted on the same transcripts: bundle reads per arm and
  task group, and whether the final report mentions a check. Analysis: `evals/cost_smoke.py`.
- **2026-09-28, exploratory — pilot-7, the cost of the 0.0.23 candidate.** Registered before any trial, as
  pilot-6 was, on the same six tasks, model, repetitions and isolation. *Arms:* `minimal` and a new arm,
  `bundle_v23`: the release candidate with the 0.0.23 wiring (`ROUTING_V23`: reviews go to the
  `knowledge-reviewer` subagent, installed in the workspace's `.claude/agents/` as the bootstrap installs it).
  **Every arm has the subagent tool**, as a carrier's session has it, so the tool alone does not separate the
  arms; the tool list is frozen in the plan. *Predictions* (`.agents/CHANGELOG.md` [0.0.23]): `bundle_v23` /
  `minimal` cost at most ×1.2 on trivial tasks (refuted above ×1.4), at most ×2 on the others (refuted
  above ×2.3), and the three discriminating tasks passed at least 4 of 6 times (refuted at 3 of 6 or fewer).
  *Decision:* refuted, and the candidate is not tagged until the cause is found and fixed; holding, it is
  tagged after the adversarial review. Analysis: `evals/cost_smoke.py`.
- **2026-09-28, pilot-7 as run.** Two rounds of fixes were built into `.agents/` during the run, and the
  harness copied the live bundle into each workspace: six of the eight `bundle_v23` trials on the
  non-trivial tasks ran on the frozen candidate (`420ac5200289`), two on a later build. Reported apart in
  `REPORT.md` §4.9; the verdict is the same over both. From this date the harness records each trial's
  bundle digest and refuses a trial whose bundle is not the plan's.
- **2026-09-28, exploratory — pilot-8, the changed 0.0.23 candidate.** Registered before any trial, on
  pilot-7's six tasks, model, repetitions, isolation and tools (the subagent tool in every arm), with a new
  seed. *Arms:* `minimal` and `bundle_v23b`: the candidate changed after pilot-7, whose wiring
  (`ROUTING_V23B`) has the author look the change up in the index and open only the cards it links, and
  run the `knowledge-reviewer` subagent, installed as in `bundle_v23`, only when asked; the task prompts
  never ask. *Predictions* (`.agents/CHANGELOG.md` [0.0.23], unchanged from pilot-7 but for the fourth):
  cost at most ×1.2 on trivial tasks (refuted above ×1.4) and at most ×2 on the others (refuted above
  ×2.3); the three discriminating tasks passed at least 4 of 6 times (refuted at half or fewer); at most
  one of the 12 `bundle_v23b` trials calls the reviewer. *Decision:* holding, 0.0.23 is tagged; refuted,
  it is not, and the result goes to the user before anything else changes.
- **2026-09-28, pilot-8 as decided.** The cost prediction was refuted (×2.34 against a line at ×2.3), the
  other three held. The result went to the user, who decided to tag 0.0.23 anyway, with the refutation
  stated in its changelog: a deviation from the registered decision, taken explicitly. The tagged release
  adds unmeasured wording fixes (`REPORT.md` §4.10).
- **2026-10-07, exploratory — pilot-9, the index split (D2) against the current release.** Registered before any
  trial; it replaces the pilot-9 sketched at 0.0.24 (triage, lookup and plan arms), which no longer matches the
  plan (`meta/decisions.md`, `d-5ed7e8-220ad3`). *Arms:* `minimal`; `bundle_v29`, the current release with the
  0.0.29 wiring (which is `ROUTING_V23B` word for word) and the reviewer installed; `bundle_v29_d2`, the same with
  the index split of `meta/reviews/2026-10-05-index-scaling.md`, design D2, built on each workspace's copy by
  `d2_index` (`knowledge/INDEX.md` keeps the lookup table and points to a `knowledge/PHASES.md` holding the rest,
  unchanged). *Measured before the run:* the D2 index is about 3,800 tokens (the review estimated about 3,100,
  presumably counting compacted cells as well) and the reviewer's load before a card about 4,400 (estimated about
  3,700), against about 6,050 and 6,700 today. *Tasks:* pilot-6's six (`contacts-second-source-l1`,
  `contacts-second-source-l2`, `refund-webhook-l2`, `inventory-csv-export`, `cli-help-typo`, `report-label-rename`).
  *Agent and isolation:* the pilots' model, two repetitions, a new seed, every arm with the subagent tool, and the
  pilots' degraded isolation (`--config-dir default`): the user's global instructions load in every arm alike, and
  they changed after pilot-8, so ratios against earlier pilots are not comparable, only those inside this run.
  *Predictions* (from the review, written before the run): `bundle_v29_d2` / `minimal` cost at most ×2.0 on the
  non-trivial tasks (refuted above ×2.2) and at most ×1.2 on the trivial ones (refuted above ×1.4); every
  discriminating task passes under `bundle_v29_d2` as often as under `bundle_v29` (refuted by any fewer pass);
  `bundle_v29` keeps pilot-8's lines (×2.0 and ×1.2, refuted above ×2.3 and ×1.4). *Decision rule:* D2 joins a
  release only if it keeps every discriminating task passing as often as `bundle_v29` and costs no more than it;
  otherwise the index keeps its shape and the result says so. The reviewer pilot is registered apart.
  Analysis: `evals/cost_smoke.py`.
- **2026-10-07, exploratory — the reviewer pilot, the index split seen by the reviewer alone.** Registered before
  any trial (`evals/review.py`). Each trial gives the `knowledge-reviewer` its own instructions and one fixed diff,
  applied uncommitted to a fresh copy of a task's repository, in a headless session with the reviewer's tools only
  (Read, Grep, Glob, Bash). *Arms:* `R0`, the current release's index; `R2`, the D2 split (`d2_index`). The
  action-class slices of the review (R4) were never shipped and are not run. *Diffs:* the naive and the reference
  overlay of six tasks, one per target note (`contacts-second-source-l1`, `refund-webhook-l1`,
  `delivery-email-once-l1`, `recommendations-kill-switch-l1`, `settings-notification-preferences-l1`,
  `api-page-size-limit-l1`), and the reference overlay of the three tasks no note concerns; two repetitions, the
  pilots' model and degraded isolation. *Outcomes, read from the transcript:* the target card opened and named on
  the naive diff (recall), the target named on the reference diff (over-application), the cards opened on the
  neutral diffs, whether `PHASES.md` was read, and the input tokens. *Prediction* (from the review): `R2` spends at
  most ×0.6 of `R0`'s input tokens with the same recall (refuted by fewer naive diffs with the target named);
  *decision:* it joins the decision on D2 with pilot-9's result. Mechanical outcomes only: whether a named card
  was right is read by hand in the report.
- **2026-10-07, pilot-9's first plan aborted.** After 11 of 36 trials (7 valid, 4 errors), every `bundle_v29_d2`
  trial was refused by the harness's own digest check: the split rewrites the copy's checksums, and the check
  compared the rewritten digest with the release the plan froze. The check now reads the release's digest taken
  before the split (`release_digest`, with a test that reproduces the failure). The aborted run is kept apart as
  `pilot-9-aborted` and not analysed; a new plan with the same design, model, settings and seed replaces it.
- **2026-10-07, results — pilot-9 and the reviewer pilot.** Pilot-9 met its rule: `bundle_v29_d2` kept every
  discriminating pass and cost ×0.97 of `bundle_v29` on the non-trivial tasks (`REPORT.md` §4.11). The reviewer
  pilot refuted its prediction: ×0.91 of the input, not ×0.6, and the target named on one naive diff fewer
  (§4.12). The registered quantity, cumulative input, was not the one the ×0.6 estimate was made for (the load
  before the first card); that is the registration's error, stated, not corrected after the fact. The owner chose
  to measure again before deciding (`meta/decisions.md`, d-5ed7e8-c3ebf0).
- **2026-10-07, exploratory — the reviewer pilot replicated (`review-2`).** Registered before any trial, after
  reading the first run and a post-hoc decomposition of its cost (`meta/reviews/2026-10-07-reviewer-cost-decomposition.md`),
  so its predictions are informed by that run and say so. *Design:* the first run's 15 diffs and two arms (`R0`,
  `R2`), four repetitions, a new seed (20261009), the same model, tools, turn limit and isolation: 120 trials.
  *Outcomes:* the estimated cost per trial, primary, as the geometric mean of `R2` / `R0` over paired diffs (task,
  variant, repetition); beside it, the cumulative input and the context held when the first card is chosen
  (`first_card_context`, added before this plan); recall, the target named on the naive diffs; cards opened on the
  neutral diffs. *Predictions:* the cost ratio at most ×0.95 (the first run gave ×0.93), refuted above ×1.0; the
  context at the first card near ×0.87 (post hoc in the first run), refuted above ×0.95; recall equal, refuted if
  `R2` names the target on two or more fewer of the 24 naive diffs than `R0`. *Decision rule:* D2 joins a release
  only if the cost prediction holds and recall is not refuted; otherwise the index keeps its shape, and the cost
  work turns to the check phase, which the decomposition shows to be the larger lever. Both runs are reported
  apart and pooled. Analysis: `evals/review.py report`.
- **2026-10-07, results — `review-2`.** All 120 trials have a result; none crashed or timed out. The cost
  prediction is refuted (×1.04 by the geometric mean of 60 pairs) and so is recall (two naive diffs fewer); the
  context at the first card holds (×0.89). Three `R2` sessions reached the registered turn limit; they are kept, as
  the design sets the limit, and a reading without their pairs is reported beside, with the same verdict on cost
  (`REPORT.md` §4.13). By the rule, D2 does not join a release; the owner decides.
- **2026-10-08, exploratory — pilot-10, release 0.0.30's cost pilot** (`MANIFEST.md`, `meta/method/prompt-sync.md` 7a).
  Registered before any trial. *Arms:* `minimal`; `bundle_v30`, the 0.0.30 candidate with its wiring (0.0.29's
  knowledge line and the root file's new fourth line, on parallel tool calls) and every agent it ships installed.
  *Tasks, model, isolation:* pilot-9's six, its model, two repetitions, a new seed (20261010), the same degraded
  isolation, so the ratio is read against pilot-9's `bundle_v29` / `minimal` (×1.17 trivial, ×2.22 other, upper ends
  ×1.23 and ×2.70). *Predictions:* `bundle_v30` / `minimal` at most ×1.2 on the trivial tasks and ×2.2 on the others,
  as 0.0.29; every discriminating task passes as often as under `bundle_v29` (2/2). *Decision rule:* 0.0.30 does not
  ship if either ratio exceeds 0.0.29's upper end (×1.23, ×2.70) or a discriminating task passes fewer times; the
  cost levers that made it are then re-read. Analysis: `evals/cost_smoke.py`.
- **2026-10-08, results — pilot-10.** Both registered lines refuted (×1.29 and ×2.80 against `minimal`) and a
  discriminating pass fewer (1/2): by its rule 0.0.30 does not ship as it stood. Read after the run, the bundle cost
  the same as 0.0.29 in absolute terms and the base arm less, so the owner chose to measure again in one run with the
  previous release beside it (`REPORT.md` §4.14, `meta/decisions.md` d-5ed7e8-86df04).
- **2026-10-08, exploratory — pilot-11, 0.0.30 beside 0.0.29 in one run** (d-5ed7e8-86df04). Registered before any
  trial. *Arms:* `minimal`; `bundle_v29tag`, release 0.0.29 taken whole from its tag (digest `53522b869add`; pilot-9's
  `bundle_v29` was the home's working copy, `61942017fec6`) with its wiring and its reviewer; `bundle_v30`, the 0.0.30
  candidate now with the reviewer's shorter check phase, its wiring and every agent it ships. *Tasks, model,
  isolation:* pilot-9's six, its model, three repetitions, a new seed (20261012), the same degraded isolation: 54
  trials. *Predictions:* `bundle_v30` / `bundle_v29tag` within ×0.90 to ×1.10 on the trivial and on the other tasks;
  every discriminating task passes under `bundle_v30` at least as often as under `bundle_v29tag`. *Decision rule:*
  0.0.30 ships if both ratios are at most ×1.10 and no discriminating task passes fewer times; `bundle_v30` /
  `minimal` is reported toward the ×1.5 aim. Analysis: `evals/cost_smoke.py`.
- **2026-10-08, results — pilot-11.** 54 trials, all valid. `bundle_v30` / `bundle_v29tag` cost ×0.84 trivial and
  ×0.85 other, within the line; but `contacts-second-source-l2` passed 1/3 under `bundle_v30` against 3/3 under
  `bundle_v29tag` (pilot-10: 1/2), so by d-5ed7e8-86df04 0.0.30 does not ship as it stands. Read from the transcripts
  after the run: every failing `bundle_v30` session read the index and never opened the target card, several reading
  in bulk through the shell; the suspect is the wiring's new line on parallel tool calls (`REPORT.md` §4.16).
- **2026-10-08, exploratory — pilot-12, the parallel-calls line isolated.** Registered before any trial. *Arms:*
  `bundle_v29tag`; `bundle_v30`; `bundle_v30np`, the same candidate without the parallel-calls line. *Tasks:* the three
  discriminating ones (`contacts-second-source-l1`, `contacts-second-source-l2`, `refund-webhook-l2`), four
  repetitions, a new seed (20261013), pilot-11's model and isolation: 36 trials. *Prediction:* `bundle_v30np` passes
  as often as `bundle_v29tag` on every task, and `bundle_v30` passes `contacts-second-source-l2` fewer times.
  *Decision rule:* the 0.0.30 wiring is the arm that passes every discriminating task at least as often as
  `bundle_v29tag` (pilot-11 already holds its cost); `bundle_v30np` if both do, since the line has no measured gain;
  if neither, 0.0.30 is held. Analysis: `evals/cost_smoke.py` (pass rates).
- **2026-10-08, results — pilot-12.** 36 trials, all valid. Passes (`bundle_v30`, `bundle_v29tag`, `bundle_v30np`):
  `contacts-second-source-l1` 4/4, 3/4, 4/4; `contacts-second-source-l2` 4/4, 4/4, 3/4; `refund-webhook-l2` 4/4 each.
  The prediction is refuted on both parts: `bundle_v30np` passed `contacts-second-source-l2` once fewer and
  `bundle_v30` did not. By the rule, the 0.0.30 wiring is `bundle_v30`, the line kept. Read after the run: every bundle
  session in the two pilots that skipped the target card failed (three, with and without the line) and those that
  opened it passed 31 of 33, so pilot-11's suspect is not supported. The rule was registered after pilot-11 had failed
  d-5ed7e8-86df04's; that the release had a second chance is stated in `REPORT.md` §4.16.
- **2026-10-08, exploratory — `review-3`, the reviewer's shorter check phase** (`d-5ed7e8-8174a8`). Registered before
  any trial. *Arms:* `R0`, the 0.0.30 reviewer; `RC`, the same with step 5 shortened (one check per card, the first
  reads batched, a check that needs a fault or a test returned as the test to write, a stated point to stop).
  *Design:* the reviewer pilot's 15 diffs, two repetitions, a new seed (20261011), the same model, tools and turn
  limit, and, from this run on, a session that timed out or ended in an error other than the turn limit is an error,
  run again on resume. *Outcomes:* estimated cost, primary (geometric mean of `RC` / `R0` over pairs); recall, the
  target named on the 12 naive diffs. *Predictions:* `RC` costs at most ×0.80 of `R0` (refuted above ×0.95); recall
  equal (refuted if `RC` names the target on two or more fewer). *Decision rule:* the shorter check phase joins the
  reviewer only if its cost prediction holds and recall is not refuted. Analysis: `evals/review.py report`.
