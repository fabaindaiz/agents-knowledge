# Sources for the design topics: ui-copy, accessibility, visual-design

Research for the owner's decision of 2026-12-09 that the topic documents be researched and referenced in 0.0.45; by
a read-only research delegate (`s-5ed7e8-4deb5e`), about 5 minutes of tool time and 60k tokens. Each source below
was fetched and the cited point found by search or by reading the page, unless marked ASSUMPTION or NOT FETCHED.

## Answer

None of the three topics cited a source. The carriers' guides they came from cite a few: the WCAG 2.2 success criteria
*Use of Color* and *Non-text Contrast*, the Android accessibility pages, Apple's writing guidance, Material 3, and a neutral-Spanish style
guide. Most normative rules of `accessibility` and `visual-design` map onto WCAG 2.2, the ARIA Authoring Practices or
Material; `ui-copy` is sourced for the neutral Spanish profile, errors, confirmations and empty states, and is a
carriers' practice for its glossary, helper, register and ownership rules.

**Contradicted in part, for the owner:** the Spanish profile says *tú* without qualification; the style guide it
rests on uses *tú* in consumer products and *usted* in some enterprise products, so *tú* is a register choice by
product, not a rule of neutral Spanish.

## ui-copy

| Rule | Verdict | Source |
|---|---|---|
| One term per idea | carrier practice | the neutral-Spanish guide asks consistent translation of interface terms (§6.3), a weak match |
| Answer three questions | carrier practice | — |
| A register per surface | partly sourced | the guide's sentence fragments for short text (§5.1.15) |
| Buttons and links name the action | carrier practice | Apple's writing guidance, NOT FETCHED |
| An empty state names the precise fact | sourced | Nielsen Norman Group, "Designing Empty States in Complex Applications" |
| An error says what happened | sourced | Nielsen Norman Group, "Error-Message Guidelines"; the guide §6.3.1 (two parts separated by a period); "no apology filler" is carrier practice |
| A field error names the valid values | ASSUMPTION | GOV.UK Design System, Error message: fetched, the sentence not isolated |
| Undo instead of confirming | sourced | Nielsen Norman Group, "Confirmation Dialogs Can Prevent User Errors — If Not Overused"; the four-part order is carrier practice |
| Zero, plurals, dates from one helper | carrier practice | — |
| What is shown once is said then | carrier practice | — |
| One case style | carrier practice | the guide §5.1.5, contents only |
| A message from another system is translated | carrier practice | — |
| Copy is the owner's | carrier practice (a workflow rule) | — |
| *Tú*, with imperatives | sourced, **contradicted in part** | the guide §3.2.1 and §3.3: *tú* in consumer products, *usted* in some enterprise ones |
| Never an infinitive beside an imperative | carrier practice | the guide §5.1.15 allows both forms |
| Neutral words, no *vos* or *vosotros* | sourced | the guide §2.2; "*ustedes* for a plural" ASSUMPTION |
| Error, then what to do | sourced | the guide §6.3.1 |

## accessibility

| Rule | Verdict | Source |
|---|---|---|
| Every control has an accessible name containing its visible label | sourced | WCAG 2.2 *Label in Name*, *Name, Role, Value*; *Non-text Content* for images ASSUMPTION |
| Name, role and state are separate | sourced, in part ASSUMPTION | *Name, Role, Value*; platform guidance not isolated |
| A group read as one stop | carrier practice | platform semantics pages, NOT FETCHED |
| Targets meet the platform minimum, focus visible | sourced | *Target Size (Minimum)* (24 by 24 CSS px), *Focus Not Obscured (Minimum)*, *Focus Visible*; platform figures ASSUMPTION |
| A disabled control shows its reason | carrier practice | the drag and gesture alternatives: *Dragging Movements*, *Pointer Gestures* |
| A modal dialog | sourced | WAI-ARIA Authoring Practices, Dialog (Modal) Pattern |
| A status change announced without moving focus | sourced | *Status Messages* |
| Motion respects reduce-motion; no flashing | sourced, in part ASSUMPTION | *Three Flashes or Below Threshold*, *Animation from Interactions*; *Resize Text* and *Reflow* ASSUMPTION |
| Structure is real | sourced, in part ASSUMPTION | *Info and Relationships*, *Headings and Labels* |
| A simulated walk is labelled | carrier practice (a reporting rule) | — |

## visual-design

| Rule | Verdict | Source |
|---|---|---|
| One hue per meaning | carrier practice | Material 3 colour roles, NOT FETCHED |
| Meanings live in tokens | carrier practice | Material 3 theming, NOT FETCHED |
| Colour is never the only cue | sourced | WCAG 2.2 *Use of Color* |
| Contrast is computed | sourced | *Contrast (Minimum)* (4.5:1, 3:1 large), *Non-text Contrast* (3:1 non-text; inactive components exempt) |
| Surfaces in levels; dark is not an inversion | carrier practice | Material elevation, ASSUMPTION |
| A selected item shows more than one cue | sourced, ASSUMPTION | *Use of Color* applied |
| Nothing jumps | carrier practice | — |
| A value never wraps under its label | carrier practice | *Reflow*, ASSUMPTION |
| Colour may measure or mark | sourced, ASSUMPTION | *Use of Color* |
| One or two prominent actions | carrier practice | Material 3 buttons, NOT FETCHED |
| Type sizes from one scale | carrier practice | Material 3 type scale, NOT FETCHED |

## Sources read

- Microsoft, *Spanish (Neutral) Style Guide* (PDF, download.microsoft.com), §2.2, §3.2, §3.3, §5.1.15, §6.3.1.
- Nielsen Norman Group: "Error-Message Guidelines", "Confirmation Dialogs Can Prevent User Errors — If Not Overused",
  "Designing Empty States in Complex Applications" (nngroup.com/articles).
- W3C, *Web Content Accessibility Guidelines 2.2* (w3.org/TR/WCAG22), and its Understanding pages for Label in Name
  and Use of Color.
- W3C, *WAI-ARIA Authoring Practices*, Dialog (Modal) Pattern (w3.org/WAI/ARIA/apg).

Not fetched, to verify before citing: Apple's Human Interface Guidelines (writing), Material 3, the GOV.UK error
message page's exact sentence, ISO 24495-1, the RAE's *Ortografía*, Fundéu.
