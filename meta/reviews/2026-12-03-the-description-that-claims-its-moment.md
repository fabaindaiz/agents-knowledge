# A description that claims its moment, and what one screening pass showed (2026-12-03)

The experiment of 2026-12-02 found the lever and left it unusable: **naming the skill in the root
instruction file moved firing from 0.021 to 0.562**, and a root file that named every skill for every
moment is a routing table nobody decided to ship. The arm that would have tested the table stopped on the
account's limit with no verdict.

This is a different candidate, measured instead, and it needs no decision about root files: **the skill's
own description**, which already ships, already loads every turn, and is written per skill.

## What the data said before anything was run

The sixteen `lanes` cases that must fire are instructions in the owner's language, every one of them about
working with several agents at once. The description already said *"split work between parallel agents"*.
So the words were **already shared** — `agentes paralelos` against `parallel agents` — and the skill fired
in one session of fifty.

**That rules out lexical overlap as the explanation**, and it narrows the lever. What those requests are is
instructions about *how to work*; a session reading one of them simply works that way. The description said
what the skill **produces** — a split by file sets, a price per lane, a declaration — and never said that a
passing instruction to use several agents is the moment it owns.

## The candidate

One sentence added, nothing removed, **245 characters: inside the 250 a light skill may ship**
(`d-5ed7e8-7a4324`, `d-5ed7e8-cf8021`). It claims the moment and keeps the exclusions:

> Any instruction to work with several agents at once is this skill's moment, even said in passing or as a
> number of agents: it proposes the split by disjoint file sets and prices each lane before any agent
> starts. Not the check, which close runs.

**It copies no case.** The cases are held out, and that rule had never been exercised, because nothing had
been reworded since they were drawn — the owner's standing rule was that no description changes before the
cause has a name (`d-5ed7e8-73f71a`), and the cause was named on 2026-12-02. The rule is now a check
(`held_out_problems`), run over all 25 cases before the measurement: clean, with no shared run of words
longer than one. The check is lexical, so a description that *translates* a case would pass it; that limit
is written into the function and into a test, and a person reads the rewrite as well.

## What one pass measured

A screening pass, designed to separate two hypotheses rather than to estimate a rate: with sixteen firing
cases, a cut at three against six separates *the table's 0.083* from *naming the skill's 0.562* with an
error below half a percent either way.

| | The description today | The candidate |
|---|---:|---:|
| Fire | 0.021, three runs, 75 sessions (2026-12-02) | **0.375**, one run over sixteen firing cases (0.185 – 0.614) |
| The owner's own words | 0.021 | 0.333 |
| Canaries | — | every one fired |
| Errors | — | 0 |
| Sessions, tokens, wall | — | 19, 3.0 Mtok, 7.5 min |

The run is valid, its description was listed, and the interval **excludes 0.083** and **contains 0.562**. So
a change that ships inside the existing cap reaches the order of what an obligation in the root file reached,
with no obligation, no root-file change and no carrier touched.

**It does not reach the gate of 0.8**, and two in three requests are still unserved.

## The risk the plan named, measured at one run

The plan's central risk is that anything raising firing raises wrong-firing with it, and this wording — *any
instruction to work with several agents* — is exactly the kind that would. The six near misses were run
against the same candidate, with the canaries again:

| | Result | Sessions | Tokens | Wall |
|---|---|---:|---:|---:|
| The six near misses | **misfire 0.000 (0.000 – 0.390)** | 9 | 1.5 Mtok | 3.8 min |
| Both halves together | fire 0.375, misfire 0.000, **every canary of both halves fired**, 0 errors | 28 | 4.55 Mtok | 11.3 min |

Not one near miss captured the skill. **But six observations cannot clear a bar of 0.1**: the interval reaches
0.390, so what this says is that no wrong-firing was seen, not that there is little. The bar is cleared by the
three-run arm or not at all.

**Estimates against actuals**, kept as the method asks: the screening was priced at 2.6 Mtok and 4 minutes and
took 3.0 and 7.5; the near-miss half was priced at 1.4 Mtok and 3.5 minutes and took 1.5 and 3.8. Tokens are
within a sixth; the wall clock of the first was out by about two.

## What this does not say

- **One run is not a figure that decides** (`d-5ed7e8-573e12`). Nothing here authorises a rewrite in the
  bundle; it authorises measuring one properly.
- **One skill.** `lanes` is the weakest of the four measured. Whether claiming the moment helps a skill whose
  rate is already 0.6 is untested.
- **The comparison is home text against home text.** The home installs its skills from the originals, which
  carry the full description, while **carriers load the short `release_description`** (`_base_of` in
  `bundle.py`, by design). So every trigger figure this repository holds, the 0.021 included, measures text no
  carrier runs (`i-5ed7e8-db345a`). The candidate is release-sized, which is why it was cut to 245 characters.
