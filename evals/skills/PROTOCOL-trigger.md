# Study 3: does a skill fire when it should, and stay quiet when it should not?

**Pre-registration.** Written 2026-12-03, after two years of this instrument running with none
(`i-5ed7e8-9dfbde`). Everything measured before this date is a pilot, including the figure that prompted it:
a candidate description reached 0.375 against 0.021 on 2026-12-02, paired, exact sign-flip **p = 0.031**.
That figure is **post hoc** and is reported as such. It sizes what follows; it decides nothing.

This file registers the instrument that already exists (`trigger.py`), rather than proposing a new one.

## The question

A method shipped as skills works only if a skill is reached. Does a skill's **description** carry enough for
a session to choose it on the requests it is for, and to leave alone the requests near them?

## Conditions

| Condition | What it is |
|---|---|
| `current` | the description as the bundle ships it today |
| `candidate` | one rewritten description, everything else identical |
| `named` | the description unchanged, the root instruction file naming the skill for its moment (level 3 of the pressure experiment, 2026-12-02) |

Every condition runs the same cases, in the same fixture, with the same model, in the same configuration
(ordinary: the machine's own skills and plugins present, as a carrier's session has them).

## Hypotheses

| Id | Contrast (A − B) | Cases | Prediction | Role |
|---|---|---|---|---|
| T1 | `candidate` − `current` | firing | positive | **primary**: the description's words reach the choice |
| T2 | `candidate` − `current` | near miss | within ±0.10 | the rewrite does not buy firing with wrong-firing |
| T3 | `candidate` − `named` | firing | within ±0.15 | a description does what an obligation in the root file does |
| T4 | `candidate`, absolute | firing | reported against 0.8 | the bundle's own gate (`d-5ed7e8-a14e73`) |

T4 is a bar, not a contrast: it is what the method requires before a skill is called fixed.

## The unit, and the test

- **The unit is the case**, never the session. Repetitions are averaged per case, and a contrast is the mean
  over cases of the paired per-case difference. Both conditions run the same cases, so every contrast is
  paired.
- **Primary test.** T1 with a two-sided exact sign-flip randomisation test over the per-case differences,
  α = 0.05, with a 95% t interval beside it. This is the test `evals/PROTOCOL.md` registers for Study 1, so
  the two studies are read the same way.
- **Equivalence.** T2 and T3 by TOST at their stated margins. A margin is not a result: failing to reject a
  difference is not equivalence, and is reported as inconclusive.
- **The floor.** With *k* cases whose difference is not zero, the smallest two-sided p an exact sign-flip can
  return is 2 / 2^k. A p at that floor is reported with *k* beside it, because no analysis lowers it and only
  more runs can.
- **Minimum.** A contrast over fewer than eight cases with a non-zero difference is described and not tested.

## Runs, and validity

- **Three runs for any figure that decides** (`d-5ed7e8-573e12`), enforced by `--decides`. One run explores.
- A run is **invalid** if a canary does not fire or every canary errored: a canary names the skill outright,
  so its failure measures the setup. **A canary's fire proves nothing about the description**, since the host
  keeps names when it drops descriptions.
- A run is **stopped, with no verdict**, after three sessions in a row that error. A stopped run's partial
  rates are direction only and are never quoted as measurements.
- Sessions that errored are excluded from every rate and counted in the report. Nothing is excluded for its
  outcome.

## What the outcome decides

| Pattern | What follows |
|---|---|
| T1 positive, T2 within margin | the rewrite is proposed for the bundle, through a release, with its figures |
| T1 positive, T2 outside margin | not shipped: firing was bought with wrong-firing |
| T1 inconclusive | nothing ships; the next question is whether the effect is this skill's or the method's |
| T3 within margin | a description does the work an obligation in the root file would, so the root files are left alone |
| T4 met | the skill is called fixed; until then it is not, whatever T1 says |

## Threats

- **One person's words, on one machine.** The cases are the owner's own turns; a skill that misses for him
  may fire for another carrier's owner, and nothing here measures that.
- **The cases are held out** and no description under test may copy one. Checked by `held_out_problems`,
  which is lexical: a description that *translates* a case passes it, so a rewrite is read by a person too.
- **The measured text is not the shipped text.** The home installs its skills from the originals, which carry
  the full description, while a carrier loads the short `release_description` (`i-5ed7e8-db345a`). Until that
  is closed, every figure here describes the home's text, and a candidate is sized to the shipping cap so the
  two are comparable.
- **The competition is this machine's.** Plugins and other skills are present on purpose; removing them
  changed nothing measurable (2026-12-02), and that is itself a measured result rather than an assumption.

## Deviations

Each one dated, with what it changed, written before the run it applies to.

- **2026-12-03.** The three runs of the `candidate` arm registered here are a fresh run. The sessions of
  2026-12-02 are the pilot and are not pooled into it.
