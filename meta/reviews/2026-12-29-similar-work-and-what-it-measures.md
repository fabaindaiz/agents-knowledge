# Similar work, and what it actually measures

**2026-12-29.** A survey of projects and papers of the same kind as this bundle, asked for as inspiration.
A first pass was delegated and returned a ranked list; **every claim in it came from search-result summaries
and none from a primary source**, which the delegate said plainly in its first line. The two findings that
would have changed this project's direction were then read at source. Both needed correcting, and one of
them was corrected in this project's favour. The rest of the list stays marked as unverified.

## The two that were read at source

### Repository context files: the result is narrower than it sounds

*Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?*
(arXiv:2602.11988, abstract page read 2026-12-29). It measures coding agents on established benchmark tasks
with generated context files, and on a second collection of issues from repositories that carry
developer-committed ones.

- Reported to this project as **"no statistically significant gain"**. The paper's abstract does not use that
  phrase. What it says is that providing context files *"does not generally improve task success rates"* —
  "generally" is the authors' word, and the difference matters.
- **Confirmed:** *"increasing inference cost by over 20% on average"*. The unit of "inference cost" is not
  named on the abstract page.
- **The part the first pass dropped, and it is the important one:** the abstract states that context files
  *"are useful for specifying non-standard coding practices"*, and that it is **repository overviews** — the
  popular, provider-recommended kind — that are not helpful.
- Its recommendation: *"any attempts to improve performance should be rigorously evaluated before
  deployment."*

So the paper is not evidence against a bundle of this kind. It is evidence against one specific content
type, and a direct argument for the one thing this project does not yet have: a measured before-and-after.
Read as first reported, it would have argued for shrinking the bundle; read at source, it argues for
measuring it and for keeping it to practices that are not already the default.

### Curated skills: a real, large effect, and a size warning

*SkillsBench* (arXiv:2602.12670, abstract page read 2026-12-29).

- **87 tasks across 8 domains, 18 model-harness configurations.** Reported to this project as about 84 tasks
  and 7 configurations.
- **Curated skills raise the average pass rate from 33.9% to 50.5% — +16.6 percentage points**, with
  configuration-level gains from +4.1 to +25.7pp.
- *"Focused Skills with at most three modules outperform larger or exhaustive bundles."* This is the finding
  that should worry a bundle this size, and it is the one worth acting on.
- The claim that **self-generated skills help little or hurt** could not be verified: the term does not
  appear on the abstract page. It is the arm that would be the control for "does an admitted note beat what
  the agent would write for itself", so it is worth reading the full paper for, and it is **not** evidence yet.

## The rest of the list, unverified

Taken from search summaries only, kept because the shapes are useful. Nothing here has been read at source,
no licence was confirmed from a licence file, and nothing may be copied into this repository.

| What | Shape worth taking | What it does not attempt |
|---|---|---|
| A dependency manager for agent primitives (skills, prompts, hooks, MCP servers) | a manifest plus tag-pinned adoption, treating hooks and skills as versioned dependencies | no knowledge model, no claim/boundary/check, no route back upstream |
| A shared-memory project with a steward team | an explicit **recurrence threshold** as an admission criterion, and a fixed steward checklist | not release-based; its units carry no per-note check |
| An engineering blog on "experience cards" | promotion gated on a recurrence **mined from real session logs**, not claimed | one organisation's memory; no distribution, no adoption step |
| Rule-sync tools that generate each agent's native files from one source | a **staleness check that fails CI**, and lockfile-pinned adoption | content quality, feedback |
| An open skill format distributed through plugin marketplaces | format interoperability, so a bundle is not locked to one agent | no versioning or adoption protocol found; no feedback loop |
| A vendor's agentic memory | **re-verifying a note against the code it cites before applying it** | repository-scoped only |
| Quality-system corrective action (CAPA), PEP/RFC processes | an **effectiveness check** that verifies a control actually prevented recurrence before closure | not about agents at all |

## What this project appears to have that the list does not

Stated as a hypothesis, not a finding, since it rests on an unverified list: the combination — a unit with a
claim, a boundary and a check; enforcement by hook and by gate; tagged releases; an adoption step in the
consuming repository; and sealed proposals with **three** outcomes, where *extend* is distinct from admit and
refuse. Each find covers one or two of those. "Extend" appeared in none of them.

## Where it is behind, on the verified evidence alone

1. **It has never been measured.** The one paper read at source recommends exactly that, and the other shows
   effects large enough that the sign cannot be assumed. This repository has an experiment harness and a
   protocol and has not run the confirmatory study.
2. **Size is a known risk.** Focused units beat exhaustive bundles in the one benchmark read at source. This
   bundle has sixty-six active notes and a method of twenty-two principles, loaded selectively by an index
   whose retrieval has been scored once.
3. **Cost is unmeasured per release.** Over-20% inference cost is the figure attached to the content type
   this project is not — but no figure exists for the content type it is.

## What this review does not establish

Nothing about the unverified table above. No licence was checked. The delegate's own framing — that an
abstract page is enough — was accepted for two papers and would not be enough to act on either; the
self-generated-skills arm in particular needs the full text before it is quoted anywhere.
