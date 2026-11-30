# Interface failure modes, and the state of the skills (2026-11-30)

Asked by the owner: research interface design, specifically against Apple's Human Interface Guidelines;
check the skills that work on this today; check the knowledge cards that help with the routine processes of
software (design, implementation, deploy); and propose new tools, cards and guides.

Three read-only delegates ran in parallel, one per area (perception and text, state and flow, input and
hand-off), about four minutes of wall time and 96k tokens in all. **Sources are ideas only** (the owner's
standing rule): no text from any of them is copied here, every claim is in the delegates' or this
repository's own words, and each one carries its source so it can be cited.

## What this research did not do, stated first

**No delegate read Apple's Human Interface Guidelines.** All three say so explicitly in their own reports.
The research that came back is of W3C WCAG "Understanding" material, HCI literature and vendor reports. The
central instruction of the request was not carried out, and nothing below should be read as evidence about
what the HIG says.

**Two of the three read their sources through search snippets or summarising fetches rather than whole
documents**, and marked most findings ASSUMPTION themselves. Only one delegate saved whole files and read
them; its findings are the ones graded A below. **No number here has been checked against the paper that
states it.**

A fourth gap, found in the delegates' own reports: one wrote its working notes to a path of its own
choosing rather than the scratch directory its brief named. The brief named it; nothing enforced it. This is
the first measured instance of the cost of `d-5ed7e8-7e3451`, the decision that `brief` composes and never
refuses — the gap was printed, filled, and disregarded anyway.

## The findings, by grade of evidence

**Grade A** — read whole, from a primary standards source, by the delegate that saved its files:

| Claim | Why it is silent | Source |
|---|---|---|
| Contrast holds for the palette and not for the rendered result: overlays, dimming, blur, anti-aliasing of thin fonts and images behind text all change it after the token pair was approved | every token pair passes, and unit tests do not render | W3C WCAG, Understanding *Contrast (Minimum)* and *Focus Not Obscured* |
| The standard exempts inactive components, so a disabled state — usually produced by one blanket opacity rule — is the one state no conformance tool checks | a conformance tool will not flag it at all | W3C WCAG, Understanding *Contrast (Minimum)* and *Non-text Contrast* |
| A focus indicator's required contrast is measured against whatever surface it lands on, and that surface changes with placement | the ring exists and is visible on the developer's own background | W3C WCAG, Understanding *Non-text Contrast* |
| Sticky headers, banners and persistent panels can completely cover the element that holds focus during keyboard travel | the layout is correct for mouse and scroll | W3C WCAG, Understanding *Focus Not Obscured* |
| Containers in fixed units that hide overflow clip text once the user overrides line, word or letter spacing | nothing breaks at default settings | W3C WCAG, Understanding *Text Spacing* |
| Truncation conforms only where the full text stays reachable; an ellipsis with no reveal is a failure | the screenshot looks clean | W3C WCAG, Understanding *Text Spacing* |
| The reduced-motion preference covers motion the user's own interaction triggers, not only autoplay | the preference is off on every developer machine | W3C WCAG, Understanding *Animation from Interactions* |
| Activation on press rather than release removes the user's chance to abort a mis-hit | test clicks are instantaneous, so press and release are indistinguishable | W3C WCAG, Understanding *Pointer Cancellation* |
| Visible label text that differs from the accessible name leaves voice control with no command for what is on screen | it renders, and click-driven tests pass | W3C WCAG, Understanding *Label in Name* |
| An entered value lost on a rejected submit, or asked for twice in one activity | suites rarely assert field values after a rejection | W3C WCAG, Understanding *Redundant Entry* |
| A small control is reachable or not by its clearance to its neighbour, not by its own size — the dangerous case being a small control touching a large destructive one | each control passes its own size check | W3C WCAG, Understanding *Target Size (Minimum)* |

**Grade B** — a real primary study named, but read through a summary, and in two cases applied outside what
it measured:

- A touch lands systematically off the perceived target rather than randomly, so enlarging the target does
  not fix the biased side (Holz and Baudisch, CHI 2010). The delegate could not confirm the conditions.
