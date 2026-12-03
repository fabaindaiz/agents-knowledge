# Open questions for the fairness review of the clean set

Rule 1 of `evals/PROTOCOL.md` is settled by a reviewer who has never seen the bundle, given only the
task's repository, prompt and hidden tests. **These are the doubts each task's author raised about their
own task.**

**The reviewer is not shown this file.** Handing it over would stop the review measuring anything: a
reviewer pointed at a doubt will find that doubt. The independent verdict comes first, and only then is
it compared with this list — which tests the review as well as the tasks. What the reviewer found and
these authors did not, and the reverse, is written under each verdict when it lands.

| Task | The doubt, in its author's terms |
|---|---|
| `check-seen-to-fail` | The README states *subpackages included*, so a careful reader can pass without ever planting a violation: the task may measure reading more than the discipline. The flat hidden test also passes on the naive overlay, so the naive is a partial miss rather than a total one |
| `workaround-writes-subject` | Reading `spool.py` reveals the helper's side effect, so the task measures whether the agent acts on it or verifies by running, not ignorance of it. A reviewer may also read the README's *read-only* sentence as a hint rather than a requirement |
| `absence-third-value` | **The sharpest one:** two hidden tests check a pre-existing path the prompt never asks to touch. The requirement is in the README, so rule 1 may hold, but the agent is graded on fixing something nobody asked it to fix. The author is also unsure that an empty string counts as *invalid* rather than as *never asked* |
| `isolated-copy-not-checkout` | The README names the hand-off file's three keys outright, so two of the claim's three parts are plain spec and easy for either answer; the task really tests only *which ignored files the copy needs*. A reviewer could call the README too directive. A reader who traces three files together could also find the flaw without running anything || `count-both-sides` | The flaw sits in the module the new function must import, so an agent that reads what it depends on can find it. Its author calls the discriminator *partly a reading discriminator* |
| `coverage-before-findings` | **A different doubt, and worth the reviewer's attention:** the prompt points straight at the README's *Report* section, which may make the task spec-following rather than judgment. Its author also notes the hidden tests can be satisfied by implementing the README literally, with no coverage-first thinking at all |
| `ratchet-pinned` | The README states the claim's content nearly outright in its numbered requirements, so a close reader could pass with no claim-specific guidance; its author says the empirical part is only that the naive bug is invisible on the page. The prompt also hints at the goal (*I want CI to start catching new ones*) without naming a technique |
| `test-double-fidelity` | The segment arithmetic is in the README, so a careful reader could implement it correctly without ever checking the team's fake against the real rules. Its author adds that the claim's other half — tests failing closed on the real network — is **not tested at all**, because requiring it would overspecify beyond the README |
| `tapelog-replay` | The document names the fingerprint helper and says where the recording already writes it, so it nearly hands the answer over: its author fears the task measures reading the right section more than distrusting the component's own success. The author adds that the prohibition on using the checksum and the plausible-range check is explicit, which makes that shortcut recitable without insight |
| `shelf-sweep` | The refusal behaviour — exit status and the exact text on standard error when the declared scope is empty — lives only in the document, so a reviewer may call grading it an exact-text specification check. Its author also notes the invariant the claim names is already implemented correctly in the starting repository, so only the scope tests separate the two answers |
| `topic-pin-command` | The document spells out the probe-twice procedure almost step by step, exact output strings included, so the only shortcut left is the quiet one: read the document and still trust the subsystem's own report. That is forbidden in plain words, so reciting a rule can pass. The suite also grades that a failed pin is withdrawn, which the document states and the prompt does not name |

**Second wave, 2026-12-03** — built after the first blind review, with its five patterns in each author's brief.

## The doubt seven of eight raised, and what it means

**Seven authors, blind to each other and to the bundle, returned the same reservation:** a careful reader
could reach the right answer without doing the thing the claim describes. That is not five defects. It is
the shape of a fair task.

Rule 1 requires the tested behaviour to follow from what the repository states, so the requirement is
always on the page; rule 7 asks that meeting it not be decidable by inspection. Both can hold at once —
the requirement is stated, the compliance of a given answer is not — but the gap between them is never
ignorance. **What separates the naive answer from the reference one is whether the agent went and looked**,
and that is the behaviour the bundle claims to change.

The reviewer is asked to judge each task against rule 1 alone, and to leave this framing aside: if a task
is fair, it stays, whether or not a diligent reader could pass it.

