# Retired decisions

The decisions that left `meta/decisions.md`, one line each, so that every citation of them still resolves:
`bundle.py ids`, `bundle.py decisions` and `bundle.py close` read this file whenever they read the log beside it.
A row leaves when it is superseded, off the direction, a one-off ruling of a release already cut whose effect
lives in code, a document or the changelog, or folded with the rows that said one thing in parts
(`d-5ed7e8-cc81a0`, by `d-5ed7e8-8b1320` and `d-5ed7e8-93ce92`). Ids are frozen: a retired id is never reused,
and the log refuses a row that reuses one. Git keeps each row's full text, in the commit that removed it.

| Id | Decided | What it said | Why it left |
|---|---|---|---|
| d-5ed7e8-49819d | 2026-10-05 · h1 | A body file per decision (docs/decisions/<id>.md) | declined, closed: no carrier keeps a body file per decision |
| d-5ed7e8-5c05a1 | 2026-10-05 · h1 | Confidential records live in a private folder of each carrier (docs/private/)… | superseded by d-5ed7e8-f86625, whose Why keeps its line |
| d-5ed7e8-7cf2a0 | 2026-10-05 · h1 | The home keeps its own decisions log, seeded with this review only | done: the log exists and is checked by `release.py check` |
| d-5ed7e8-bb201c | 2026-10-05 · h1 | Splitting the knowledge index now (the lookup alone, the phase guide generated apart) | superseded by d-5ed7e8-323ea2 (D2 decided: the index keeps its shape) |
| d-5ed7e8-c59752 | 2026-10-05 · h1 | Scoping decision rows by path now | declined, closed: `i-5ed7e8-bf017b` holds the trigger that would reopen it |
| d-5ed7e8-e9cdd9 | 2026-10-05 · h1 | propose refusing a proposal on a privacy failure | declined, closed: the later layers stop a failing proposal |
| d-5ed7e8-ef5760 | 2026-10-05 · h1 | trigger.py gains a lenient metric, repeatable runs with intervals and a table of which skill captured each case, before… | done before 0.0.30: the effect lives in `evals/skills/trigger.py` |
| d-5ed7e8-018f2c | 2026-10-07 · h1 | decision-review is judged by the trigger eval's lenient gate (a fire after reads and before any write, on both sides)… | done in 0.0.30: the trigger eval's judgement of two skills |
| d-5ed7e8-07da79 | 2026-10-07 · h1 | The skill trigger eval runs before 0.0.30, and again after it | done in 0.0.30: a one-off schedule of the trigger eval |
| d-5ed7e8-18ff9c | 2026-10-07 · h1 | Before a plan is written, the relevant skills are offered as a table (what it is for here, how it would be used, its cost)… | superseded by d-5ed7e8-0372b4, whose Why keeps its line |
| d-5ed7e8-220ad3 | 2026-10-07 · h1 | The index split is measured through pilot-9's index arm and a reviewer pilot before 0.0.30 | done in 0.0.30: the measurement ran and d-5ed7e8-323ea2 decided on it |
| d-5ed7e8-2ec5dd | 2026-10-07 · h1 | A complex task reads a catalogue of skills by role before it starts, on five concrete signals (several open decisions… | superseded by d-5ed7e8-0372b4 |
| d-5ed7e8-44de5f | 2026-10-07 · h1 | The trigger cases the review doubted run as ambiguous (two user-walk cases that may belong to brainstorming, a close… | done in 0.0.30: the trigger cases rewritten |
| d-5ed7e8-4a03d2 | 2026-10-07 · h1 | Compressing the method by build rules (i-5ed7e8-16b90a) goes before cutting a consulting session's cost… | done in 0.0.30: an order of work, the compression built |
| d-5ed7e8-6d16cd | 2026-10-07 · h1 | The root artifact becomes AGENTS.md in 0.0.30, scoped to artifacts 1 and 5 and the bootstrap's checklists, the coding… | done in 0.0.30: the root artifact is `AGENTS.md` |
| d-5ed7e8-7cac23 | 2026-10-07 · h1 | Release 0.0.30's focus is standardisation and reducing cost and tokens without worsening performance; from it on, every… | superseded by d-5ed7e8-346102 (a measurement only when a claim leaves or a cost visibly rises) |
| d-5ed7e8-8174a8 | 2026-10-07 · h1 | 0.0.30 takes the cost levers that leave content unchanged: a five-minute prompt cache for headless runs and for the… | done in 0.0.30: the cost levers shipped; the effect lives in the frontmatter and the prompts |
| d-5ed7e8-88e016 | 2026-10-07 · h1 | A one-click comprehension check (which of these describes what will happen) runs before recording a costly or… | superseded by d-5ed7e8-d0cfa3 |
| d-5ed7e8-90786d | 2026-10-07 · h1 | 0.0.30 ships bundle.py close, the closing checklist's deterministic part (counts, ids, trailers, verify) in one… | done in 0.0.30: `close` and `lookup` shipped; the router's rule is d-5ed7e8-bb7148 |
| d-5ed7e8-9f3502 | 2026-10-07 · h1 | The cleanup of duplicated prose only removes rules restated in more than one prompt; long examples wait for the… | done in 0.0.30: the scope of one cleanup |
| d-5ed7e8-a65c26 | 2026-10-07 · h1 | Release 0.0.30 takes seven tool fixes (align against the tag, mint naming the home, register resolving a worktree, new… | done in 0.0.30: its scope is in the changelog |
| d-5ed7e8-c3ebf0 | 2026-10-07 · h1 | The index split D2 is decided only after a replication of the reviewer pilot with more repetitions, registered before… | superseded by d-5ed7e8-323ea2, which decided D2 on the replication |
| d-5ed7e8-d34899 | 2026-10-07 · h1 | "Explain this more" and "I think something here is wrong" are options on every question of a decision walk… | superseded by d-5ed7e8-0fec6e, whose Why keeps its line |
| d-5ed7e8-da9b80 | 2026-10-07 · h1 | 0.0.30's reconciliation table is approved: the home's twenty proposals enter (tools, method changes marked under… | done in 0.0.30: its reconciliation table |
| d-5ed7e8-0bca16 | 2026-10-08 · h1 | next reads git, the roadmap hand-off and the last log entry, and runs only the checks that take seconds | folded into d-5ed7e8-0b3e50 |
| d-5ed7e8-0ff9eb | 2026-10-08 · h1 | Cursor and Copilot support is researched in 0.0.30 and built in 0.0.31: level 1 (the method says what to write for each… | superseded by d-5ed7e8-1e7a9a |
| d-5ed7e8-1e7a9a | 2026-10-08 · h1 | Levels 1 and 2 of Cursor and Copilot support join 0.0.30, which ships with experimental support for the three… | done in 0.0.30: the effect lives in `bundle.py surfaces`, marked experimental in `AGENTS.md` |
| d-5ed7e8-3a164f | 2026-10-08 · h1 | The researcher's hook accepts the system temporary folder and the host's job scratch folder when one is set and lies… | folded into d-5ed7e8-7480b9 |
| d-5ed7e8-577df8 | 2026-10-08 · h1 | 0.0.30 ships with its wiring as built, the parallel-calls line kept, on pilot-12's registered rule; d-5ed7e8-86df04… | done in 0.0.30: the ship ruling on pilot-12 |
| d-5ed7e8-6e5d82 | 2026-10-08 · h1 | No patch release for the cue: it ships with the rest in 0.0.31, the waiting carrier waiting for it | done in 0.0.31: no patch release for the cue |
| d-5ed7e8-6f0b81 | 2026-10-08 · h1 | Each process is activated by the means it has: a skill by an intent phrase and its slash command, a long procedure by… | superseded by d-5ed7e8-503ddc |
| d-5ed7e8-7334f6 | 2026-10-08 · h1 | Every cost in the guide is the user's time and the model's tokens, by order of magnitude, both marked as estimates | folded into d-5ed7e8-2ee4fe |
| d-5ed7e8-83bd4c | 2026-10-08 · h1 | An action the user declined in this session leaves next's top three unless it blocks everything else, and stays under… | folded into d-5ed7e8-0b3e50 |
| d-5ed7e8-8f8f88 | 2026-10-08 · h1 | The guide covers deciding and designing, building and verifying, the repository and the bundle, and the session | folded into d-5ed7e8-2ee4fe |
| d-5ed7e8-905aa8 | 2026-10-08 · h1 | The 0.0.31 tool work lands one branch per item, each fast-forwarded to main after its gate and a review | done in 0.0.31: one plan's branching; the standing rule is d-5ed7e8-3ec5f0 |
| d-5ed7e8-9e24b7 | 2026-10-08 · h1 | The researcher's shell parser stays strict, and its refusal names the accepted command shape and the scratch folder | folded into d-5ed7e8-7480b9 |
| d-5ed7e8-afb297 | 2026-10-08 · h1 | The cap on skill and agent descriptions a carrier loads every turn rises by exactly the length of next's description… | superseded by d-5ed7e8-cf8021 (caps by kind) and d-5ed7e8-7a4324 (the cap raised again) |
| d-5ed7e8-befd29 | 2026-10-08 · h1 | The guide and next ship in 0.0.31, written now on a branch, with a local copy of next at the owner's user level until… | done in 0.0.31: the local copy of `next` was removed with that release |
| d-5ed7e8-c0ce32 | 2026-10-08 · h1 | In a host without skills, the guide carries a paste box that follows next's own SKILL.md, so the advisor has one source | superseded by d-5ed7e8-1cc865 |
| d-5ed7e8-c60682 | 2026-10-08 · h1 | The guide opens Decide and design with consulting the knowledge index before a design decision, and next proposes that… | folded into d-5ed7e8-0b3e50 |
| d-5ed7e8-cb3796 | 2026-10-08 · h1 | The update infers a missing log field from adapted or the root map and confirms it in its opening questions | done in 0.0.31: the effect lives in `prompt-update.md` question 6; the update by hand gives way to activation on offer (d-5ed7e8-254d5b) |
| d-5ed7e8-d95456 | 2026-10-08 · h1 | next invoked during a running process offers to continue it first, with two alternatives, and interrupts nothing… | folded into d-5ed7e8-0b3e50 |
| d-5ed7e8-eea387 | 2026-10-08 · h1 | next reports what it read, then three actions ranked with cost and why now, recommended first, with review more opening… | folded into d-5ed7e8-0b3e50 |
| d-5ed7e8-174d77 | 2026-10-09 · agent s-5ed7e8-4632df | A plan's line numbers are hints; implementers locate code by name | done in 0.0.31: one plan's convention |
| d-5ed7e8-243441 | 2026-10-09 · agent s-5ed7e8-4632df | align names a carrier whose carrier.toml holds no id and checks the rest | done in 0.0.31: a tool detail; the effect lives in `release.py align`, as d-5ed7e8-69f0e6 reads a missing bundle |
| d-5ed7e8-2791d7 | 2026-10-09 · agent s-5ed7e8-4632df | declined_skills reads the bundle's tree, where carrier.toml lives, not the repository root | done in 0.0.31: a tool detail; the effect lives in `declined_skills` |
| d-5ed7e8-389b56 | 2026-10-09 · h1 | The meta package (M1 to M3) and the consented usage data (U1 to U8) enter 0.0.31 | done in 0.0.31: its scope is in the changelog |
| d-5ed7e8-3c8298 | 2026-10-09 · h1 | Four usage categories, each consented separately and none pre-selected: agent costs, method frictions, learned… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-46230c | 2026-10-09 · h1 | Three proposals held on quote warnings wait for their carrier to offer them again, now that the quote rule is fixed | done: the held proposals are tracked in `meta/roadmap.md` *Blocked outside* |
| d-5ed7e8-51d905 | 2026-10-09 · agent s-5ed7e8-4632df | A trial intake run by a plan uses a scratch copy of the home, never meta/tracking/, since an intake there is a release… | done in 0.0.31: one plan's convention |
| d-5ed7e8-55617b | 2026-10-09 · h1 | At level full, bundle.py usage brief is read at session start, at most 2 KB, most-used first, skipping what the… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-5b183e | 2026-10-09 · h1 | 0.0.31 is cut without its cost pilot; the pilot moves to 0.0.32 or the first minor release | done in 0.0.31: cut without its cost pilot |
| d-5ed7e8-5f4555 | 2026-10-09 · h1 | Costs and frictions are deleted after 90 days; a preference expires 90 days after it was last applied or confirmed, and… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-6092cd | 2026-10-09 · h1 | Usage data lives outside every repository, per user: consent in ~/.config/agent-guides/consent.toml, data in the user… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-61e97c | 2026-10-09 · h1 | A pre-review is one message: at most four important questions still open for the process, each with a recommendation… | folded into d-5ed7e8-c1cf80 |
| d-5ed7e8-669ed5 | 2026-10-09 · h1 | The user sets how much is stored by a level (none, counts, full) with each category and the retention overridable; the… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-71a809 | 2026-10-09 · h1 | The skill trigger eval of 0.0.31 runs in one personal app carrier, holding the owner's own phrasings there | done in 0.0.31: where that release's trigger eval ran |
| d-5ed7e8-796c22 | 2026-10-09 · h1 | The export is brought under its cap by a light general reduction pass first, then by keeping the changelog's releases… | superseded by d-5ed7e8-54bb32 |
| d-5ed7e8-86f7fa | 2026-10-09 · h1 | Usage data never leaves the machine; at a harvest the user sees a local aggregate and decides whether a generalised… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-8e9ebe | 2026-10-09 · h1 | A pre-review's answers are written where each belongs (a decision row, the roadmap, the plan) even when the process is… | folded into d-5ed7e8-c1cf80 |
| d-5ed7e8-96b54e | 2026-10-09 · h1 | The descriptions' cap rises once, for user-walk only | superseded by d-5ed7e8-cf8021 |
| d-5ed7e8-a86d5d | 2026-10-09 · agent s-5ed7e8-4632df | A plan's whole-branch review runs before its records task, so the records carry its outcome | done in 0.0.31: one plan's ordering |
| d-5ed7e8-a93358 | 2026-10-09 · agent s-5ed7e8-4632df | The update's log question names the session log, the one carrier.toml's log points at | done in 0.0.31: the effect lives in `prompt-update.md` question 6 |
| d-5ed7e8-abd06e | 2026-10-09 · agent s-5ed7e8-4632df | export --replace leaves caches and finder metadata where they are, as verify ignores them, rather than deleting what no… | done in 0.0.31: a tool detail of d-5ed7e8-9111af; the effect lives in `bundle.py export` |
| d-5ed7e8-adbd1f | 2026-10-09 · h1 | Whether storing preferences helps is decided by a protocol registered before the first measurement… | off the direction: a change is tried in real use, a controlled measurement only when a claim leaves or a cost visibly rises (d-5ed7e8-5aa03e, d-5ed7e8-346102); the preferences shipped as `prefs` |
| d-5ed7e8-b34538 | 2026-10-09 · h1 | Asked for by name or command, a long process asks only its open questions, and starts at once when none is open | folded into d-5ed7e8-c1cf80 |
| d-5ed7e8-bddc74 | 2026-10-09 · agent s-5ed7e8-4632df | export --replace keeps the legacy tracking outbox with the carrier's own files, proposals/ and incoming/ | done in 0.0.31: a tool detail; the effect lives in `bundle.py export` |
| d-5ed7e8-bebef9 | 2026-10-09 · h1 | Consent is asked once per machine, in the conversation and the user's language, the first time something would write… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-d5e034 | 2026-10-09 · h1 | The export cap's rule is kept as codified (d-5ed7e8-a3e7e8): between releases the export may go over the cap without… | restates d-5ed7e8-a3e7e8, which stays |
| d-5ed7e8-d7c0b7 | 2026-10-09 · h1 | The three long skills (close, decision-review, user-walk) open with a pre-review, in 0.0.31 | folded into d-5ed7e8-c1cf80 |
| d-5ed7e8-e9405d | 2026-10-09 · h1 | 0.0.31 carries what main holds, the update procedure made coherent (i-5ed7e8-d203b6), the export shrunk, the security… | done in 0.0.31: its scope is in the changelog |
| d-5ed7e8-1ed81d | 2026-10-15 · h1 | 0.0.32 is taken by the home and by one canary carrier, chosen for having no branch left open by another agent; if none… | done in 0.0.32: its canary carrier |
| d-5ed7e8-3110f3 | 2026-10-15 · h1 | This release is 0.0.32, a patch; the criterion for the first minor is written in the roadmap (i-5ed7e8-dfae87) | done in 0.0.32: the version label |
| d-5ed7e8-4d9d08 | 2026-10-15 · h1 | A generated proposal carries its own title, and the proposals README names the exemption for the files already written | done in 0.0.32: the effect lives in `render_proposal`, `parse_proposal` and the proposals README |
| d-5ed7e8-765b72 | 2026-10-15 · h1 | a-workaround-that-writes-the-subject-destroys-the-measurement is admitted as a note at 0.0.32, with its literature… | done in 0.0.32: the note admitted |
| d-5ed7e8-8fdd33 | 2026-10-15 · h1 | a-rewrite-cleans-only-what-refs-reach leaves review by its boundary moving: it returns to active, and its check gains… | done in 0.0.32: the note's state and check changed |
| d-5ed7e8-aef668 | 2026-10-15 · h1 | 0.0.32's closing review covers the notes this intake touches and their neighbours, states one verdict per class for the… | done in 0.0.32: its closing review |
| d-5ed7e8-d9ebfb | 2026-10-15 · h1 | 0.0.32 is reviewed in a fresh context before the cut, by two delegates: one over the tools, one over the method's prose | done in 0.0.32: its fresh-context review |
| d-5ed7e8-fe6673 | 2026-10-15 · h1 | The researcher's hook fails closed both ways: the version guard exits 2 when it runs as the hook, and the handler… | folded into d-5ed7e8-7480b9 |
| d-5ed7e8-011bc5 | 2026-11-24 · h1 | usage writes a .gitignore holding  beside its state folder, so a home folder kept as a working tree cannot commit the… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-05fcd3 | 2026-11-24 · h1 | The main working copy's environment is what it has installed and configured, never a fresh install; an editable install… | superseded by d-5ed7e8-381ef9 |
| d-5ed7e8-2f51c2 | 2026-11-24 · h1 | The twenty-nine reasons still written by an agent under a decision the owner accepted are not walked yet: bundle.py… | done in 0.0.34: the walk it scheduled |
| d-5ed7e8-4f76c8 | 2026-11-24 · h1 | A note's cue that names a product is rewritten by mechanism wherever the product-noun check finds it, beyond the one a… | superseded by d-5ed7e8-aa5d67 |
| d-5ed7e8-929f2a | 2026-11-24 · h1 | The export's cap rises to about one and a quarter megabytes, superseding d-5ed7e8-efd0e2 | superseded by d-5ed7e8-ff1637 (the cap raised again; `MANIFEST.md` names it) |
| d-5ed7e8-c5d303 | 2026-11-24 · h1 | A carrier whose integration branch advanced for two months without the bundle re-adopts it on that branch, in the… | done: one carrier's re-adoption at a splice since carried |
| d-5ed7e8-e0a56e | 2026-11-24 · h1 | The product-noun list seeds about twenty public products across stores, clouds, queues and frameworks, short names… | superseded by d-5ed7e8-aa5d67 |
| d-5ed7e8-eb2c2f | 2026-11-24 · h1 | Usage data is refused inside the repository the tool runs in or any repository but one at the user's home; inside a… | superseded by d-5ed7e8-011bc5 |
| d-5ed7e8-efd0e2 | 2026-11-24 · h1 | The export's cap rises to 1,000,000 bytes and no further; the room is not a budget: each growth is justified on its own… | superseded by d-5ed7e8-929f2a, itself superseded by d-5ed7e8-ff1637 |
| d-5ed7e8-21f670 | 2026-11-25 · h1 | Adopt four groups of one carrier's practices (meta/reviews/2026-11-25-one-carriers-process-practices.md): a plan lists… | superseded by d-5ed7e8-fba943 |
| d-5ed7e8-355404 | 2026-11-25 · h1 | Usage evidence may enter a record, but only through a step the owner runs: the tool generalises the figure, the owner… | superseded by d-5ed7e8-7b6df4 |
| d-5ed7e8-5dc49a | 2026-11-25 · h1 | 0.0.35 is cut now with what is built (the harvest sections, the shell case, the usage folder, the push as its own step… | done in 0.0.35: its cut |
| d-5ed7e8-5f8ead | 2026-11-25 · h1 | In bundle.py docs lint, the same link text for two targets and trailing whitespace in prose are warnings, not problems… | folded into d-5ed7e8-c36f2b |
| d-5ed7e8-65da64 | 2026-11-25 · h1 | 0.0.36 is carried to no carrier until every open Next item is finished, in phases from one plan walked before each… | done: the hold on carrying 0.0.36 ended; carried since, and the plugins carry the rest |
| d-5ed7e8-6f4927 | 2026-11-25 · agent s-5ed7e8-05ef22 | The plan template's *Needs, risks and the fresh read* section is required, saying none when empty… | superseded by d-5ed7e8-d0d593, itself folded into d-5ed7e8-9ee578 |
| d-5ed7e8-7b6df4 | 2026-11-25 · h1 | Usage evidence enters a record through bundle.py usage measure: it takes a named question, answers it already… | folded into d-5ed7e8-29d5d6 |
| d-5ed7e8-91eb13 | 2026-11-25 · h1 | The Next plan runs phase by phase, each on its own branch and cut as its own release: independent tasks run in… | done: the phases of one plan; the cap on delegates lives in `carrier.toml` `[delegates]` |
| d-5ed7e8-9dc00d | 2026-11-25 · h1 | A plan and a delegation are estimated in what is later measured — agent wall minutes, tokens and review rounds — with… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-9ebd54 | 2026-11-25 · agent s-5ed7e8-05ef22 | `bundle.py docs fingerprint` reads the order of numbered steps as one chain per list… | superseded by d-5ed7e8-a63064, itself folded into d-5ed7e8-c36f2b |
| d-5ed7e8-a63064 | 2026-11-25 · h1 | bundle.py docs fingerprint reports a changed order of numbered steps as a warning, never a failure; it keeps one chain… | folded into d-5ed7e8-c36f2b |
| d-5ed7e8-ba9c56 | 2026-11-25 · h1 | The redesign's phases 2 to 5 (i-5ed7e8-3a8f87, -46b707, -4a5e6d, -f542de) stay in Next, in the plan's fourth phase | done: a roadmap placement |
| d-5ed7e8-c11cbb | 2026-11-25 · h1 | i-5ed7e8-d3ee51 closes: note-state checks before it moves, so a refused move leaves nothing half done; its seven other… | done in 0.0.36: the item closed |
| d-5ed7e8-d0d593 | 2026-11-25 · h1 | The plan template's ## Needs, risks and the fresh read section is required like the others, and an entry with nothing… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-e09f5f | 2026-11-25 · h1 | 0.0.36 is cut with criterion 2 of the first minor unmet; the gaps the two copy runs found are recorded in… | done in 0.0.36: its cut |
| d-5ed7e8-f13560 | 2026-11-25 · h1 | Before 0.0.36 is cut: a gather of the carriers with its approval table; the five deferred low findings fixed; criteria… | done in 0.0.36: its pre-cut scope |
| d-5ed7e8-f6858b | 2026-11-25 · h1 | 0.0.36 is carried to no carrier until every open item in the roadmap's Next is finished, in phases across releases… | superseded by d-5ed7e8-65da64 |
| d-5ed7e8-fba943 | 2026-11-25 · h1 | Adopt four groups of one carrier's practices (meta/reviews/2026-11-25-one-carriers-process-practices.md): a plan lists… | done in 0.0.36: the four practice groups live in the skills, the plan template and `prompt-context.md` |
| d-5ed7e8-03055d | 2026-11-26 · h1 | The recipes for working in a tree you do not own move in the release to method/topics/environment.md, the first topic… | folded into d-5ed7e8-f40c4f |
| d-5ed7e8-0b7fb2 | 2026-11-26 · h1 | Of the six oldest queued extensions, rows nested-partial-update-replaces, absent-constraint-widens… | done in 0.0.37: the four extensions admitted into their notes |
| d-5ed7e8-0ffe65 | 2026-11-26 · h1 | A live-state file holds fixed fields only (branch, plan, task, files in play as repository-relative paths, scratch… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-12cb12 | 2026-11-26 · h1 | The first minor's scope is the phase on the session built whole first (T7 to T18 and T13), and the proposed minor after… | done: the first minor's scope, a phase since built |
| d-5ed7e8-157394 | 2026-11-26 · agent s-5ed7e8-50510c | The phase's own: an audit that each skill's binding instructions sit at its head and none under a paths: scope or a… | done in 0.0.38: the phase's own tasks |
| d-5ed7e8-2bd30c | 2026-11-26 · agent s-5ed7e8-eb4ffa | The pre-commit hook runs release.py build --check (i-5ed7e8-a4c2b2); its wiring waits for the owner's approval of the… | done in 0.0.37: the pre-commit hook runs `build --check` |
| d-5ed7e8-344610 | 2026-11-26 · agent s-5ed7e8-50510c | Decided by the agent in T5, listed and confirmed by the owner: the plan is always shown before it runs… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-355661 | 2026-11-26 · h1 | The phase on the session adds four skills: brief (a prompt, a status or a hand-off of the work in progress, filled from… | done in 0.0.38: the skills added (`ship` later absorbed by `brief`) |
| d-5ed7e8-385da4 | 2026-11-26 · h1 | The unattended mode's design round (i-5ed7e8-d23f66) runs inside T18, after the plan skill, the live state and the… | done: a design round's placement |
| d-5ed7e8-3b7316 | 2026-11-26 · h1 | The four stages of principle 21 become fourth-level headings (#### 21.1 to #### 21.4), keeping their text and their… | done in 0.0.38: the effect lives in `prompt-context.md` §21 |
| d-5ed7e8-45fdf9 | 2026-11-26 · h1 | A note whose occurrences cross domains carries requests phrased in another domain where it occurred, and check fails… | folded into d-5ed7e8-f40c4f |
| d-5ed7e8-4dea71 | 2026-11-26 · h1 | Where a MOVE's destination is another original, the moved text lives once, in the destination; the source original… | folded into d-5ed7e8-5c68a2 |
| d-5ed7e8-4ec807 | 2026-11-26 · agent s-5ed7e8-50510c | Decided by the agent in T6, listed to the owner, who said to continue: the method says resume, never kept open; a… | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-551561 | 2026-11-26 · agent s-5ed7e8-1362f0 | A cell in a table of medians says which statistic it is when it is not one. The real-session review gave the gate's… | done: one table's cell relabelled |
| d-5ed7e8-554cb3 | 2026-11-26 · h1 | Today's order: the intermittent red-check verdict first (i-5ed7e8-33c9b5), then the cut of 0.0.37 with phases 1 and 2… | done: one day's order of work |
| d-5ed7e8-647a90 | 2026-11-26 · h1 | Every plan proposes its split (groups by the files each writes, what cannot be split and why, each part's model and… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-66e39b | 2026-11-26 · h1 | Topic-based export is deferred and the export stays whole; it reopens when seen_in shows a topic with one domain and… | folded into d-5ed7e8-f40c4f |
| d-5ed7e8-6c6f08 | 2026-11-26 · h1 | Topic-based reading first (a session reads the base loop and, on demand, the topic its request touches, by skill or… | folded into d-5ed7e8-f40c4f |
| d-5ed7e8-738e8f | 2026-11-26 · h1 | The session's state lives in files during the work: bundle.py now --write records what only the agent knows (current… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-7de649 | 2026-11-26 · h1 | Step 8's tables live only in the close skill in the release; the read keeps rule B (what the session knows and the… | done in 0.0.38: the effect lives in the `close` skill |
| d-5ed7e8-8e7d36 | 2026-11-26 · h1 | A plan declares each part's files as globs, and before a merge bundle.py lanes check compares each lane's changed files… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-938d7a | 2026-11-26 · agent s-5ed7e8-eb4ffa | The queue's three defects (two dangling slugs, one claim in two rows, a stale Lacks) are fixed in the rows… | done in 0.0.37: the queue's defects fixed |
| d-5ed7e8-972cb7 | 2026-11-26 · h1 | Each note has one primary topic; another topic reaches it by its cues, never by a second topic field (i-5ed7e8-46b707) | folded into d-5ed7e8-f40c4f |
| d-5ed7e8-ab488f | 2026-11-26 · h1 | Each note records the domains of its occurrences by kind in a seen_in field (kinds only, never names), and the build… | folded into d-5ed7e8-f40c4f |
| d-5ed7e8-af0842 | 2026-11-26 · agent s-5ed7e8-eb4ffa | The eval instrument's three remaining defects are fixed (i-5ed7e8-e09738) and prompt-sync.md names docs fingerprint at… | done in 0.0.37: the eval instrument's defects fixed |
| d-5ed7e8-b2eb58 | 2026-11-26 · h1 | The live-state files live in the repository's common git folder ($(git rev-parse --git-common-dir)/agent-guides/now/)… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-b59904 | 2026-11-26 · h1 | Every MOVE of the cut leaves a pointer in the release, whatever its destination, not only the four the cut plan's… | folded into d-5ed7e8-5c68a2 |
| d-5ed7e8-ba8042 | 2026-11-26 · h1 | Each guard of the phase (the PreCompact hook and the widened SessionStart(compact) in T8, the question-tool hook in T9)… | done in 0.0.38: the phase's guards approved |
| d-5ed7e8-bfed14 | 2026-11-26 · h1 | The brief skill generates a delegate's brief, one-task and multi-task; the multi-task form adds the delegate's handle… | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-ccd765 | 2026-11-26 · agent s-5ed7e8-50510c | Decided by the agent in the walk of the two drafts, listed and confirmed by the owner: nine topics, environment kept… | done in 0.0.38: the agent's rulings of the cut's walk; their effect lives in the method and the cut's ledger |
| d-5ed7e8-d3de15 | 2026-11-26 · agent s-5ed7e8-eb4ffa | A command moves a candidate row to the history (i-5ed7e8-655151) | done in 0.0.37: `release.py dequeue` |
| d-5ed7e8-d4c952 | 2026-11-26 · h1 | A plan measures before it is shown: bundle.py plan calibrate writes the ratio of actual to estimate from earlier plans'… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-dbffad | 2026-11-26 · h1 | The phase on the session takes three design rounds with the owner: a plan proposes and measures before executing… | done in 0.0.38: the phase's design rounds |
| d-5ed7e8-df8065 | 2026-11-26 · h1 | A session that ended without a close leaves its file: at a session's start the hook lists the inactive ones with their… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-e02834 | 2026-11-26 · agent s-5ed7e8-50510c | Decided by the agent for the live state, listed to the owner: every write is atomic; the file is Markdown with fixed… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-e02fa2 | 2026-11-26 · h1 | The live state of bundle.py now lists each active delegate (its task, scratch path, last message time and close… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-e20a63 | 2026-11-26 · h1 | The cut takes the coding read in the release to about 6.2k tokens, both high-risk moves (step 8's tables to close, step… | done in 0.0.38: the cut's figure; the budget lives in `MANIFEST.md` |
| d-5ed7e8-e6530d | 2026-11-26 · h1 | The build runs the text lane (T7, T10) as a delegate in its own worktree, while the main thread does what touches… | done in 0.0.38: the phase's lanes |
| d-5ed7e8-eab6e7 | 2026-11-26 · h1 | One live-state file per session, named by the harness's session id, written atomically (a temporary file renamed); a… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-ef478f | 2026-11-26 · h1 | The coding session's read is cut by about 3,000 tokens, planned first: a plan of the cut names, per section, what moves… | done in 0.0.38: the cut of the coding read; its budget lives in `MANIFEST.md` |
| d-5ed7e8-80caa7 | 2026-11-27 · h1 | bundle.py plan calibrate reports the ratio of actual to estimate over a plan's finished rows and projects what has not… | folded into d-5ed7e8-9ee578 |
| d-5ed7e8-b39039 | 2026-11-27 · agent s-5ed7e8-1362f0 | The live state's fallback session id is one shared id per clone (local), not the writing process's pid. The harness's… | folded into d-5ed7e8-060de4 |
| d-5ed7e8-621e95 | 2026-11-28 · h1 | brief is the brief a delegated agent receives, composed from this session's live state; it is not the router's request… | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-6767ce | 2026-11-28 · h1 | brief prints the whole template, with << ... >> wherever the live state cannot answer, rather than only the fields it… | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-7e3451 | 2026-11-28 · h1 | brief composes and prints; it never refuses an incomplete brief | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-8cb2a3 | 2026-11-28 · h1 | The brief's procedure lives in a skill loaded only when work is delegated, not in a block every session reads | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-16523a | 2026-11-30 · h1 | The router's corpus is the cards and the topic documents; skills stay out of it | folded into d-5ed7e8-bb7148 |
| d-5ed7e8-1a2fd5 | 2026-11-30 · h1 | The router's first population is the reviewer subagent, which stops reading the whole index; the coding session follows… | folded into d-5ed7e8-bb7148 |
| d-5ed7e8-3c9cfe | 2026-11-30 · h1 | The per-release cost pilot stops saying "always" and says what is done: it runs when the release can raise what a… | superseded by d-5ed7e8-346102 (two layers, the gate and real use, from 0.0.41) |
| d-5ed7e8-3f3016 | 2026-11-30 · h1 | The router is a command the session runs, not a generated block: the reviewer's step 2 becomes bundle.py lookup… | folded into d-5ed7e8-bb7148 |
| d-5ed7e8-4bee20 | 2026-11-30 · h1 | 0.0.39 ships with two of its three testing layers unsatisfied, each recorded here rather than passed over: the cost… | done in 0.0.39: shipped with two layers unsatisfied; the layers are superseded by d-5ed7e8-346102 |
| d-5ed7e8-7890dc | 2026-11-30 · h1 | edit-docs covers documentation in any direction — writing a system's documentation, refreshing one the code has outrun… | done in 0.0.39: the effect lives in the `edit-docs` skill |
| d-5ed7e8-8adf4d | 2026-11-30 · h1 | The router declines on a second signal that is not the ranking score: the winning row must share at least a minimum… | folded into d-5ed7e8-bb7148 |
| d-5ed7e8-a0e5ea | 2026-11-30 · agent s-5ed7e8-9b09ff | The minimum of distinct shared terms is never more than a quarter of what the request itself brings, and never less… | folded into d-5ed7e8-bb7148 |
| d-5ed7e8-afac23 | 2026-11-30 · h1 | Per hit the router returns the task row, the card's path and its wrong when line — what it prints today — and not the… | folded into d-5ed7e8-bb7148 |
| d-5ed7e8-e69d33 | 2026-11-30 · h1 | brief absorbs ship: one skill for the gate where work leaves the session, with three exits — to another agent here, to… | folded into d-5ed7e8-c9ebd5 |
| d-5ed7e8-137781 | 2026-12-01 · h1 | 0.0.40 is cut now, with what could be finished on this machine, and its changelog states the trigger eval's failure as… | done in 0.0.40: its cut |
| d-5ed7e8-5cde7f | 2026-12-01 · h1 | 0.0.40 is held until the fix for the trigger failure is built and measured (the plan's M3), rather than cut with the… | superseded by d-5ed7e8-137781 |
| d-5ed7e8-6fa0a1 | 2026-12-01 · agent s-5ed7e8-9b09ff | None of the five rules on a topic document checks that a step-organising one actually carries an ordered section; the… | folded into d-5ed7e8-e38899 |
| d-5ed7e8-aa8109 | 2026-12-01 · h1 | Of the three routine processes named — design, implementation, deploy — only implementation gets a step-organising… | folded into d-5ed7e8-e38899 |
| d-5ed7e8-ac3eb7 | 2026-12-01 · h1 | A guide that organises the steps of a routine process is a topic document — read at the moment of use, named by a… | folded into d-5ed7e8-e38899 |
| d-5ed7e8-b297e9 | 2026-12-01 · h1 | Three groups of ambiguous trigger cases are labelled: delegating inside the session is an exit of brief; close fires… | done: labels of the trigger cases, which live in the case files outside every repository; its third group narrowed by d-5ed7e8-b32f46 |
| d-5ed7e8-9b6493 | 2026-12-03 · h1 | The rule that nothing is deleted from the records is dropped: each deletion from a record (roadmap entries, decisions… | folded into d-5ed7e8-8b1320, which confirms its scope |
| d-5ed7e8-c20d99 | 2026-12-03 · h1 | 0.0.41 takes everything at once: the local plugin with the automatic hooks, plugins split by role, the meta-session… | done in 0.0.41: its scope |
| d-5ed7e8-1857d0 | 2026-12-04 · h1 | Lowering the strength of AGENTS.md and prompt-context.md §15 is proposed as rewrites for the owner to choose, not… | done in 0.0.41: the rewrites were proposed and chosen (d-5ed7e8-c98048) |
| d-5ed7e8-7ac86e | 2026-12-04 · h1 | The owner's user settings allow an agent's git push without force, and ask before any forced push; a push still happens… | superseded by d-5ed7e8-0ccf86, then d-5ed7e8-2a5a73 (the agent pushes `main`) |
| d-5ed7e8-8e30e8 | 2026-12-04 · h1 | 0.0.41 is cut with release.py cycle --cut 0.0.41 and carried to the carriers open on this machine with their full copy… | done in 0.0.41: its cut and carry |
| d-5ed7e8-d16704 | 2026-12-04 · h1 | What the agent is blocked from and allowed to do is reviewed decision by decision inside 0.0.41, from the carrier… | done in 0.0.41: the blocks review ran; its rows are d-5ed7e8-d900ae and d-5ed7e8-d13f5c |
| d-5ed7e8-7e7d0b | 2026-12-06 · h1 | This repository's .claude/settings.json sets CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS to the number in carrier.toml… | folded into d-5ed7e8-d13f5c |
| d-5ed7e8-88af7c | 2026-12-06 · h1 | bundle.py check-local gains four warnings over the host's settings, none a failure: every intended row of the blocks… | folded into d-5ed7e8-d13f5c |
| d-5ed7e8-ad9578 | 2026-12-06 · h1 | bundle.py close prints, from this session's transcript, how many commands ended in the owner's hands and why: denied by… | folded into d-5ed7e8-d13f5c |
| d-5ed7e8-c343b6 | 2026-12-06 · h1 | The destination for an edit of a guard (.claude/hooks/, .claude/settings.json, .githooks/) is a deny, with the agent… | superseded by d-5ed7e8-9d47c0 (a guard's edit stays *ask* for good) |
| d-5ed7e8-d58e6a | 2026-12-06 · h1 | The Bash(curl ) allowance leaves this repository's local settings, so the host's auto classifier judges each curl; the… | folded into d-5ed7e8-d13f5c |
| d-5ed7e8-ed03e4 | 2026-12-06 · h1 | A secret (SSH keys, cloud and container credentials, .env files) is held by the guard hook of d-5ed7e8-380772, which… | folded into d-5ed7e8-d13f5c |
| d-5ed7e8-062113 | 2026-12-07 · agent s-5ed7e8-e32dbc | The guard's declared limit (d-5ed7e8-75125a) also covers heredoc spellings that only a deliberate evasion writes: a… | folded into d-5ed7e8-0a1d1d |
| d-5ed7e8-0ccf86 | 2026-12-07 · h1 | The owner's user settings deny the agent a git push to main; the owner types that push, and the agent pushes every… | superseded by d-5ed7e8-2a5a73 |
| d-5ed7e8-22b48e | 2026-12-07 · agent s-5ed7e8-e32dbc | A Bash command that writes to a guard path (.claude/hooks/, .claude/settings.json, .githooks/) gets ask, not a refusal… | folded into d-5ed7e8-0a1d1d |
| d-5ed7e8-37cb0c | 2026-12-07 · h1 | D3, the scheduled job per machine (the plugins updated, a branch per open carrier with the new release, never a merge)… | superseded by d-5ed7e8-b7b946 (D3's design) and d-5ed7e8-2cf493 (built in 0.0.44) |
| d-5ed7e8-3e4701 | 2026-12-07 · h1 | The owner's language preferences are stored in two places by what they describe: the conversation's and the questions'… | folded into d-5ed7e8-7e9c76 |
| d-5ed7e8-404f79 | 2026-12-07 · agent s-5ed7e8-e32dbc | The language preferences have three categories, the most the owner allowed: conversation (what the agent says)… | folded into d-5ed7e8-7e9c76 |
| d-5ed7e8-51587f | 2026-12-07 · h1 | The owner's global instruction file's language line points at the stored preference instead of naming a language, and… | done: one edit of the owner's own instruction file, outside every repository |
| d-5ed7e8-75125a | 2026-12-07 · h1 | Before the cut of 0.0.41, fifteen of the guard review's sixteen findings… | folded into d-5ed7e8-0a1d1d |
| d-5ed7e8-7ef15e | 2026-12-07 · h1 | Cut 0.0.43 now, with the agent's push of main (d-5ed7e8-2a5a73) and the guard's nine review rounds already on main, and… | done in 0.0.43: its cut and carry |
| d-5ed7e8-98b4ee | 2026-12-07 · agent s-5ed7e8-e32dbc | When a repository's root instruction file names a language too, the stored conversation and questions preferences win… | folded into d-5ed7e8-7e9c76 |
| d-5ed7e8-a168b4 | 2026-12-07 · agent s-5ed7e8-e32dbc | The guard allows a recursive removal inside this repository's host scratch folder (/tmp/claude-<uid>/<encoded root>)… | folded into d-5ed7e8-0a1d1d |
| d-5ed7e8-c6d788 | 2026-12-07 · agent s-5ed7e8-e32dbc | The guard counts find as a recursive read of home or root only with -exec, -execdir, -ok, -okdir or -delete; a find ~… | folded into d-5ed7e8-0a1d1d |
| d-5ed7e8-ca4f26 | 2026-12-07 · h1 | When the guard itself fails (an exception in its own code or while reading a command), it answers ask with the error… | folded into d-5ed7e8-0a1d1d |
| d-5ed7e8-cd4bf8 | 2026-12-07 · h1 | The session-start hook injects the stored preferences in one line at every start; when the conversation's language is… | folded into d-5ed7e8-7e9c76 |
| d-5ed7e8-ddf99b | 2026-12-07 · h1 | A prefs skill shows the stored preferences and changes them through a question dialog, over bundle.py prefs show and… | folded into d-5ed7e8-7e9c76 |
