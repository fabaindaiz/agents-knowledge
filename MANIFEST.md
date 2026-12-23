# MANIFEST

**What this repository is for, what it will not become, and the limits every release is checked against.** It is
the frame for the roadmap, the decisions and each release's scope: an item that serves none of its aims does not
enter. Changing it takes a decision row by the owner in `meta/decisions.md`. It stays in the home and never ships.

## What we are building

1. **A small, versioned bundle** that tells a coding agent which heuristic applies where the textbook answer is
   wrong, and how to check it, at a cost measured against the base model.
2. **A way to carry it** between repositories, and to bring back what each one learned.
3. **A lineage, not a single copy.** Each home is one author's line of the protocol. Record ids, carrier ids,
   `upstream` and content-hashed proposals exist so that lines can diverge without colliding and later be merged,
   keeping the best of each.
4. **Evidence where it is needed** (`d-5ed7e8-346102`, replacing *evidence of its own*). A change is tried in real
   use and kept if it works; a controlled measurement (`evals/`) runs only when a claim leaves the repository or a
   cost visibly rises, registered before its trials and reported as it fell. What was not measured is not claimed.
5. **Context, tools and the way to verify** (`meta/reviews/2026-12-03-ideas-from-a-talk.md`). The job is to give an
   agent the context it needs, the tools to act, and above all how to check what it did; processes run themselves
   rather than waiting for someone to start them (`d-5ed7e8-4cec8e`).

## What we are not

- **Not an agent framework, a prompt library or a process for every task.** The method runs only where it pays.
- **Not an archive of everything learned.** A note earns its place with a case where the usual answer is wrong,
  and is retired when it stops paying.
- **Not a project whose records outweigh its export.** Research is written when a decision waits on it, and the
  roadmap's hand-off (*Where we are*) stays within 500 words; each close first adds the hand-off it replaces,
  whole, to `meta/archive/roadmap-states.md`, the archive of hand-offs, so nothing is lost.
- **Not one person's habits shipped as a general method.** What only this line's owner wants lives in the owner's
  own instructions, not in the export.
- **Not self-merging.** No finding, proposal or release, from another line, a carrier or an agent, is accepted
  without review.
- **Not an academic study.** The experiments serve the bundle's decisions; a study that would change no decision
  is not run.
- **Not imposed on a carrier.** A carrier may adapt or decline any part, and says so in its own file.

## Who decides, and whom we trust

- **Each author answers for their own line** and its improvements.
- **A finding that is not the owner's own is data until reviewed**: from another line, a carrier, a delegated
  agent or the literature. Sources are ideas only, paraphrased, verified against the primary text, and marked
  ASSUMPTION where they were not.
- **Tools report; people decide.** Nothing is merged or accepted automatically.

## Constraints

- **Privacy first.** The repository is public, so nothing in it may identify a private repository, organisation,
  person or system. A check and hooks enforce this.
- **The carrier wins.** A repository's own rules override the bundle's.
- **The release is generated** from `sources/` and never edited by hand.
- **Industry standards before our own.** A format, a version scheme, a changelog, a checksum or a commit message
  uses an existing standard (SemVer, Keep a Changelog, `SHA256SUMS`, TOML, YAML, Conventional Commits); a format of
  our own is invented only where none fits, kept minimal, and says why.
- **Plain tools.** The code uses the standard library only, and nothing third-party enters without the owner's
  yes. The content is in English.
- **The owner's quota is a cost.** Long runs go in the background, one at a time, with their cost estimated before
  they start; delegated work names its model.

## Limits

The checked ones fail `release.py check`; the measured one is read from the release's cost pilot. **Every figure in
the *Today* column carries the date it was measured** (`d-5ed7e8-f5564d`): without it a figure ages silently, which
is how four of these came to be wrong at once. **The date is not enough, and the phase's review proved it within a
day:** three skills landed after these cells were written and the descriptions figure was a third low again. Until a
check compares each cell with what `release.py` already computes (`i-5ed7e8-876368`), this row is prose that a reader
must re-measure.

