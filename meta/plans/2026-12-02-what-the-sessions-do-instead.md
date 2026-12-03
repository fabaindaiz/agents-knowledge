# Plan: what the sessions do instead of invoking

**Measured against this repository's own record.** `bundle.py plan calibrate` over the plan of 2026-12-01:
**actual came to 0.49 of estimate over 8 finished tasks** (the plan before it measured 0.64). Every estimate
below is written as it was made and is never rewritten; the column beside it is the only honest thing this
table holds. At the measured ratio the 555 minutes estimated here come to about 270.

## The question now

The plan of 2026-12-01 asked which of three causes the trigger failure is, and
`meta/reviews/2026-12-02-the-listing-is-not-the-cause.md` answered it: **not the listing, not competition.**
Of 62 missed cases, none went to a competing skill; roughly two in three sessions oriented in the repository
and then did the work themselves, and one in three called no tool at all. Misfire stayed at 0.0 everywhere.

So the question is no longer *which cause*. It is **what a session is offered that makes acting cheaper than
invoking, and whether that is the method's problem or the host's.** Two things found the same day narrow it:

- **The host's own guidance for a rule that must hold every time is a hook, not a skill**
  (`meta/reviews/2026-12-02-skills-from-elsewhere.md` §2). The method has been asking a listing-and-choice
  mechanism to carry obligations.
- **A pre-registered experiment elsewhere tests exactly this**, with an instruction-pressure arm in four
  levels run with the skill present and absent, so firing and wrong-firing are measured together. It has
  published no results, but the design is better than one invented here, and its baseline is this method's
  situation.

## Where we are

0.0.40 is cut, tagged and carried; the previous plan's M1 and M4 are done and its T3 and T4 do not run. This
plan takes over its M2 (the instrument) and M3 (the fix), and adds what the measurement and the research
opened. It gates no release: the next cut takes whatever is finished.

## Device runs

None. Every measurement here is a headless session on the machine that holds the trigger cases; no real
device and no production system is touched.

## Milestones

- **M1 · The instrument trusted** — **done 2026-12-02**: four skills measured rather than two, all four runs
  valid and cleared, the listing guard reading the run's own fires, and `--decides` refusing fewer than three runs.
- **M2 · The cause's first experiment run** — **done 2026-12-02**: an obligation barely moves firing, naming
  the skill moves it twenty-seven times, and wrong-firing stayed at zero throughout.
- **M3 · The fix built**, whatever the experiment selects, with the measurement that says it worked. T7's half
  is **done 2026-12-02**: the two rules that broke are now written by the tool instead of guessed. T6 still waits
  on the owner's gate, with a cheaper arm designed for it.
- **M5 · Delegating priced in quality, not only in tokens**: what a cheaper model costs by kind of task, and
  what delegating buys in context against what it spends.
- **M4 · The record corrected**: the figure 0.0.40 published, and the fixture that drifted. **Done 2026-12-02**,
  and the room the correction needed was found: the export ships 11.4 KB under its cap, not 31 bytes.

## Running now

| What | Since | Expected | What waits on it |
|---|---|---|---|
| Nothing | | | |

## The owner's

Gates the run may not pass on its own.

**Decided 2026-12-02**, each a row in `meta/decisions.md`:

- **The broken canaries are demoted and replaced, not written by the owner and not answered by relaxing
  validity** (`d-5ed7e8-9fa624`). The drafted canaries are shown before they run; T1 waits on that look.
- **Three runs whenever a figure decides something, one while exploring** (`d-5ed7e8-573e12`).
- **The fixture's bundle half is generated from the tag; the fixture is not committed** (`d-5ed7e8-022ac2`).
- **The next changelog corrects the trigger figure 0.0.40 published** (`d-5ed7e8-8bfc8c`).

**Still open, and no task below may take them:**

- **Whether an obligation to reach for a skill is written into the bundle's root files at all.** This is the
  intervention the experiment tests, and shipping it would change what every carrier's sessions do, on every
  turn, not only on the measured ones. T5 measures it; T6 would ship it and waits on this.
- **Whether a rule that must hold every time moves out of a skill and into a hook.** It changes the bundle's
  shape and what a carrier must install. T7 waits on this.
- **Whether anything from another catalogue is adopted.** Nothing is proposed — five of the nine skills have
  no competitor found at all — but the standing rule is that nothing third-party enters a repository
  without the owner's word.