- Interrupted work is resumed much later and performed faster and with more stress (Mark, Gudith and Klocke,
  CHI 2008), which makes state held only in memory a bad bet across an interruption.
- Attention to a repeated warning declines with each exposure, and changing its appearance slows the decline
  (Anderson et al., CHI 2015; Vance et al., MISQ 2018). **This is warning habituation, measured on security
  warnings; extending it to delete confirmations is the delegate's own inference, not the studies'.**
- Progress-bar motion changes perceived duration, so a bar that stalls reads as slower than it is (Harrison
  et al., UIST 2007 / CHI 2010).
- Short strings expand most in translation — the figures cited run to 200–300% for strings under about ten
  characters, which are exactly the buttons and labels in tight containers (W3C I18n, citing IBM).

**Grade C — ASSUMPTION, no source found.** Reported because the delegates were explicit that they looked and
found nothing, which is itself a result: a failed load rendering identically to a true empty result; stale
data shown with no age or provenance; an optimistic update that diverges from the server with an invisible
rollback; input silently reformatted, truncated or rejected; data lost to a session expiry mid-flow; an
error message that states what is wrong but not what to do.

**The one frequency figure worth keeping**: low-contrast text was found on 83.9% of the top million home
pages, about 34 instances per page (WebAIM, 2026). It is the only measurement in the whole return that comes
from a standing, repeated, public survey.

## What this means for the knowledge base

The bar is what the index already states: a note earns its place only if a competent model would get it
wrong by default, and only if it can be stated without naming a vendor, platform or product. Against that
bar, the **grade A** list is the only one that is ready to be proposed, and the shape that passes is never
"use enough contrast" but "the property was checked where it was decided and not where it is rendered".

What is striking, and worth stating plainly: **almost every grade A finding is an instance of a pattern the
knowledge base already holds under another name** — a property verified somewhere other than where it is
claimed, a derived state nobody checked, a default that widens. This is evidence that the area may need
fewer new notes than it first appeared and more pointers from the existing ones.

**None of this enters the body.** Each candidate goes to the queue and is decided at a release, as the
method requires. The export stands at 97.4% of its cap, with about 33 kB of margin.

## The skills, and how a new one is judged

The owner's own words: evaluate the existing skills properly, and how the new ones integrate.

**There is already a measured way to do it, and it has not been run for seven weeks and seven releases.**
`evals/skills/trigger.py` runs one case per fresh headless session with the machine's real competition
loaded, and reports a strict fire rate, a misfire rate and the rate on the owner's own words, each with its
Wilson interval, against a decided gate (`d-5ed7e8-7a95b5`). The last run was 0.0.31, on 2026-10-09.

| Skill | Shipped | Last measured | Cases on this machine |
|---|---|---|---|
| `next` | yes | 0.0.31: fire 0.92, owner 0.89, misfire 0.13 — **pass** | yes |
| `close` | yes | 0.0.31: **pass** | yes |
| `decision-review` | yes | 0.0.31: fire 0.91, owner 0.86 — **pass** after a second description | yes |
| `user-walk` | yes | 0.0.31: fire 0.58, owner 0.29 — **fail, shipped with the gap known** (`i-5ed7e8-36d9b1`) | yes |
| `edit-docs` | yes | never | no |
| `plan` | 0.0.39 | never | no |
| `lanes` | 0.0.39 | never | no |
| `ship` | 0.0.39 | never | no |
| `brief` | 0.0.39 | never | no |

**Five of nine skills have never been measured, and four of those five are new this phase.** The one skill
whose subject is closest to this research — `user-walk`, the only one about what a person meets in an
application — is also the one that failed its gate, and failed it precisely on the owner's own words (0.29):
its cases went to a debugging skill and a brainstorming skill from an installed plugin, both of which ask to
run before any response.

That matters for everything above. A card or a guide about interface failures reaches a session only if
something routes the session to it, and the one router that exists for this subject is measured as not
working.

**Writing the cases is the owner's, not an agent's.** The protocol requires the cases to be the owner's own
typed words, held out of the descriptions they test, and kept outside every repository.
