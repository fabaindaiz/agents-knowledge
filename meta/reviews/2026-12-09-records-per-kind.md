# Where each kind of record lives: a recommendation per kind

Research for `i-5ed7e8-d3be83`, 2026-12-09 (`s-5ed7e8-4deb5e`), by a read-only research delegate; it extends
`meta/reviews/2026-12-07-where-records-live.md`, whose measurements it reuses (the delegate's shell refused `git`, so
nothing was re-measured). Input to the owner's decision-review; nothing moves before it.

## Answer

No single mechanism fits every kind. Records that grow by appending become one file per entry in the repository,
with a generated index; only the session log leaves git; the roadmap's hand-off stays one file with one writer; the
ledgers that span repositories live in a place no single repository owns. A chat channel, the forge or a wiki is the
primary store for no kind.

## Measured (2026-12-07, not re-run)

- `meta/` about 5 MB against the release's about 3 MB.
- Over 540 commits: the roadmap touched by about a third, the decisions log, the reviews and the bundle changelog
  each by about a sixth, plans by about an eighth.
- Few merge commits here; that conflicts arise mostly in carriers is an ASSUMPTION, to verify with
  `git log --merges --name-only` in two or three carriers.
- The roadmap and the decisions log change together in commit after commit; `meta/tracking/*` changes as a block;
  the session log and the roadmap states change at each close.

## Primary sources read

- Git's `merge=union` (https://git-scm.com/docs/gitattributes): a three-way merge that keeps both sides' lines with
  no conflict markers; added lines may land in any order and the result must be checked. A custom merge driver is
  defined in `.git/config` and so does not travel with a clone; only the built-in `union` is enabled by a committed
  `.gitattributes`.
- towncrier (its tutorial, towncrier.readthedocs.io): one fragment file per change, compiled into the news file at
  release; orphan fragments need no issue id.
- MADR (adr.github.io/madr) and adr-tools (its README): one file per decision with
  status (proposed, accepted, superseded by), date and deciders.
- Not read, ASSUMPTION: changesets, Keep a Changelog's guidance on merges,
  the forge's issues and wiki, git notes' refspecs.

## Per kind

| Kind | Recommended | Price | Risk | Second choice |
|---|---|---|---|---|
| Session log, agent changelog | outside git, per machine; what another machine needs travels in the hand-off | small: a path, carriers stop committing their log | no cross-machine history; it is rarely read | one file per session in the repository, named by time and session id |
| Decisions log | one file per decision named by its id (ids are already unique), MADR-like fields, a generated index | medium: a one-time split, a standard-library generator, a check the index is current | a committed index conflicts unless generated at release or ignored | keep the table |
| Roadmap and hand-off | the hand-off a small file one session rewrites at close; the backlog one file per `i-` item, state in front matter, the list generated | high: migration and generator | two sessions rewriting the hand-off still collide; one writer per close | the hand-off apart, the backlog kept whole |
| Reviews and research | as now, one dated file each; old ones to an archive folder if size matters | near zero | moved links break; leave a stub index | — |
| Release changelog | fragments compiled at the cut by `release.py` into Keep a Changelog; no third-party package | low to medium | the cut fails on a malformed fragment | `merge=union` as a stopgap |
| Tracking ledgers | append-only ones (history, received, cut ledger) one file per entry or `merge=union`; `INDEX.md` generated; carriers and machines in a records repository beside the per-machine manifest | low for union; medium for the records repository | a second remote to fetch and its own privacy check | an orphan branch, which agents forget to fetch |

Rejected as primary store: a chat channel (reading back needs a bot token and paging, nothing versioned, a third
party holds the data); the forge (bound to one vendor, not versioned with the code, plausible only for backlog items,
not researched).

## Order of work, cheapest first

1. Changelog fragments and `merge=union` on the append-only ledgers.
2. Decisions as files.
3. The roadmap split.
4. The records repository for the cross-repository ledgers.

Delegate: about 6 minutes, about 60k tokens, against an estimate of 30 minutes and 100k.

## Measured after the owner's answer (2026-12-09)

Merges resolved by hand (a merge whose combined diff is not empty, `git show --cc --name-only`), in two carriers:
one carrier, tens of such merges, about three in four touching records (the roadmap in about half of them, the
decisions log in about four in ten, the agent changelog in about a third); another, about a quarter of its fewer such
merges touching records (mostly the decisions log).
Two more carriers had no or one merge. The conflicts are real and mostly in records, as assumed; the roadmap and the
decisions log, which step a leaves in place, conflict more than the changelog it moves. Steps b and c come first in
their review.
