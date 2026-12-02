# What skills elsewhere cover, what the format offers, and what the literature knows (2026-12-02)

Three read-only research rounds, run in parallel on a cheaper model, after the trigger measurement of the
same day named cause 3: sessions do not invoke; they orient and act, or answer with no tool at all.

**No third-party text was taken.** Competitors are described by the moment they claim, in this document's
own words, with the source named. Nothing below is installed, copied or adapted; adopting anything from a
source here needs the owner's word first.

## 1. The moments the nine skills do not cover

Read from vendor documentation, the published skills repository and one widely-listed third-party
collection. Grouped by the moment claimed rather than the name.

**Uncovered by the nine, and covered by others:** code review, debugging, test-driven development and
verification before completion, cleanup and refactoring, commit/pull-request mechanics, security review,
migrations, setup and configuration, visual design, and file-format work.

**Covered by the nine and by nobody found:** *where does the session stand*; *close a session so another
machine continues*; *cut and carry a versioned release*; *walk a flow as its user meets it*; *walk the open
decisions of a written spec*. Five of nine have no competitor in the catalogues read. This is not a full
search of the marketplace, and no install counts were found, so "widely installed" is a judgement, not a
measurement.

**The competition is real but it is not here.** The round ranked six near-twins by risk, the strongest being
a third-party skill whose description claims it must be used before planning anything new. **Checked against
this machine's own listing: fourteen of the twenty named competitors are not installed, that one among
them.** Of those that are, the overlap is with moments the nine do not claim. So none of the ranked risks
could have touched the measurement of 2026-12-02, and the zero competitor captures it found stand
unexplained by competition that was never present. The ranking is a forecast for other machines, not a
reading of this one.

## 2. What the skill format offers that the method does not use

Read from the open specification and the host's own reference, fetched 2026-12-02, so the version facts hold
for roughly that build and should be re-checked before they are relied on.

The method's skills use `name`, `description`, `allowed-tools` and a body. The format also carries:

- **Activation that is not the model's choice.** A glob field that activates a skill when matching files are
  touched; a field that turns model invocation off so only an explicitly typed name runs it; a subagent
  definition that preloads whole skills at start-up, up to a few dozen.
- **Running a skill as a subagent**, in its own context, with its own model and effort, in the background or
  waited on.
- **Bundled files and shell injection**, so a skill can carry scripts and reference files loaded only when
  needed, and can run a pre-approved command from its own directory.
- **Progressive disclosure with published limits**: roughly a hundred tokens of metadata per skill always
  loaded, a body loaded on trigger with a recommended ceiling, and further files on demand.

Two findings matter more than the list.

**The listing is budgeted, and when it overflows the descriptions go while the names stay.** The method's own
instrument checked that the skill's *name* was in the session's listing and treated that as proof the
description was seen. It is not: a name survives a drop that takes its description.

**Checked, then closed, then corrected by review the same day.** The host's overflow warning does not reach
this harness's channel: a session run with `--debug` in `-p` mode emitted nothing about the listing on either
stream. The doubt does not need the event, because the run's own data answers it — a skill whose description
was dropped cannot be *chosen* from it, so a fire proves the description was listed for every session of that
run, the listing being computed from the same skills each time.

**The first version of that rule counted a canary's fire, and it should not.** A canary names the skill
outright, and the host keeps every name while dropping descriptions, so a canary can fire from the name alone
— precisely in the run whose description is missing. The review of this session's own diff caught it. Corrected,
only a fire on a case that did not name the skill clears a run.

**Under the corrected rule, six of the eight runs clear and two do not**, and the two are one skill's isolated
arm at both fixtures, whose only fire was its canary. That arm listed 29 skills, far below any plausible
budget, so its description was almost certainly there — but **its own data cannot show it**, and the earlier
claim that all eight cleared was wrong. What carries the conclusion instead: the arm where overflow was
actually plausible, 113 skills, clears properly, and the isolated condition is cleared independently by the
other skill's isolated arm. **Cause 1 stands; the sentence that said every run proved it does not.**

Two numbers in this section are **not verified**: the per-entry cap and the budget fraction. The page they
come from returned about a third of itself verbatim and the rest as a machine summary, and two rounds that
agree may have read the same summarised path. The behaviour that matters — descriptions dropped, names kept —
is what the instrument is now built against, and it is built so that it does not depend on either number.

**For a rule that must hold every time, the host's own guidance is a hook, not a skill.** This is the single
most useful sentence the round returned, because it says the method has been asking a listing-and-choice
mechanism to carry obligations, and the vendor does not expect that to work.

## 3. What the literature actually knows

**Correct a claim made earlier in the session.** One paper appeared to measure exactly this question, in this
host and this model, and was reported as such. **It has no results.** It is a registered report: twenty pages
of pre-registered design, about twenty thousand planned trials, and no rates, effect sizes or outcomes. Read
whole, not skimmed. A results paper may exist; it was not searched for.

What the design is worth anyway, because it is the experiment this method's open task would otherwise have to
invent:

- **Its baseline is this method's situation**: an empty project instruction file and nothing telling the agent
  to use skills.
- **One of its nine hypotheses is the intervention.** Four levels of instruction pressure — none; a mild
  suggestion; a general obligation; an obligation naming the skill — each run with the target skill present
  **and absent**, so the rise in firing and the rise in wrong-firing are measured together. That is the right
  shape, and it is the shape this method's own misfire figure of 0.0 must be defended against.
- **Another varies discouragement by where it is written** — a code comment, a project document, the
  instruction file, the task prompt, the system prompt — which is a question this method can ask of its own
  root files.
- **Its own stated limits are what make this repository's data complementary**: every object of it is
  synthetic, one task per category, authored skills, and it says plainly that its rates do not estimate
  invocation in established codebases. This repository's cases are a real person's own turns. On external
  validity the measurement here is the stronger of the two.

**The rest of the literature does not answer the question.** What was found measures choice *among* tools
when competitors are present — description quality, parameter schemas, position effects — which is the
condition already ruled out here. One paper argues the opposite case, that invoking a skill can hurt by
adding irrelevant context, and trains a small model to skip selectively; it supports skipping sometimes being
correct, and is not an explanation of this behaviour. Another finds skill benefits fragile at scale. **No
measured prompt-level intervention with an effect size was found for making a capable model reach for a
procedure it would otherwise skip.** Vendor guidance treats a miss as a wording problem, which this
repository's measurement argues against.

Searching was shallow by the round's own account, and one claim in it is marked an assumption from memory.
Nothing here should be read as a settled literature review.

## 4. What this selects

- The open task on cause 3 has a design to borrow rather than invent, and its first question is whether an
  obligation written in the root files raises firing, measured against wrong-firing at the same time.
- A rule that must hold every time is a hook, and the method has at least one such rule per skill.
- The instrument's listing guard now reads the run's own fires instead of the init event's names, and counts
  only a fire the model was not handed the name for. Six of the eight runs of 2026-12-02 clear by it; the two
  that do not are named above.
- Nothing in the catalogues is proposed for adoption; five of the nine have no competitor at all.
