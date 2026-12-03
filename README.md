# agents-knowledge

**A versioned `.agents/` bundle for AI coding assistants: engineering judgement your agent does not
have, a method for using it, and the experiments that try to prove it does not help.**

## The problem it is for

Agents are well read. Ask one about retries, defaults, test doubles or deploy ordering and it gives you
the textbook answer, and usually the textbook is right.

**The expensive cases are the ones where it is wrong, and nothing in the agent's training tells it which
case it is in.** A fallback value that quietly matches production. A check nobody ever watched go red. A
join on a key one side may lack. The agent writes the plausible thing, the tests stay green, and the
defect ships.

This repository collects that missing part — **which heuristic applies, where it stops working, and how
to tell** — and a way to carry it between repositories without it rotting.

## What we actually do

Three things, each a separate folder and a separate claim.

### 1. Notes that carry a boundary, not advice

Each note makes one claim in the imperative, names the case where the usual answer is wrong, and says
how to check it. The boundary is not decoration: it is what stops a rule being applied where it does
harm. For example, from *a check must be seen to fail*:

| Field | What it holds |
|---|---|
| **claim** | A gate, audit, filter or count earns trust only after it has been seen to go red on a planted violation |
| **boundary** | Checks whose detection an external conformance suite already proves — even then, the local wiring still owes one plant-and-watch |
| **check** | each new check was seen red once on a plant of the defect it exists for, in the real artefact |
| **confidence** | `measured`, `reasoned` or `inherited` — what was paid for, against what is only believed |

An area index shows each note as a card (claim, *Not when*, how to verify), so an agent opens the note
only when the boundary is unclear. A note stays only while the evidence supports it: when evidence
disputes it, it moves to review and stays usable, marked, until it gets a verdict.

### 2. A method for the sessions where it pays

Not a process for every task. The bundle carries paste-ready prompts for the sessions that go wrong
without one — bootstrapping a repository, updating it, harvesting what it learned, evaluating its
current setup — and skills for the moments inside a session that have a shape: closing it so another
machine can continue, planning work that outlives one sitting, walking the decisions of a design before
anything is built, splitting work between parallel agents.

### 3. A release that travels and can be checked

The bundle is versioned, checksummed and copied into a repository as `.agents/`. A carrier updates
itself from its own `incoming/` with the procedure it already holds; `bundle.py verify` checks the
checksums, the links, the routing and that nothing private leaked. **A bundle is offered, never
pushed:** `.agents/carrier.toml` belongs to the repository that holds it, and records what it adapted
and what it declined.

## What we know, and what we have not shown

This is the part most collections of AI rules leave out, so it is here near the top.

**The method is measured against itself, with the protocols registered before the trials and the
results published as they fall, including the ones that went against us.** Three studies, in
[`evals/`](evals/):

| Question | Where | What it has found so far |
|---|---|---|
| Does a note's content change a decision? | [`PROTOCOL.md`](evals/PROTOCOL.md) | exploratory pilots only. A content effect appears where the decisive fact is out of sight, on few tasks, without significance. **The confirmatory run has not been done** |
| Does carrying it change ordinary work, and at what cost? | [`PROTOCOL-general.md`](evals/PROTOCOL-general.md) | no data. The cost pilots put the bundle at about twice the base model per non-trivial task, against an aim of one and a half |
| Do the skills fire when they should? | [`skills/PROTOCOL-trigger.md`](evals/skills/PROTOCOL-trigger.md) | **mostly they do not.** Firing rates well below the bar the method sets, with wrong-firing near zero. Removing the competing skills and tools changed nothing, so the listing is not the cause |

**What that last row cost us to learn:** an obligation written into the root instruction file barely
moves a skill; naming the skill moves it by more than twenty times, and a skill description rewritten
to claim the moment it owns moved one skill by about eighteen times its baseline. None of them reaches
the bar. Those numbers are in [`evals/`](evals/) with their intervals and their run counts.

So the honest claim is not *this makes your agent better*. It is: **here is the judgement, here is the
method, here is what we measured, and here is what we have not shown yet.**

## Using it in your repository

1. **Copy a release.** Take the files a release's `.agents/SHA256SUMS` lists into your repository's
   `.agents/`, and nothing else: no other repository's `carrier.toml`, proposals or reports.
2. **Bootstrap.** Open your agent at the root of your repository and paste the *Paste this to start*
   block of [`method/prompt-bootstrap.md`](.agents/method/prompt-bootstrap.md). It mints your
   repository's random id into `.agents/carrier.toml` and wires your root file: `AGENTS.md` names
   `.agents/`, and for Claude Code `CLAUDE.md` imports `AGENTS.md`. Nothing in `.agents/` loads by
   itself.