- **Whether the trigger gate stays at 0.8** remains as decided on 2026-12-01 (`d-5ed7e8-a14e73`), reviewed
  when a fixed skill comes near it.

## Needs, risks and the fresh read

- **The one good number is misfire 0.0, and this plan's central experiment is the one most likely to spend
  it.** An obligation that makes a skill fire more will make it fire wrongly. Every arm of T5 runs with the
  target skill absent as well as present, and a rise in wrong-firing is a failure even when firing climbs.
- **The borrowed design is a protocol, not a result.** Its own paper reports nothing yet, and its objects are
  synthetic where this repository's cases are a real person's turns. Borrow the shape; claim none of its
  numbers.
- **The instrument's variance is wide enough to fool a reader**, as the same configuration moving a quarter
  of the scale showed. Nothing in this plan reports a deciding figure from one run.
- **The listing guard has been weaker than its own documentation claims** since it was written: a name
  survives a drop that takes its description. Everything measured on the ordinary arm inherits that doubt;
  the isolated arm does not.
- **A risk that does not go away:** the cases are one person's turns on one machine. A skill that does not
  fire for him may fire for another carrier's owner, and nothing here measures that.

## Tasks: the instrument

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | The three broken canaries: demote the one another description claims, draft two more per measured skill, show them, then re-run | **done** | M1 | 60 | 70 | 140 | 165 |  `d-5ed7e8-9fa624`. Spends no case: the demoted one keeps measuring as `ambiguous`. The owner's look before they run is load-bearing, since an agent's canaries carry that agent's reading of the method. **Done:** two canaries drafted per measured skill and shown at the gate; the weak one demoted to a case and the one with no referent re-pointed, both by the owner at that gate (`d-5ed7e8-c79af3`); each skill now has three canaries. **Not done:** the validating run. Launched at `--runs 3 --decides` over all four skills, 288 sessions; three of the four stopped after three consecutive errors reading *You've hit your 5-hour limit*, so they gave **no verdict** and their partial rates must not be read. Only `edit-docs` completed: valid, canaries 9/9, cleared, fire 0.143 (0.050 – 0.346), **misfire 0.250 (0.089 – 0.532)** over 42 sessions — the first non-zero misfire this instrument has produced, and the thing to look at first. **Repeated after the limit reset:** all four runs valid, every canary of every run fired, every run cleared, no errors. Fire rates 0.021, 0.133, 0.143 and 0.625; three of the four misfire 0.000. The fourth's 0.250 is one near-miss case firing in three sessions of three, and that case is the first clause of its own skill's description, so the label is wrong and not the fire — **the owner's to change**, and until then that figure means nothing |
| 2 | `--runs 3` written into the protocol and checked by the tool, with the rule for when one run is enough | **done** | M1 | 45 | 20 | 100 | 30 | `d-5ed7e8-573e12`. `--decides` refuses to start with fewer than three runs, naming the decision and the measurement behind it, and the protocol says one run is for exploring only. The check runs where the run is launched rather than where the figure is read, which is the only place it can bind |
| 3 | The listing guard checks the description was listed, not only the name | **done** | M1 | 45 | 35 | 90 | 55 | Found by the research: the budget drops descriptions least-used-first and **names always stay**. Two routes were tried and one closed: the host's overflow warning does not reach this harness, checked with `--debug` in `-p` mode. The route that works needs no unverified number — a dropped description cannot be chosen from, so a fire clears a run, and a run without one says so instead of reporting a rate. **Corrected by this session's own review**: the first version counted a canary's fire, which proves nothing, since a canary names the skill and the host keeps names while dropping descriptions. Under the corrected rule **six of eight runs clear and two do not** — one skill's isolated arm at both fixtures, cleared before only by its canary. Cause 1 still stands, on the arm where overflow was plausible and on the other skill's isolated arm |
| 4 | The fixture's `.agents/` rebuilt from the release tag by a `bundle.py` command | **done** | M4 | 75 | 40 | 160 | 95 | `d-5ed7e8-022ac2`. The repository-shaped half stays local and keeps drifting, and the command says so on every run rather than letting the fixture look sound. **Built in `release.py`, not `bundle.py` as the decision's wording says**: `bundle.py` ships to every carrier and `evals/` travels nowhere, so a carrier would get a command for a directory it cannot have. The substance of the decision is untouched and the departure is a `proposed` row for the owner. Run against the live fixture: 141 files from `v0.0.40`, its carrier file kept, `verify` passing |

