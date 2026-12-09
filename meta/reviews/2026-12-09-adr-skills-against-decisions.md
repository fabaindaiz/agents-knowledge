# A public ADR skill set, read against the home's decisions log

2026-12-09 (`s-5ed7e8-4deb5e`), at the owner's question whether a skills-based ADR practice is needed for the
bundle's decisions. Read: the `adr` skill and its README in a public, MIT-licensed skills marketplace (BipBop Labs'
`bipbop-skills`: `adr`, `adr-init`, `adr-distill`, `adr-new`, `adr-review`, about 7,000 words in all). Ideas only;
nothing copied.

## What it does that the home already does

| The ADR skills | The home |
|---|---|
| One record per decision, status lifecycle, never renumbered | one row per decision in `meta/decisions.md`, ids frozen (`bundle.py id`), statuses and supersession checked by `bundle.py decisions` |
| `adr-new`: record a decision from the conversation | `decision-review`: ask, then write the row as the answer arrives, the owner's words quoted |
| Rationale honesty | `unconfirmed:` for a reason no person gave; a person over an agent |
| Enforcement and a validator | the *Enforced in* column, and `bundle.py decisions` warns when it names no file |
| Known-debt log | `known-debt` rows, counted by `bundle.py decisions` |

## What it has that the home lacks

1. **An eligibility filter.** A record is warranted only for lasting intent that code, tests, configuration or
   existing documents cannot show; "no record warranted" is a successful result. The home writes a row for every
   answer, which is why its log only grows (the owner, 2026-12-08: decisions should not become excessive or clash).
2. **A routing test** between a design decision with a tradeoff, a policy (a rule with no tradeoff) and a procedure
   (numbered steps), each kept in one place and linked, never restated. The home's log holds all three kinds.
3. **A review of a diff against the accepted decisions** (`adr-review`), report only. The home's reviewer reads the
   knowledge cards, not the decisions.
4. **Distilling implicit decisions from code and history** at a repository's start (`adr-distill`). The home's
   bootstrap does not.

## Verdict

The five skills are not needed: their recording, validation and lifecycle are already the home's, by other means.
Points 1 to 3 are worth taking as ideas into the review of the decisions log's format (step b of
`i-5ed7e8-d3be83`, decisions as one file per decision), where they decide what gets a file at all; point 4 is a
bootstrap idea, lower priority.
