# Where the three slowest shards spend their time

Written 2026-12-28 from one measurement lane, run by one agent on a 12-CPU machine. It serves roadmap item
`i-5ed7e8-14398a`, whose last open question was: the suite's critical path is three shards (the module
`meta/tests/test_review_pilot.py`, and the classes `Privacy` and `Verify` of `meta/tests/test_bundle.py`), and
"their fixtures are the next thing to measure". Nothing in the tools or the tests was changed; the experiments
below ran in a scratch directory outside the repository and their code was discarded.

## What could not be measured

- **The contended figures the roadmap quotes (about 32 s, 20 s, 20 s) were not reproduced exactly.** The shards
  were timed alone (uncontended) and then four at once. Other work on the machine (load average 1 to 3.6 during the
  runs) makes every figure here a lower bound for a busy host.
- **The end-to-end gate was not timed.** The saving is projected from shard times, not measured through
  `release.py commit`.
- **The second-largest cost of `Verify` after the first fix was sized, not attributed to a line.** It was profiled
  (see below) but no experiment removed it.
- Timings are wall clock from `time.time()` around each test, one to two repeats each, so differences under about
  5% are noise.
- Under the profiler every number inflates (about 2x); profile figures are used for proportions only, never as costs.

## In one paragraph

**The premise holds, but not as the roadmap guessed: it is not the fixtures, it is one function called again and
again.** None of the three shards spends its time on subprocesses, git repositories, sleeps or building trees. The
review-pilot module spends about nine tenths of its time re-executing the 13.8k-line carrier tool as a Python module
564 times, because a helper is not cached (its sibling helper is). `Privacy` and `Verify` spend about nine tenths and
about half of their time re-parsing that same tool's syntax tree on every call of the privacy check. Two small,
behaviour-preserving memoisations would take the three shards from about 22 s, 12.5 s and 11 s down to about 0.4 s,
2.6 s and 6.4 s uncontended. Nothing here supports a restructuring of the test fixtures.

## The three shards, alone

Each shard was run alone with a per-test timer (one `unittest` run, results saved to JSON before anything was
aggregated; raw files in the scratch directory, not committed).

| Shard | Tests | Alone, run 1 / run 2 | With three other shards at once | The part that dominates |
|---|---|---|---|---|
| `test_review_pilot` | 8 | 22.0 s / 21.8 s | 25.9 s / 25.4 s | one test, 18.5-18.9 s (about 86%) |
| `test_bundle.Privacy` | 28 | 12.6 s / 12.4 s | 17.0 s / 15.6 s | no test over 1.9 s; cost is shared (median test 0.24 s) |
| `test_bundle.Verify` | 17 | 11.3 s / 11.3 s | 14.8 s / 13.4 s | three tests of 2.3-3.2 s, about 8.7 s together |

So the contended figures in the roadmap (about 32, 20, 20 s) are what a busy four-process run turns these into; a
machine at rest takes about two thirds of that. The slowdown under contention is real (20-45%) but the floor is the
work itself.

## Prediction against result

Predictions were written to a file before each measurement.

| # | Prediction | Result |
|---|---|---|
| P1 | The pilot module's 32 s sits in two tests, the diff-set test and the two-workspace test (copy, `git init`, apply); the other three are under 1 s. | **Half refuted.** The diff-set test is 18.5-18.9 s, but the workspace test is only 3.1-3.3 s, and the other six are 0.00 s. The module is 22 s alone, not 32 s; the 32 s was contention. |
| P2 | `Privacy` is dominated by per-test subprocess launches (each 0.3-1 s). | **Refuted.** 49 `subprocess.run` calls in the whole class, 0.1 s in total. |
| P3 | `Verify` is the same shape: `make_bundle` is cheap, the cost is subprocess-launched verify calls. | **Refuted.** Zero subprocess calls. |
| P4 | The diff-set test's time is the scan of the active notes for the placebo choice, repeated per task load. | **Refuted as stated, right about the location.** The scan is in the right function, but the notes are not the cost: 564 calls re-execute the tool module (about 21 ms each, 11.8 s of 12.5 s profiled). |
| P5 | Caching that helper takes the module from about 22 s to under 5 s. | **Held, and was too cautious.** 21.4 s and 21.9 s before, **0.4 s and 0.4 s** after, all eight tests passing. |
| P6 | `Privacy` and `Verify` are dominated by the in-process privacy scan, and the four slowest tests hold over half of each class. | **Half held.** The scan dominates, but in `Privacy` the cost is spread (28 tests, 45 calls of the check), and in `Verify` three tests hold about three quarters. |
| P7 | Memoising the tool-text extraction cuts `Privacy` from about 12 s to 2 s and `Verify` from 11 s to 5 s. | **Held, within error.** `Privacy` 12.9 / 13.2 s to 2.6 / 2.6 s; `Verify` 10.4 / 11.5 s to 6.3 / 6.5 s. |

## What the time is spent on

### `test_review_pilot` (22 s alone)

One test, the diff-set test, is 18.5 s. It calls `diff_set()` once (six task loads) and then `H.load_task` six more
times. A task load for a target task calls `pick_placebo`, which for each of about 65 active notes calls the
harness's `_bundle_tool()` (twice: once to read a note's topic, once to read its text). `_bundle_tool()` builds a
module object from the 13.8k-line tool and executes it, with no cache. Measured: 564 calls in one `diff_set`, 21
ms each, **11.8 s of 12.5 s profiled (95%)**; one `load_task` of a target task is 1.7 s, of a neutral one under a
millisecond (the neutral tasks pick no placebo). The sibling helper `_release_tool()` two lines below already has
`functools.lru_cache`; `_bundle_tool()` does not.