## Tasks: the cause

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 5 | The instruction-pressure experiment: four levels, each with the skill present and absent, three runs, firing and wrong-firing reported together | **done** | M2 | 150 | 55 | 320 | 140 | The borrowed shape. Levels: nothing; a suggestion; a general obligation; an obligation naming the skill. Where the words are written is a second axis the research named — root file, task prompt, system prompt — and is measured only if the first axis moves anything. **This is the task the plan exists for**; everything above it is the instrument it needs. **Result** (`meta/reviews/2026-12-02-instruction-pressure.md`, 300 sessions, every run valid and every canary fired): a general obligation does almost nothing — 0.021 to 0.042 to 0.083, intervals overlapping — while **naming the skill moves it twenty-seven times, to 0.562**. **Misfire stayed 0.000 at every level**, so the plan's central risk did not come true. The strongest level still fails the gate of 0.8. Wrong-firing was read from the near-miss cases rather than from a skill-absent arm, which the harness cannot run. The axis of *where* the words are written is untouched. **Two follow-up arms stopped on the account's limit and have no verdict**: a routing table naming all nine skills (partial 0.083, level 2's rate, no canary reached) and level 3's wording on a second skill (partial 0.412 against its 0.133 baseline, canaries firing). **Repeat the table arm first**: it is the only shippable form tried, and its partial says it does not work |
| 6 | Whatever T5 selects, written into the bundle and measured again | not started | M3 | 90 | | 200 | | **Waits on the owner's open gate**: an obligation in the root files changes every carrier's every turn. Measured again at three runs. **The owner's at the round of 2026-12-02: nothing is written until the stopped arm has a verdict, and that arm is to be run cheaper.** The design, from this repository's own measurements: the routing table on `lanes`, **isolated** (measured 78 ktok a session against 136 ordinary, and T2 is the proof that isolation does not move the picture), its 16 firing cases and 3 canaries at three runs, its 6 near misses at one — 63 sessions, about 4.9 Mtok and 9 minutes against 75 sessions and 8.5 Mtok as it was launched. What it gives up: this wording's misfire is exploratory, read from one run, which level 4 already measured at 0.000 over the same cases. `--model` was considered and refused: the model is what is being measured, so a cheaper one would need all four levels re-baselined and would cost more, not less |
| 7 | Which of the method's always-rules stop being skill text and become hooks | **done** | M3 | 90 | 75 | 200 | 130 | **Waits on the owner's open gate.** The host's own guidance for a rule that must hold every time is a hook. The method has at least one such rule per skill, and a hook is the one surface the model's choice does not stand between. **Analysis done** (`meta/reviews/2026-12-02-rules-that-want-a-hook.md`): the always-rules fall in three kinds and the gate as put has no candidates. The rules worth hooking **already moved** — this repository's privacy, question-format and live-state hooks all fired and held this session. The two rules that actually broke, five and eleven times, are the manifest's measured cells and the hand-off's word cap, and **neither wants a hook**: the tool holds the number and makes the writer guess it, so the fix is `--write` on the measurement, not enforcement. The rest are judgements no hook can hold. **The gate that remains is whether that change is made**, which is smaller than the one asked. **The owner answered it on 2026-12-02: both, with `--write`.** `release.py measure` prints every measured cell of the frame beside what the tools compute and the hand-off's words against its cap, and writes each disagreeing *Today* cell — the figure and its date, in the form the cell chose, and nothing in the cap column beside it. `i-5ed7e8-929771` closes on its third appearance. **Two things the first run of it found:** the export was already 316 bytes over its cap, from this session's own two changes to the shipped tool, so the figure had never been read between builds; and `--write` leaves the prose beside a figure stale (the cell still said *31 bytes under the cap*), so that cell no longer restates a margin the tool does not maintain. The hand-off is counted and its overage named; the words themselves are not cut by the tool, since which sentence goes is a judgement |

| 12 | A description that claims the moment it owns, screened on `lanes` | **screened; the deciding run is open** | M3 | — | 95 | — | 180 | Added 2026-12-03, the owner choosing it over repeating the table arm: the table's verdict feeds a gate he has not opened, while a description ships by itself. **Reading the cases first changed what to write:** the description already shared the requests' words (`parallel agents` against `agentes paralelos`) and fired in one session of fifty, so lexical overlap is not the explanation — what it lacked was a claim on the moment. The candidate is 245 characters, inside the 250 a light skill may ship, and copies no case (the held-out rule is now a check, `held_out_problems`, clean over all 25). **One run, both halves: fire 0.375 (0.185 – 0.614) against a baseline of 0.021, misfire 0.000 (0.000 – 0.390), every canary firing, no errors, 28 sessions and 4.55 Mtok.** The interval excludes the table's 0.083 and contains level 3's 0.562. It does not reach the gate of 0.8, and **six near misses cannot clear a bar of 0.1**. `meta/reviews/2026-12-03-the-description-that-claims-its-moment.md`. **Open:** the three-run arm that would make this a figure that decides (`d-5ed7e8-573e12`), 75 sessions and about 8 Mtok |

## Tasks: the record

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 8 | The next changelog corrects the figure 0.0.40 published for one skill | **done** | M4 | 30 | 35 | 60 | 45 | `d-5ed7e8-8bfc8c`. Says what was measured again, with which model and interval, and that the earlier figure does not reproduce; it cannot say why, and does not pretend to. Written into `[Unreleased]`, so no release is cut as a side effect. **The cap bit exactly as the decision predicted, and harder:** the export had 681 bytes of headroom, so the entry was cut four times to fit and lost, among other things, the sentence telling carriers to read a trigger figure with its run count. It now ships 31 bytes under the cap. **No further entry fits until room is made**, which is a decision about what the bundle ships and belongs to the owner, not to a task |

| 11 | The export's room, and the pending decisions the owner had not seen | **done** | M4 | — | 55 | — | 110 | Added 2026-12-02, in the round of the pending decisions. **The five rows an agent took because they were reversible were walked one by one and confirmed**, one of them with a change the owner asked for: the live state now names its fallback session id as the fallback and says two sessions in one clone write over each other. The count of them was then found unable to fall — it read the `reverse:` marker and ignored the owner's look, so it still said five after all five were confirmed; fixed test-first. **The export:** the shipped list of received proposals had grown to 798 rows and 30 KB with no bound, and now holds six releases of ids (`d-5ed7e8-819273`), which freed 12.4 KB — not the ~28 KB estimated when the option was put, and the estimate is left as it was made. The sentence the cap had cut from the 0.0.40 correction is restored. **Open, and the owner's:** 28 decisions he took in October carry reasons an agent wrote (`i-5ed7e8-5ffb19`), which no tool can clear |

## Tasks: what delegating costs

Added 2026-12-02 at the owner's observation, after six delegate runs in one session gave the first figures.

**The trade-off, measured on this session.** Six delegate runs spent **271 ktok** of their own, and what came
back into the controller's context was six reports of at most 800 words each, **about 6 ktok**. So roughly
forty-five tokens are spent outside the controller's window for every one that enters it. The owner's reading
is confirmed in direction and now has a number: delegating buys context at a steep token price, and the price
is paid in initialisation and briefing, which is why it does not fall with task size.

| # | Task | State | Milestone | Est. (min) | Actual (min) | Est. (ktok) | Actual (ktok) | Notes |
|---|---|---|---|---|---|---|---|---|
| 9 | How much a cheaper model costs in quality, by kind of task | not started | M5 | 180 | | 400 | | **The owner's, 2026-12-02, explicitly not now.** The standing rule is already the cheapest model a task allows, and nothing measures *allows*. Needs a task taxonomy first — today's six runs were research, a page fetch and a code review, and the code review was the one that found a real defect while a research round returned a claim that was wrong. So the kinds plainly differ and the rule is applied by guess. Each kind run on two models against the same brief, graded on whether the finding survives a check. **Scoring is the hard part and the reason this is not cheap**: a research round's quality is whether its claims hold at the primary source, and a review's is whether its findings reproduce |
| 10 | The context-versus-tokens trade-off of delegating, recorded where a session reads it | not started | M5 | 45 | | 100 | | The ratio above, re-measured over more than one session before it is written anywhere a carrier reads. One session's six runs is a figure, not a rate |

## The split

```toml
# lanes
[main-thread]
branch = "plan/next-phases"
files = ["sources/**", "meta/**", "evals/**", ".claude/**", ".agents/**", "MANIFEST.md", "AGENTS.md", "CLAUDE.md"]
```

One lane, for the same reason as the plan before it: every task here writes the evaluation harness or the
skills' own text, and a second lane touching those collides on its first commit. Tasks 4 and 8 are separable
by file set, but each is under an hour and splitting them would cost more in branch handling than it saves.
