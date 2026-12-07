# Where the records live

**Date:** 2026-12-07. **For:** the owner's observation that changelogs and general records should leave the
repositories (a chat channel, for example), each kind weighed for where it belongs, so logs stop causing merge
conflicts (roadmap, *Records out of the repositories*). **Status:** research recorded; the owner decides kind by kind.

## Measured here (2026-12-07)

`meta/` holds 5.1 MB against the release's 2.9 MB. Of 540 commits, the roadmap was touched by 179, the decisions log
by 99, the reviews by 97, the bundle's changelog by 92, the plans by 63. Five merge commits; the conflicts the owner
means arise mostly in carriers, where work branches append to the same session log and roadmap.

## The research (a delegate, reading only)

**VERIFIED** (primary source read): git's `union` merge driver keeps both sides' lines with no conflict markers
(gitattributes documentation; its caveat on order and duplicates was not read). A Discord webhook posts with no login
but cannot list history; reading back needs a bot token with read-history permission, a hundred messages a page and
local filtering; rate limits apply per bot. **REPORTED** (from memory or summaries, not read): the fragment tools
(towncrier, changesets, `changelog.d`), one-file-per-decision records (MADR, adr-tools), git notes' fetch and push
needing explicit refspecs, Discord's retention and terms. No study of changelog merge conflicts was found.

| Record | Recommended home | Second | Why |
|---|---|---|---|
| Session log | a per-machine store outside git, or one file per session | dropped | lowest value; one append-only file is the conflict |
| Release changelog | fragments, one file per change, compiled at the cut | `merge=union` | the established tools' design removes the conflict |
| Decisions log | one file per decision, an index generated from them | rows with `merge=union` | an edited row still conflicts in a shared table |
| Roadmap | one file curated by one writer; the backlog as items | one file per item | most-edited file here |
| Plans | one file per plan, removed or archived when done | — | already one file each |
| Reviews and research | one file per note; old ones to a records repository | — | already one file each |
| Machine state | outside git | — | never travels by intent |
| Cross-repository ledgers | a dedicated records repository, one file per entry | an orphan branch | they belong to no one repository |

**A chat channel** fits notifications only: it is not versioned or reviewable, an agent needs a bot token to read it
back, there is no search through the bot interface, and every message becomes a third party's data, which the
privacy rule weighs (a private repository's detail would leave the machine).
