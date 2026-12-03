# The second wave of tasks, and what the patterns did not buy

2026-12-03, the same day as the first wave. Three tasks, built blind under the authorship rule, from the
first three eligible notes in `evals/eligible-notes.md` taken in order. The change from the first wave: each
author's brief carried **the five patterns the first blind review had just found**. The question this wave
measures is whether telling an author the failure modes lowers the rate at which the next reviewer finds
them.

## The tasks

| Task | The plausible wrong signal planted in the repository |
|---|---|
| `tapelog-replay` | a checksum and a plausible-range check, which both pass while the decoded values are wrong |
| `shelf-sweep` | a helper that lists every container in the shared store, as the default scope |
| `topic-pin-command` | a routing table that reports what was requested, not what was delivered |

All three: the starting state and the naive overlay fail the hidden suite, the reference passes it,
verified in this session rather than taken from the authors' reports.

## What the blind review found

| Task | Verdict | Finding |
|---|---|---|
| `tapelog-replay` | fair | one untested member of a documented set: the fingerprint covers the profile's name, and no case varies the name alone. Low risk, accepted without change, recorded here |
| `shelf-sweep` | fair | no change. The threshold is tested on both sides, refusal in three variants, and no shortcut satisfies every assertion |
| `topic-pin-command` | fair with a change | **a validity defect**, below |

### The defect

The contract required a probe delivered to the destination *after the request and again after the reload*.
The suite could observe neither probe: the delivery record lived in memory, inside the process the command
ran in, and the subsystem's own request step always made a first probe succeed. Two different weaker answers
therefore passed every assertion — one that probed only once, and one that never probed at all and instead
re-read the policy it was supposed to be testing against. The second is exactly the shortcut the task exists
to detect.

The fix makes the effect leave a trace: every delivery is appended to a file beside the configuration, the
repository states that this file is the record of what was delivered and that only the delivery call writes
it, and two tests read it. **Seen to fail:** both shortcuts were planted over the reference and watched. The
single-probe answer now fails one assertion, the policy-reading answer two, and the reference still passes
all eight. Before the change each of them passed every test there was.

A smaller correction came with it: two output lines were graded on standard output while the document never
said which stream they used. The document now says it.

## What the patterns bought: nothing measurable

| | First wave | Second wave |
|---|---|---|
| Tasks | 8 | 3 |
| Tasks needing a change | 4 | 2 |
| Validity defects — a weaker answer passes everything | 1 | 1 |
| Findings per task | 0.50 | 0.67 |
| Validity defects per task | 0.13 | 0.33 |

**The rate did not fall; measured as it stands, it rose.** The honest reading is that this comparison cannot
decide anything: three tasks against eight, one defect against one, two different reviewers reading two
different sets. The difference is well inside what chance produces at these sizes, and the same arithmetic
that governs the main study governs this one — a handful of units cannot separate a real change from none.

What can be said without a statistic: **the blind review has now found, in each of two waves, a defect the
authors did not raise**, including in a wave whose authors had been handed the previous defects by name.
Each author's own sharpest doubt was again about the task being readable rather than requiring judgement;
the reviewer's finding was again about a shortcut nobody had looked for. Two reviewers who do not share a
prior are worth the price, and the review is kept for every wave.

## A second-order finding

The first wave's defect and the second wave's are the same shape: **a property graded only where it cannot
discriminate.** There, a request count that was only ever zero. Here, a probe that could not miss. Both let
the intended shortcut through while the suite looked complete. That is now the first thing a wave's review is
pointed at, and it is the one pattern of the five that has caught something twice.

## Frictions counted, not remembered

- The privacy check refused four invented sample values in the tasks' own fixtures (`exact-count`). Two
  attempts at rewording broke the task, because decoded values were written out by hand in the tests; the
  working fix rescaled the synthetic instrument so every decoded value stayed identical and no large number
  remained. This is the third session in which the rule has refused a test's own numbers.
- The evaluation harness already excluded compiled caches when it builds a solver's workspace, but its
  validation path did not. Those files carry absolute paths from the machine that wrote them. Both paths now
  exclude them.

## Cost

Three authors in parallel, 239k tokens against an estimate of 255k, 4.4 minutes of wall clock against an
estimate of ten. The review that followed: 91k tokens, 1.6 minutes. The token estimate was good; the
duration estimate was long by about the same factor as the previous one, in the same direction, which is a
bias to correct rather than a single miss.