The tool is already loaded once by the test support module under another name, so this is the fourth copy of it in
one process, not the first.

### `test_bundle.Privacy` (12.5 s alone)

The profile shows `privacy_check` called 45 times and `bundle_text` 45 times, **25.5 s of 28.6 s profiled (89%)**.
`bundle_text` walks every file the bundle ships and, for each Python file, `ast.parse`s it and walks the whole tree
for string constants (it exists so that a quote of the bundle's own text is not flagged). Its input is the home's
own shipped tree, which is the same on every call in a test run; the work is done again each time. Uninstrumented, one call is **0.254 s**
(900 kB of text out). 45 calls at that figure is about 11.4 s of the 12.5 s. The tests themselves are cheap:
temporary directories under a millisecond, git work negligible.

### `test_bundle.Verify` (11.3 s alone)

`verify_problems` runs the privacy check inside it: 20 calls of `bundle_text` out of 22 verifications, **10.5 s of
21.2 s profiled (50%)**, plus a scan of about 6 s (`_privacy_scan`). The remainder is spread over text checks of
the real bundle (`_ids_beside_domain` 2.3 s, `material_problems` 2.1 s, invisible-character scan 0.9 s, each over
the real release in three tests that verify it). That is why memoising `bundle_text` gives a smaller gain here
(about 5 s of 11 s) than in `Privacy`.

## What would make them cheaper, and the risk of each

**Option 1: cache `_bundle_tool()` in the harness (`functools.lru_cache`, as `_release_tool()` does).**
Experiment: the pilot module from 21.4-21.9 s to 0.4 s, all tests passing. Saves about 21 s on the critical path.
*Risk:* low. It changes a file under `evals/`, not a shipped tool. The one behavioural difference is that all callers
now share one module object; nothing in the repository mutates it (a search of the calls shows only the harness uses
it). If a test relied on re-executing the tool to pick up an edit mid-run, it would break, and none does today.

**Option 2: memoise `bundle_text(tree)` in the tool, keyed by the shipped files' paths, sizes and modification
times.** Experiment (a scratch monkeypatch, discarded): `Privacy` 12.9-13.2 s to 2.6 s; `Verify` 10.4-11.5 s to
6.3-6.5 s. Saves about 10 s and about 5 s. *Risk:* medium. It is a change to `sources/bundle/tools/bundle.py`, which
ships to every carrier, so it goes through a release and its whole review; a stale cache would make the privacy check
excuse a quote it should flag (a false negative in the privacy guard), which is the worst failure that guard can
have. The key must therefore include every file's mtime and size, or content hash, not only the tree path; keying
by path alone would be wrong. An in-process cache for the length of one run cannot go stale across runs, which is
the property that makes it acceptable. A cheaper variant that touches no shipped code: have the *test* support
module patch `bundle_text` for the duration of the suite with the keyed cache above (the experiment's form).
*Risk of that variant:* lower for carriers, but it means the tests no longer exercise the real `bundle_text` on
every call, so one test of its own must still call it unwrapped.

**Option 3: build fixtures once per class instead of once per test.** *Not recommended.* The fixtures are not
where the time is: `make_bundle` and the temporary directories cost under a millisecond each, and 49 subprocess
launches cost 0.1 s. This would add shared mutable state between tests for no measurable saving. This is the
premise the lane was given, and it is rejected by the data.

**Option 4: nothing.** Defensible only if the gate is already under the host's timeout; it is not reliably so, and
the two options above are cheap.

## A shard nobody listed

While timing the shards together I ran `meta/tests/test_release.py` as a fourth process, to create the contention.
Alone it takes **33.2 s** (run once), longer than the review-pilot module's 22 s, and 35.6-35.8 s with three others
running; its slowest test is 4.6 s and the rest is spread thin (a long tail of tests of 1-2 s). It was not
analysed, so its cause is unknown. **If Options 1 and 2 land, this module, not the three named in the roadmap,
becomes the critical path** (about 33 s alone). Measuring it is the next question, and it is also the module the
fast tier runs.

## Recommendation

1. **Do Option 1 now.** One line in the harness, 21 s saved on the critical path, almost no risk, verified on the
   whole module.
2. **Do Option 2 as part of the next release's work, and choose the scoped variant first** (the cache keyed on file
   paths, sizes and mtimes, held in the test support module) if the shipped tool must not change before a cut. The
   in-tool form is the better long-term home but is a release item and carries the privacy-guard risk above.
3. **Do not restructure the fixtures.** They are not the cost.
4. **Do not close item `i-5ed7e8-14398a` yet**: measure `test_release.py` (33 s alone) before declaring the critical
   path solved, because with the three named shards fixed it becomes the slowest module. If, after that, the suite
   is under the host's tool timeout with room to spare, close the item.

The projected suite figure is not measured: with the pilot at 0.4 s, `Privacy` at 2.6 s and `Verify` at 6.4 s, the
longest shard in a four-at-a-time run would be about the 33 s of `test_release.py`, against 32 s for the longest
today, so **the critical path barely moves until that module is addressed, although total work falls by about 35
s of process time.** That caveat belongs next to the headline: the saving shows up on the clock only if the slowest
shard changes.
