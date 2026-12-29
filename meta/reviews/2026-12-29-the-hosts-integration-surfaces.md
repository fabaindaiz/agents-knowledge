# The host's integration surfaces, and the five that change a decision here

**2026-12-29.** A survey of what the host offers today for a bundle of this kind, delegated and read against
the official documentation and the changelog for roughly the last three months. The full report named what it
read and what it did not; this is the part that changes something here, plus the corrections it forces.

Everything below carries the reader's own caveat: the pages were read on 2026-12-29, several figures come
through a summarising fetch rather than the page's exact words, and the open questions are listed at the end
rather than resolved.

## 1. A fourth decision exists, and it is the one this repository has been missing

A pre-tool hook may answer `allow`, `deny`, `ask` — **or `defer`**, which ends the turn so the tool can be
resumed later. Nothing here uses it.

This matters because the one thing the method could not express was *"this needs you, and it is not a
refusal"*. On 2026-12-29 that gap was filled by inventing a third internal answer — a **note** handed over as
`additionalContext`, which informs and lets the command run. That was the right move for a check whose only
risk is a misreading. But for *"stop, this is yours"* the host already has `defer`, and it does what a
refusal cannot: it leaves the call resumable instead of making the agent compose it again.

**Not adopted here yet, and not blindly:** `defer` ends the turn, so its cost is the turn, and its effect on
an unattended run is unmeasured. It belongs in the design round on how the agent should guide the owner, as
the candidate for "requires your attention", against the note (which does not stop) and the question (which
stops and asks).

## 2. Why two hooks disagreeing produced the behaviour seen this morning

When several pre-tool hooks answer, the documented precedence is **`deny` > `defer` > `ask` > `allow`**, and
permission rules are evaluated *after* hooks, so a `deny` or `ask` rule still wins over a hook's `allow`.

That is the full explanation of the defect fixed earlier today. Two copies of the question hook were wired on
one event; the tree's copy answered `ask` with a repaired question, the installed plugin's older copy
answered `deny`, and `deny` won. The repair was never reachable while both ran. The fix made only one of them
answer; the precedence rule says why nothing short of that would have worked.

Also relevant and not known here before: **`permissionDecisionReason` is shown to Claude only for `deny`**.
So an `ask` or `allow` that wants to say something must say it in `additionalContext` — which is what the new
note does, by luck rather than by reading.

## 3. A correction: the skills are namespaced, and the item written this morning is half wrong

An item was opened today (`i-5ed7e8-fb52db`) saying every skill exists under two names here and **nothing
says which one a session gets**. The second half is wrong. The documentation states the resolution order:
a personal skill beats a project one, a project skill beats a bundled one, and **a plugin's skills are
namespaced as `plugin-name:skill-name`, so both load and neither shadows the other**. A bare name resolves to
the repository's own copy.

What survives of the item is smaller and still real: both names are offered to the model, the two bodies
differ (the plugin ships the shortened release form), and nothing stops a session from invoking the
namespaced one and getting an older text. That is a routing risk, not an ambiguity in the host.

The item is corrected rather than closed, and this is written down because the original row was composed
from a measurement — four skills compared, all four differing — without checking what the host does with the
duplicate. The measurement was right and the conclusion drawn from it was not.

## 4. A version gate the bundle could declare instead of inventing

A plugin manifest may declare `engines: {"claude-code": "<semver range>"}` (from the host release that introduced the key). An
out-of-range host does not install, update or load the plugin. Manifests carrying the key fail on hosts older than
that release, so declaring it sets a floor twice over.

This is adjacent to the open half of `i-5ed7e8-2cf3f2` — a session not knowing which release its hooks come
from. `engines` does not report the version, so it does not close that item; it is the mechanism for refusing
a host, not for telling a session what it is running. Three routes to the version itself exist and **none was
tested**: the installed-plugins record, the plugin root's path (which contains the version directory), and
the init event's plugin array.

## 5. State that survives a plugin update

`${CLAUDE_PLUGIN_ROOT}` changes with every version, so anything written beside the tool is lost on update —
which is why a spare copy and a live state file are kept outside it here. The host offers
`${CLAUDE_PLUGIN_DATA}`, a per-plugin directory that persists across updates and is removed when the last
installation is uninstalled. It is machine-local, like what this repository already uses, so adopting it
would buy tidiness rather than a capability.

## 6. Limits worth writing down before the next hook is built

- **Hook output is capped at 10,000 characters** for `additionalContext`, `systemMessage` and plain stdout;
  over the cap the output is written to a file and the hook is handed a path plus a 2,000-character preview.
  The guard's longest message is far under this; a future check that prints a diff is not.
- **Timeouts by hook type:** command, HTTP and MCP-tool 600 s; a `prompt` hook 30 s; an `agent` hook 60 s;
  `UserPromptSubmit` 30 s. A model-backed check on a question therefore has 30 seconds, which prices the
  "let a model judge the question" option in the current design round.
- **A hook that times out does not block** unless it declares `onFailure: "block"`. Several checks here rely
  on failing open, which matches; one that must hold would need the flag.
- **Exit 2 blocks before permission rules are evaluated**, and a call blocked that way stays blocked even if
  another hook answers `allow`.
- Matching hooks on one event **run in parallel**, and identical handlers from several settings files run
  once.

## 7. What the survey could not settle

- **Concurrency of model-backed hooks contradicts itself** between the reference (12 at once) and a
  changelog entry (24 per session plus 12 past their timeout). Unresolved; to be measured if it matters.
- Whether `systemMessage` is shown to the person, to the model, or both.
- The introduction dates of most hook events, and whether a session can report its own plugin version
  directly.
- The conflict rules for the stop and permission-request events were not in the part of the page read.

## What to do with this

Nothing was adopted on the strength of this review. Three things are now candidates with a price:
`defer` in the guidance design round (section 1); `engines` as a floor for the plugin (section 4); and the
correction to `i-5ed7e8-fb52db`, which is the only change made immediately, because leaving a wrong sentence
in the roadmap is worse than leaving the item open.