To judge your current setup before adopting anything,
[`method/prompt-evaluate.md`](.agents/method/prompt-evaluate.md) reviews a repository's AI instructions
and writes a report without changing anything.

## The three folders

**`.agents/` holds only what a carrier runs; everything needed to write or release it stays outside.**

| Folder | What it holds | Ships |
|---|---|---|
| [`.agents/`](.agents/) | the method prompts and their shared reference, the notes in short form with their indexes, `tools/bundle.py`, `CHANGELOG.md` and `SHA256SUMS`. [`.agents/README.md`](.agents/README.md) is the way in | yes: copy it and you have everything a carrier needs |
| [`sources/`](sources/) | the originals, the only content edited by hand: the full notes, the hand-written files that ship, the templates | no; the release is generated from it |
| [`meta/`](meta/) and [`evals/`](evals/) | how a release is made and the records that make it; the experiments | no, and they never have |

**What this repository will not become, and the limits every release is held to, are in
[`MANIFEST.md`](MANIFEST.md).** An item that serves none of its aims does not enter.

## Updating and verifying

The bundle follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html), one version for the
whole bundle, in `.agents/README.md`; releases are tagged `vX.Y.Z` here. While the version is `0.0.z`,
any release may change what a carrier depends on. One release a month carries what accumulated, and a fix for a
privacy leak or a data loss ships as a patch at any time. The first minor release, `0.1.0`, is cut only when the
criteria in [`meta/roadmap.md`](meta/roadmap.md) (`i-5ed7e8-3e6760`) hold, each checked: among them, a cost at most
twice the base model's. [`.agents/CHANGELOG.md`](.agents/CHANGELOG.md)
follows Keep a Changelog; `bundle.py changelog --since X.Y.Z` prints what changed since the version you
hold. To update, put the new release in `.agents/incoming/` and run
[`method/prompt-update.md`](.agents/method/prompt-update.md).

`.agents/SHA256SUMS` proves a copy is intact (not who made it), without this tool:

```bash
cd .agents && sha256sum -c SHA256SUMS      # or: shasum -a 256 -c SHA256SUMS
python3 .agents/tools/bundle.py verify     # also links, routing, privacy, unlisted files
```

The tool needs Python 3.11 or newer and nothing outside the standard library.

## How a release is tested

Every release is tested in three layers. **Always:** the gate — the tools' tests, the checksums, the
links, the routing, the privacy check over every tracked file. **When the release can raise what a
session pays:** a cost pilot against the base model, registered before its trials, with the tasks that
discriminate still passing; a release whose cost rises does not ship. **When a skill's description
changes:** that skill's trigger eval runs again, and a run whose canary does not fire measures the
harness rather than the description.

A release that skips the cost pilot records in its place the two measurements that cost nothing — what a
session reads, and the total of the descriptions every session loads — and says so. Once, at a frozen
tag, an external benchmark of real issues the model has not seen runs under its own protocol.

## Keeping several repositories in sync

A *meta-session* runs from here over every carrier open on the machine: it gathers what each one's
harvest learned, builds and tags one release, splices it into each carrier and checks they all end
on that version. Each machine lists its own carrier paths in `~/.config/agent-guides/carriers.toml`,
which is never committed. [AGENTS.md](AGENTS.md) describes the procedure.

**A home is one author's line of the bundle, not the only copy.** Random carrier ids, record ids minted per
repository, the `upstream` field and content-hashed proposals let lines diverge without colliding and later be
merged, keeping the best of each. Each author answers for their own line. A finding that is not the line's
owner's, from another line, a carrier, an agent or the literature, is data until reviewed: nothing merges or is
accepted by itself, and the tools report while people decide.

## Conventions

- **Nothing private, direct or reconstructible.** No detail that identifies a private repository,
  its owner, customers or infrastructure, or any person who uses the bundle, including by combining
  harmless-looking facts. `bundle.py privacy` enforces it, alongside hooks and CI.
- **English only**, whatever language the host repository uses.
- **The carrier wins.** A repository's own rules override the bundle's, and it may adapt or decline any part.
- **Plain tools.** The standard library only; nothing third-party enters without the owner's yes.
- **No project nouns.** A repository is named only by a random id it minted for itself
  (`r-xxxxxx`), never next to a description of it; domains are named by mechanism, not product.
- **Records written by parallel sessions are not numbered**: they get an id from `bundle.py id`, so
  two sessions on different branches never mint the same one. Numbers are never reused or renumbered.

The complete list, with what enforces each rule, is in [`.agents/README.md`](.agents/README.md).
Contributions are covered in [CONTRIBUTING.md](CONTRIBUTING.md).