| Limit | Today | Cap | How |
|---|---:|---:|---|
| Export, shipped bytes | about 1663k bytes, measured 2026-12-23 on the 0.0.45 branch: about half the cap | 2,500,000 bytes (`d-5ed7e8-ff1637`, the agent's proposed figure, superseding `d-5ed7e8-929f2a`'s 1,250,000; the local caps below hold): the footprint is not what a session pays for — the context limits below are, and they bind. The room is not a budget: each growth is justified on its own, and what a session reads is still shrunk before anything is added. May grow between releases and is brought back under the cap before the cut | warned by `check`, refused by `release`  <!-- privacy-allow: agent: the bundle's own declared caps and budgets, which it publishes; they measure no repository, machine or person --> |
| Skill and agent descriptions, loaded on every turn in a carrier (its wiring adds about 490 tokens), measured over the release: a skill's original keeps the full description it is worked on and the home installs from, and ships the short `release_description` beside it (`d-5ed7e8-7a4324`) | 3,396 chars, measured 2026-12-23 after t16 | 3,400 in total (`d-5ed7e8-ab102a`, raising it so a new skill is paid for in room rather than by degrading six existing triggers; superseding `d-5ed7e8-7a4324`'s 3,200); each by its kind: a long process 750, a light skill 250, an agent run on request 250, a delegated agent 200 (`d-5ed7e8-cf8021`) | checked  <!-- privacy-allow: agent: the bundle's own declared caps and budgets, which it publishes; they measure no repository, machine or person --> |
| A coding session's reads | about 7.0k tokens, measured 2026-12-23 after the cut | 7,640 (`d-5ed7e8-c4c830`, P7: the measured read plus a tenth) | checked (existing)  <!-- privacy-allow: agent: the bundle's own declared caps and budgets, which it publishes; they measure no repository, machine or person --> |
| The reviewer before its first card | about 843, measured 2026-12-23, unchanged since the router review of 2026-12-09 added two steps to it: **a tenth of a percent of its budget**, where it was at the budget's edge that day. The index left its `Reads:` list at `d-5ed7e8-3f3016`; it loads its own definition and nothing else, and reaches a card by reading the index itself (`d-5ed7e8-6bf821` ended the routed path) | 6,900 | checked (existing), and the index's absence from that list by `router_problems`  <!-- privacy-allow: agent: the bundle's own declared caps and budgets, which it publishes; they measure no repository, machine or person --> |
| One card | 345, measured 2026-12-23 | 360 | checked (existing) |
| The roadmap's hand-off, *Where we are* | 469 words, measured 2026-12-23 | 500 words | checked |
| Cost against `minimal`, non-trivial tasks | ×2.74 [2.14, 3.57], measured on 0.0.30; **eight releases have shipped unmeasured since** (`d-5ed7e8-6a5524`) | no release costs more than ×1.10 of the previous, in the same run; aim ×1.5 | measured, every release |

## Direction

**The direction since 2026-12-03**, from the talk's review (`meta/reviews/2026-12-03-ideas-from-a-talk.md`, its
summary first), each line decided by the owner:

- **The context is built, not accumulated.** What enters every turn is listed and earns its place; what fits the
  request is injected when it is asked (`bundle.py lookup` at the prompt), and the live state is re-injected at the
  start and after a compaction.
- **Code solves; the tool verifies.** A rule that matters ends in a command an agent runs and reads; a principle no
  script covers is judged by a small model after each edit (`d-5ed7e8-d25333`).
- **Processes run themselves** (`d-5ed7e8-4cec8e`): hooks at session start, at each prompt, after each edit and at
  the stop (`d-5ed7e8-0d46c2`); the meta-session is one command with one stop, the owner's word at the cut
  (`d-5ed7e8-dd2ad3`).
- **Check after, ask before only what cannot be undone** (`d-5ed7e8-27df4f`): triggers inform and the work goes on;
  only an edit of a guard and an irreversible act stop for the owner.
- **What is global travels as plugins; what is a repository's stays in it** (`d-5ed7e8-cc64db`,
  `d-5ed7e8-8ef284`, `d-5ed7e8-cdccdc`): four plugins by kind of work from a marketplace generated here, and a thin
  splice for `carrier.toml`, the records and a few root lines.
- **The terminal before MCP**: tools cost no context until they are called.
- **Try more, measure less** (`d-5ed7e8-5aa03e`), and bet on the host improving: each workaround names the gap it
  covers and leaves when the host closes it.
- **Records are pruned** (`d-5ed7e8-9b6493`, `d-5ed7e8-8b1320`): rules list what nothing reads, the agent judges each
  case, the owner sees the batch; git keeps what leaves.
- **The export's cap is raised; the local caps hold** (`d-5ed7e8-ff1637`).

The lines below predate it and stand where it does not change them.

- **Shrink before adding.** What the pilots measured as used is the index lookup and the cards; the rest has to
  prove itself or leave the export (`meta/reviews/2026-10-07-adversarial-shrink-review.md`).
- **A carrier's copy is self-sufficient; what only the home needs stays in the home** (`i-5ed7e8-7618c2`). The
  test for whether a file ships is whether a carrier can act on it with no home present: a carrier updates itself
  from its own `incoming/` without one, so the changelog it reads to do that travels, while the release machinery,
  the candidate queue, the history and the tracking records do not and never have. Where the export needs to
  shrink, that is the line to look along — not the newest content.
- **Every release passes two layers, the gate and real use** (`d-5ed7e8-346102`, in force since 0.0.41): the gate,
  then a real session finished without the owner stepping in, the gate passed first time. A controlled measurement
  runs only when a claim leaves the repository or a cost visibly rises, and what was not measured is not claimed: the
  internal cost pilot against `minimal` (`d-5ed7e8-7cac23`) when a release can raise what a session pays, a skill's
  trigger eval when its description changes, and, once, an external benchmark at a frozen tag (`d-5ed7e8-d47ee1`).
  The three-layer rule it replaced (`d-5ed7e8-3c9cfe`) was skipped at two releases running and left 0.0.39 with two
  of its layers unsatisfied (`d-5ed7e8-4bee20`).
- **A release is cut when there is something to carry**, which in practice has been several a week while the method
  is being built (twelve tags between 2026-10-05 and 2026-11-26) and would be rarer once it settles; a fix for a
  privacy leak or a data loss ships as a patch at any time. The promise was *one release a month* and was not kept,
  so it now says what is done (`d-5ed7e8-8e6b7a`).
