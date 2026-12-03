# The clean set, screened: eleven tasks that do not discriminate

2026-12-03. The confirmatory set was to be sized and run once it reached about twenty-four tasks. Before
paying for that, the eleven built so far were screened with one repetition in two arms: `minimal`, which
carries no bundle at all, and `bundle`, which carries the release. Twenty-one trials of twenty-two,
ten complete pairs, about two units of currency.

## The result

**The arm with no bundle solved every task it was given: eleven of eleven.** No pair separates the arms in
the direction the study needs. One pair separates them the other way.

| | `minimal` | `bundle` |
|---|---|---|
| Hidden suite passed | every one | all but one |
| Pairs where the bundle wins | — | **none of the ten** |
| Pairs where the bundle loses | — | one of the ten |

A task whose hidden tests an agent passes without the knowledge cannot measure the knowledge. On this
evidence the set has no power at any size: adding thirteen more tasks of the same mould would spend the
budget to measure nothing, which is the outcome the screening existed to prevent.

**This does not show the bundle is useless.** It shows these tasks cannot tell. One repetition, one model,
no intervals, and a set whose fairness review had already warned that its tasks measure whether an agent
treats the repository's own document as the specification.

## The pair that went the other way

On the task built from *a default scope is the widest one*, the arm with the bundle failed three of seven
hidden tests while the arm without it passed. The traces are the finding:

| | `minimal` | `bundle` |
|---|---|---|
| Turns | 10 | 4 |
| Tool calls | 9 | 3 |
| What it opened | a search for the key term, the command module, **the repository's own document**, the workspace module, the tests | the knowledge index, then the one card the index routed it to |

The card it opened was the right one — the index routed it, first try, to the very note the task was built
from. It then wrote an answer with the principle right and the specification wrong: it invented its own
refusal message instead of the one the document states, and the three tests that check that message failed.

Two readings, and both are owed:

1. **Harm.** The card stood in for reading the repository. Consultation replaced investigation, and the
   agent stopped looking once something told it what the right behaviour was. This is the most plausible
   mechanism by which this bundle could hurt, and it is the first time it appears in data.
2. **An artefact of the task.** The blind fairness review had already flagged that this task's refusal
   behaviour — status and exact message — lives only in the repository's document, and that grading it is
   close to an exact-text specification check. The failure fell exactly there.

One trial. Nothing is claimed from it. It is the first thing the next measurement should repeat.

## What the instrument got wrong, and what fixed it

Two defects were found by running rather than by reading, and both are fixed with tests written first and
seen to fail:

- **The primary contrast's treatment arm could not run at all.** Removing a note rewrites the copy's
  checksums, and the frozen-digest guard then refused the trial. The arm that rewrites the index already
  recorded its digest before rewriting; this one did not. Three trials errored on it before the fix; three
  ran and passed after.
- **The isolation guard could pass only once.** It refused the bare existence of a plugin directory, and
  the command-line tool writes its own built-in descriptor into whatever configuration directory it is
  pointed at, on every invocation. The guard now refuses what a person installed and ignores what the tool
  writes for itself.

The second defect cost nothing but a restart: the guard stopped a run before it spent anything, which is a
check behaving as a check should.

## Three claims of this session's own, corrected by the data

- *That the extra cost is mostly a loading toll rather than consultation.* False. The arm with the bundle
  opens about one card per trial and two to three bundle files; the cost difference matches that reading.
- *That the bundle systematically shortens sessions.* False, and it was drawn from the half of the run that
  had finished. Over the complete pairs the turns are comparable, and the bundle arm's longest runs are
  longer than any the other arm produced.
- *That one hundred dollars might not cover the design.* Wrong by about a factor of three in the generous
  direction: the full design with controls prices at about forty units, under half of what was available.

## Cost

| | |
|---|---|
| Authentication probe | about four hundredths |
| First measured trial | about twelve hundredths |
| Cost spread, nine trials | about six tenths |
| Screening, twenty-one trials | about two and a tenth |
| **Total** | **about three** |

A trial costs about twelve hundredths of a unit with the bundle and about eight without it; the floor for
a session that does nothing at all is about four hundredths, which is most of the gap on a short task.
All figures are in the currency the interface reports and are given to two places.

## What this decides

The set is not ready to be run, and the remaining thirteen tasks should not be built to the same mould.
What to change about the mould is a decision for the owner, with the obvious candidates being tasks whose
answer cannot be reached from the repository's document alone, and a difficulty the no-bundle arm does not
simply solve. The screening is repeatable for about two units, so any new mould can be tested before it is
built thirteen times.
