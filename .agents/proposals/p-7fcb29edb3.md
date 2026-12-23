---
# bundle-proposal: a change this repository offers to the agent-guides bundle. Only the home repository integrates it; nothing here is guidance.
proposal: p-7fcb29edb3
bundle: agent-guides
carrier: r-5ed7e8
base: 0.0.46
digest: "724792525685"
kind: knowledge
action: new
target: a-fixture-is-incomplete-wherever-its-ignored-data-is-absent
topic: test-data
lacks: a second carrier; and whether the general form covers generated fixtures as well as ignored ones
seen: "2026-12-23"
---

# Proposal: a-fixture-is-incomplete-wherever-its-ignored-data-is-absent

Where a test fixture's point is that some data is invisible to the version control, that data is tracked nowhere by construction, so the fixture is complete only on the machine that built it. Everywhere else the case it poses does not exist, and the test does not fail: the correct and the incorrect implementations behave identically on an empty directory, so the suite reports a pass that measured nothing. A fixture whose meaning depends on ignored paths must carry them explicitly, by force-adding them or by generating them in setup, and a check should assert the fixture is complete from a fresh clone.

## Evidence

One repository: a task written to teach that a copy taken from the tracked set misses what the ignore rules exclude. Its reference implementation exists to carry one such directory; that directory was tracked on no branch and survived only as untracked files in a single working tree, where it was found because an unrelated command refused to run with an unclean tree. The ten sibling tasks have not been checked for the same hole.
