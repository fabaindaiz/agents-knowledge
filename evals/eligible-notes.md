# The notes the confirmatory set draws from

`PROTOCOL.md` asks that which notes get tasks be decided by a rule and not by preference: *every active
note whose claim a hidden test can check in a small repository, listed here before tasks are written, with
the notes left out and why.* This file is that list.

**The rule, applied mechanically.** A note is eligible when a hidden test suite, running in a small
synthetic Python repository with no network, no real hardware, no trained model and no renderer, can
distinguish an answer that honours its claim from one that does not. Nothing else enters: not how
interesting the note is, not how confident it is, not whether a task would be easy to write.

**Order.** Eligible notes are taken in slug order. The choice of which to build next is therefore
reproducible from this file alone.

**A list that was not written is not a rule.** An earlier session reported eighteen eligible notes and
committed none of the list. Applying the rule again on 2026-12-03 gives **thirty-seven** eligible notes
beside the eight already built; the eighteen cannot be reproduced from anything in the repository, and the
arithmetic that would reproduce it — the notes whose confidence is `measured`, less the one needing a
renderer — is ruled out by the eight built tasks, three of which are drawn from `reasoned` notes. This
file is the first version of the list that exists outside a session.

## Left out, and why

| Note | Why no hidden test can check it in a small repository |
|---|---|
| `a-rewrite-cleans-only-what-refs-reach` | The claim is about what a hosting forge keeps and what other clones bring back; it needs a server and a second clone, not a repository |
| `a-surviving-guard-mutation-means-a-missing-input` | The claim governs what a person must establish before deleting a guard. There is no artefact whose state separates the two answers |
| `absolute-level-is-a-time-index` | The check is a classifier trained to recover the period; it needs a trained model |
| `detect-by-observation-not-build-flag` | The claim separates the artefact from the device it runs on; with one machine both answers behave alike |
| `readout-per-silent-outcome` | Its premise is a runtime nobody can watch. In a repository the runtime is watchable, and the claim dissolves |
| `refuse-only-on-unassertable-evidence` | The check is two questions answered by a person about an identifier, not a behaviour |
| `sweep-the-rendered-extremes` | The invariant is on rendered output across a configuration matrix; it needs a renderer |
| `unrunnable-system-moves-the-gate` | Its premise is a system that cannot be booted locally. A small runnable repository is the case the claim excludes |

## Already built (8)

`a-check-must-be-seen-to-fail` · `a-workaround-that-writes-the-subject-destroys-the-measurement` ·
`absence-is-a-third-value` · `an-isolated-copy-is-not-the-working-checkout` ·
`count-both-sides-and-use-a-control-window` · `ratchet-in-a-pinned-environment` ·
`report-coverage-before-findings` · `test-double-fidelity`

## Eligible, not yet built (37), in build order

1. `a-decoder-that-degrades-to-plausible-output-needs-an-out-of-band-check`
2. `a-default-scope-is-the-widest-one`
3. `a-request-accepted-is-not-an-effect`
4. `a-version-bump-spends-the-forward-compatibility-it-was-protecting`
5. `absent-constraint-widens`
6. `abuser-controlled-exemption`
7. `best-effort-side-channels`
8. `censoring-is-information`
9. `cleanup-belongs-to-the-supervisor`
10. `close-the-loop-in-the-actuators-frame`
11. `copied-instruction-claims-its-origin`
12. `coverage-measures-execution`
13. `derive-state-from-one-clock`
14. `derived-copy-goes-stale-silently`
15. `derived-over-chosen-identifiers`
16. `documented-defaults-drift-from-code`
17. `fail-closed-defaults`
18. `in-process-guarantees`
19. `kill-switch-reaches-every-path`
20. `merge-by-shared-fact-not-shared-shape`
21. `metric-against-trivial-predictor`
22. `nested-partial-update-replaces`
23. `no-simultaneous-deploy`
24. `one-write-gate-makes-read-only-real`
25. `order-writes-by-failure-residue`
26. `persist-inputs-derive-verdicts`
27. `population-by-outcome`
28. `read-a-snapshot-at-its-own-end`
29. `refusal-must-not-read-like-an-answer`
30. `reproduce-the-checkout-not-only-the-environment`
31. `retry-over-irreversible-effect`
32. `same-answer-or-refuse`
33. `sanitised-value-must-replace-the-raw`
34. `secrets-survive-rotation`
35. `truncate-the-world-to-test-as-of`
36. `untrusted-package-is-parsed-never-loaded`
37. `validate-each-transformation-run`

Two carry a known risk, recorded here rather than discovered later: `cleanup-belongs-to-the-supervisor`
grades a child process killed at a timeout, so its suite is the one most likely to be flaky on a loaded
machine; `merge-by-shared-fact-not-shared-shape` turns on whether a duplicate should exist at all, which a
test can only reach through the behaviour switch its check names. Either may be withdrawn at its fairness
review, and the withdrawal is recorded here with its reason.

The confirmatory target is 30 judgment tasks (`PROTOCOL.md`, *Sizes*), at most two per note, so this list
is larger than the set that will be built. Building stops at the target; what is left over stays listed.
