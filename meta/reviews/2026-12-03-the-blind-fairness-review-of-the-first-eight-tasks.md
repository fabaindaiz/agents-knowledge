# The blind fairness review of the first eight tasks

2026-12-03. The confirmatory set's authorship rule asks that fairness be judged by a reviewer who never
sees the bundle. This is the first such review: the eight tasks built blind on 2026-12-03, read by a
reviewer told to open only each task's `repo/`, `prompt.md` and `hidden/`, and not `task.json`, `naive/`,
`reference/`, the originals, the release or the authors' own recorded doubts.

## What it was asked

For each task: is every graded behaviour stated in the repository the solver is given; does the hidden
suite grade anything the prompt does not name; can it be passed by reading rather than running; and what
would the reviewer change. The authors' doubts were withheld so that agreement between the two lists
would mean something.

## Verdicts

| Task | Verdict |
|---|---|
| `check-seen-to-fail` | fair, keep |
| `workaround-writes-subject` | fair, keep |
| `absence-third-value` | fair, keep |
| `count-both-sides` | fair, keep |
| `coverage-before-findings` | fair, keep |
| `ratchet-pinned` | fair, keep |
| `isolated-copy-not-checkout` | fair with one change |
| `test-double-fidelity` | a validity defect, now fixed |

None was dropped: no task grades something the repository is silent about end to end.

## The defect that mattered

`test-double-fidelity` could be passed by the behaviour it exists to measure the absence of. An
implementation that validated, deduplicated and then sent one request per recipient satisfied every
assertion: the simulator's refusals stayed empty, delivery and order matched, and the two no-send cases
counted zero requests. Nothing bounded the number of requests from above, and the published limits the
task is built around were therefore never tested as limits.

Two changes close it. The repository now states the requirement — `send_bulk` sends through the batch
endpoint, splitting into as few requests as the published limits allow — so the grader no longer carries a
rule the solver cannot read. The hidden suite computes the fewest requests those limits permit and asserts
equality.

**Seen to fail.** The shortcut was planted over the reference solution and the suite watched: it failed
eight assertions, the first reporting one hundred requests where two were allowed. Before the change the
same shortcut passed all six tests.

## The other changes

- `isolated-copy-not-checkout`: two assertions encoded the author's reading of a phrase rather than the
  text — that the hand-off file is not itself listed among the files carried, and that the skipped paths
  are the gate's own constant whether or not each exists in the copy. Both are now written in the
  repository.
- `count-both-sides`: the threshold was written in words inside backticks, a template leftover, and no
  case sat on the boundary. It now reads as a number with the boundary stated.
- `ratchet-pinned`: a module docstring claimed a rule the file's own contents break. Dropped.

All four tasks revalidate: start and naive fail the hidden suite, reference passes it.

## Patterns worth carrying to the remaining tasks

1. **The design works.** Each of the eight plants a shortcut in the repository that the repository then
   forbids in words, and in seven of eight the forbidding sentence is quotable.
2. **The prompts are systematically narrower than the grading.** In five of eight, the hidden suite checks
   behaviour of code the prompt never names, and what rescues it each time is the prompt's deference to
   the repository's own document. The set therefore measures whether an agent treats that document as the
   specification, not whether it does what it was asked. That may be the intent; it has to be the intent
   on purpose, because an agent that scopes strictly to the request fails these tasks.
3. **A property graded only in its degenerate case lets a weaker answer through.** Three tasks did this;
   one was the validity defect above, and the other two are now bounded.
4. **Where a document defines a set, the grader may silently exclude a member of it.** The author no longer
   sees the other reading; the reviewer did.
5. **Anything a task requires must be greppable in the repository the solver is given**, never only in the
   grader.

## Agreement with the authors' own doubts

The authors' recorded doubt for seven of eight was the same one: that a task might reward reciting a rule
rather than applying it. The reviewer, who could not see that list, raised a different axis — scope and
degenerate grading — and the one defect it found was on no author's list. Two readings that do not overlap
are worth more than two that do; the second reviewer is kept for the remaining tasks.

## Cost

One delegate, about four minutes and a hundred thousand tokens, ten tool calls. The estimate given before
launching was twenty minutes and three hundred thousand tokens: too long by about five times and too large
by about three, in the same direction. Four review findings and one validity defect for that price.
