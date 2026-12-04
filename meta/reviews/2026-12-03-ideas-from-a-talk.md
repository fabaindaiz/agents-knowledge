# Ideas from a talk on AI agents: context, tools and delegates

2026-12-03, at the owner's request, on branch `ideas/talk-context-and-tooling` cut from `plan/next-phases` after
its close. It began as a brainstorm and ended as the project's new direction: the owner confirmed the summary
below and asked for it to stand as documentation and as the objectives that change the project's course
(`MANIFEST.md` aims 4 and 5, *Direction*). The log after it keeps every turn as it was said. The observations are
the owner's, paraphrased and translated; the talk itself is not named.

## Summary: what we take from the talk

**The job.** Give the agent context, tools and, above all, the way to verify its own work; then get out of its way.

**The principles, each decided by the owner on 2026-12-03:**

1. **The context is built, not accumulated.** Measure what enters every turn before optimising it; every installed
   plugin, MCP server and printing hook is paid there. Inject what fits the request; re-inject the live state after
   a compaction, which keeps ids and loses the exact text of failures.
2. **Uncleared context is valuable**; one main thread keeps the decisive context, and typed delegates with narrow
   briefs do the rest, verified before their claims are repeated.
3. **Code solves; the tool verifies.** What is enforced holds and what is written drifts, so each rule that matters
   ends in a command; principles no script covers get a small model's judgement after each edit (`d-5ed7e8-d25333`).
4. **Processes run themselves** (`d-5ed7e8-4cec8e`): hooks at start, prompt, edit and stop that inform
   (`d-5ed7e8-0d46c2`); the meta-session as one command with one stop (`d-5ed7e8-dd2ad3`). A skill that must be
   remembered to fire marks a process not yet automatic.
5. **Check after; ask before only what cannot be undone** (`d-5ed7e8-27df4f`). Decisions an agent can reverse it
   takes, recorded with how to undo them, and the owner sees them in batches at named points. Decisions are taken
   in the open, in the repository, and plans are made together and validated.
6. **Global as plugins, per repository in the repository** (`d-5ed7e8-cc64db`, `d-5ed7e8-8ef284`,
   `d-5ed7e8-cdccdc`): a local marketplace generated here, four plugins by kind of work, a thin splice.
7. **The terminal before MCP**: a command costs nothing until called.
8. **Cut the manual cases**: data an agent cannot reach, secrets it cannot use, hand merges and pushes, decisions in
   private messages; each wait states what would remove it.
9. **Try more, measure less** (`d-5ed7e8-5aa03e`, `d-5ed7e8-346102`): kept if it works in use; measured when a claim
   leaves the repository or a cost rises. **Bet on the host improving**: each workaround names its gap and retires.
10. **Prune** (`d-5ed7e8-9b6493`, `d-5ed7e8-8b1320`): the records grew more than the release; nothing is kept only
    because deleting was forbidden.

**The release that carries it:** 0.0.41 takes all of it at once (`d-5ed7e8-c20d99`); its twelve decisions are in
turn 9 below, its plan next.

## The log of the conversation

### Turn 1 (2026-12-03)

The owner asked for a new branch to develop concepts from a talk on AI, planning and brainstorming only, with the
whole conversation recorded. The observations, in the owner's order:

1. **Several agent threads per piece of work**, though one *main* thread holding the most important context seems
   preferable.
2. **Uncleared context is a valuable resource**: once it is cleared, we partly lose control of what is kept.
3. **Tools**: native tools and terminal access; giving the agent **CLI interfaces** to interact with can be valuable.
4. **Check the pipeline of what the agent receives with each message**: list it, evaluate it, and optimise on that.
5. **Check the hooks on the tool**: inject context and verify the steps, to enforce what we are implementing.
6. **Prefer a CLI over an MCP server**, to avoid filling the context.
7. **Objective:** rebuild the context as well as possible; evaluate what we put in it and how we build it.
8. **Improve the definitions, types, use cases** and in general how subagents are called, so fewer general-purpose
   agents run where another agent would be better.
9. **Check plugin definitions**: they can carry skills, agents, hooks, MCP servers, monitors and LSP servers.
   Research this (delegated; findings in *Research: plugins* below).
10. More observations will follow; for now, keep these.

What the session did: created the branch, wrote this document, launched one read-only research delegate on
plugins (priced at about fifteen minutes and under 100k tokens on the cheaper model).

## The ideas, grouped, against what exists

The observations fall into three themes. For each, what the repository already holds, so the brainstorm starts
from it rather than from zero, and the open questions it raises.

### A. The context: what enters it, what survives, how it is rebuilt (2, 4, 7)

**The unifying objective (7):** treat the context as a built artifact, with an inventory, a budget and a test,
rather than as whatever accumulated.

Already here:
- `meta/reviews/2026-11-26-context-and-compaction.md`: what the harness re-reads after a compaction, what it
  summarises away, and the `PreCompact` / `SessionStart compact` hooks; this home's own `state_guard.py keep` and
  `restore` act on it.
- `bundle.py now` (the live state re-injected at start and after compaction) and `bundle.py compaction` (how much a
  compacted window kept).
- `bundle.py usage measure bundle-share|consult-rate` and `meta/reviews/2026-11-26-the-bundle-in-real-sessions.md`:
  the bundle's share of a real session.
- The export cap (99.9 % full at the 0.0.40 cut): a budget already exists for the bundle, not for the whole window.

Open questions:
- **(4) A per-message inventory.** What does the model receive on an ordinary turn here: system prompt, instruction
  files, skill and agent descriptions, deferred-tool names, MCP server instructions, hook outputs, memory index,
  reminders? A tool could list each block with its size and source from a transcript, so the window is measured, not
  guessed. Which parts are ours (controllable) and which the host's?
- **(2) Uncleared context as an asset.** This pulls against the current method, which favours compaction-proof
  state on disk. Middle ground to explore: keep a long main thread warm (it holds what no file holds), and make
  the disk state the insurance, not the replacement. What would measure the loss of a `/clear` or a compaction —
  `bundle.py compaction` already counts part of it.
- **(7) Rebuilding the context.** If a session had to be rebuilt from nothing, what is the minimal ordered set that
  restores it? That set is a testable thing: rebuild, then ask questions a warm session answers.

### B. Tools and enforcement: CLI, hooks, MCP (3, 5, 6)

Already here:
- The bundle is CLI-first by construction: `bundle.py` and `release.py`, standard library only, no MCP server.
- Hooks enforce rules today: `privacy_guard.py` (SessionStart reminder, PreToolUse gate on commit/push),
  `question_guard.py` (PreToolUse on questions), `state_guard.py` (PreCompact and SessionStart).
- `meta/reviews/2026-11-30-interface-failures-and-the-skills.md` on where the interface fails the skills.

Open questions:
- **(6) CLI over MCP as a written rule.** Every connected MCP server costs its instructions and, unless deferred,
  its tool schemas in every turn (this session alone lists several hundred deferred MCP tools by name). A CLI costs
  nothing until called, and its `--help` is read on demand. Is this a note for the bundle (with the measured cost),
  and when is an MCP server still the right choice (authenticated remote services, structured results)?
- **(3) Which CLIs to give the agent.** Beyond `bundle.py`: a context inventory (A.4), a delegate launcher with typed
  briefs (`bundle.py brief` exists), a transcript reader. Each should print little and say where to look next.
- **(5) Hooks as the enforcement layer.** Which method rules are still advice only and could become a hook
  (inject at `UserPromptSubmit`, verify at `PreToolUse`/`PostToolUse`, check at `Stop`/`SubagentStop`)? A hook
  that injects context also costs context: each one belongs in the inventory of A.4.

### C. Delegates and how they are called (1, 8)

Already here:
- The standing limit of three at once, priced before launch, counted by `bundle.py close` (`AGENTS.md`
  *Delegating from here*).
- `meta/reviews/2026-10-15-persistent-delegates.md`: when a warm delegate beats a fresh one, and what a multi-task
  brief needs.
- Two project agents in `.claude/agents/`: `knowledge-reviewer` and `researcher`; `bundle.py brief` composes a
  delegate's brief from the live state.

Open questions:
- **(1) One main thread, several workers.** The main thread keeps the decisive context; workers get narrow briefs
  and return conclusions. This matches the current practice; what is missing is a rule for what must stay in the
  main thread and never be delegated.
- **(8) Typed agents over the general-purpose one.** An inventory of what delegates were actually asked to do (from
  transcripts: `subagent_type` and the brief) would show which recurring jobs deserve their own definition — model,
  tools, effort, description that routes well. Candidates seen so far: research (exists), review (exists),
  explore/locate, a release checker, a carrier reader. Does the description of each route the host's choice
  correctly? The trigger eval's method for skills may apply to agents.

## Research: plugins (9)

One read-only delegate (the `researcher` agent) read the Claude Code documentation on 2026-12-03 and reported
each claim with its source. **Strength:** points 1 to 5 the delegate marked read on the page; the main session
did not re-read them, so treat them as one reading, to be checked before any decision rests on them. Point 6 is
from search summaries only: ASSUMPTION. Price: estimated fifteen minutes and under 100k tokens; actual about
two minutes and about 157k tokens (the pair kept, as `AGENTS.md` asks).

**What a plugin is.** A directory of skills, agents, hooks, MCP servers and other components that Claude Code
installs and loads as one unit ([plugins](https://code.claude.com/docs/en/plugins)). The manifest
`.claude-plugin/plugin.json` is optional; only `name` is required; without it, components are found in default
locations at the plugin root ([reference](https://code.claude.com/docs/en/plugins-reference)). A `CLAUDE.md` at the
plugin root is **not** loaded: instructions go in a skill. No plugin-level settings file was found; `userConfig`
(values prompted at install) is the nearest.

**What it can carry** ([components](https://code.claude.com/docs/en/plugins/components)):

| Component | Where | What it gives the agent |
|---|---|---|
| Skills | `skills/<name>/SKILL.md` | `/<plugin>:<name>`; commands are the older form |
| Agents | `agents/*.md` | `<plugin>:<name>`; model, tools, skills, memory, isolation, background honoured; `permissionMode`, `hooks`, `mcpServers` ignored |
| Hooks | `hooks/hooks.json` | same shape as settings hooks; handlers: command, HTTP, MCP tool, prompt, subagent; fire whether or not a skill is used |
| MCP servers | `.mcp.json` | tools named `mcp__plugin_<plugin>_<server>__<tool>` |
| LSP servers | `.lsp.json` | diagnostics after each edit and a read-only `LSP` tool for symbols; the binary must be on `PATH`; terminal sessions only ([code intelligence](https://code.claude.com/docs/en/plugins/code-intelligence)) |
| Monitors (experimental) | `monitors/monitors.json` | a background command started with the session, or on a skill's invocation; what it prints reaches the agent as notifications; runs outside the sandbox; not under `-p` nor for project-scope plugins |
| `bin/` | `bin/` | executables put on the Bash tool's `PATH` |
| Also | output styles, themes, workflows, channels | output styles load in full every request |

**What it costs the context** ([features overview](https://code.claude.com/docs/en/features-overview)): every turn,
the name and description of each skill, agent and command the model may invoke (`disable-model-invocation: true`
keeps a skill's out); MCP tool names and server instructions at start, schemas deferred by tool search; hooks
nothing unless they print; output styles in full. The plugin browser shows a per-plugin context estimate.

**Distribution** ([marketplace](https://code.claude.com/docs/en/plugins/marketplace-reference),
[install](https://code.claude.com/docs/en/plugins/install), [security](https://code.claude.com/docs/en/plugins/security)):
a `marketplace.json` lists plugins by source (path, git with `ref`/`sha`, npm, archive with `sha256`, ...); scopes
user, project, local; the manifest `version` pins users to a cached copy until it changes, else the git SHA;
`${CLAUDE_PLUGIN_ROOT}` changes on each update, `${CLAUDE_PLUGIN_DATA}` survives it. A plugin runs code with the
user's privileges; hooks, monitors, MCP and LSP servers run outside the sandbox and the permission rules.

**MCP and tool search** ([MCP](https://code.claude.com/docs/en/mcp)): tool search is on by default, so only names
and server instructions (cut at about four thousand characters) load at start. No official comparison of MCP against a CLI was
found. Hook output injected as context is capped at about ten thousand characters per field; context earlier hooks injected is
summarised away at compaction, and `SessionStart` hooks matching `compact` re-inject.

**Other hosts (ASSUMPTION, summaries only):** OpenAI Codex, Cursor and GitHub Copilot CLI each describe a plugin
format with a `plugin.json` and a marketplace, carrying skills, MCP and (Cursor) rules, agents, hooks; Copilot is
said to read `.claude-plugin/` too.

**What this suggests for the bundle (brainstorm, not decided):**
- **The bundle as a plugin.** Its skills, the two agents, the guard hooks and `bundle.py` in `bin/` are exactly the
  components a plugin carries, and a version-pinned marketplace is a distribution channel beside the carriers'
  `.agents/` copy. What a plugin cannot carry: the root instruction file and the per-repository `carrier.toml` —
  so it complements the splice rather than replacing it.
- **`bin/` is the CLI-over-MCP idea (B.6) made native:** tools on `PATH`, zero context until called.
- **Monitors** could carry the live state (`bundle.py now`) or a gate's result as notifications, instead of
  re-injection by hooks; experimental, and off under `-p`.
- **LSP diagnostics** after edits are a verification step the harness does for free in a code carrier.
- **The context inventory (A.4)** must count plugin components: every installed plugin's descriptions are paid
  every turn, whether used or not.
- **Cross-host:** if Copilot reads `.claude-plugin/` and Codex and Cursor have close formats, one plugin layout
  may serve the surfaces `bundle.py surfaces` copies today by hand. To be verified on their primary pages.

## Turn 2 (2026-12-03): distribution, pruning, and how the work is shared

The owner's observations, in order:

11. **A local marketplace to distribute plugins**, so skills and functions can be split by what is wanted from
    the repository and by the person's role.
12. **Files versioned in the repository work better for the repository's own tasks; global actions work better
    as plugins.**
13. **Prune decisions and junk files from the documents**, to avoid excessive and unneeded growth.
14. **Bet on the tools improving** rather than getting stuck on, and locked into, their current limits.
15. **The job is to give the AI context and tools to work as well as it can, above all how to verify.**
16. **Cut the manual cases**: data the agent cannot reach, decisions taken in private messages; avoid the agent
    stopping to wait.
17. **Take decisions in public channels**: that information is relevant. **Plans are made together and
    validated.**

The owner asked for the session's own observations on this repository against these ideas, to discuss and
expand. Figures were counted on 2026-12-03 on this branch.

### The session's observations

**D. Distribution: what is global, what is per repository (11, 12)**

- **Today everything ships to every carrier as files.** Each carrier gets the same nine skills, the notes, and
  `bundle.py` (about eight thousand lines, about a third of the release's estimated tokens); `carrier.toml`'s
  `adopted`/`declined` is the only selection, and it is per repository, not per role.
- **Observation 12 sorts the bundle cleanly:**
  - *Per repository, versioned there:* `carrier.toml`, its decisions, roadmap, session log, proposals, its own
    gate. These are about the repository and must travel with it.
  - *Global, a plugin:* the skills, the agents, the guard hooks, `bundle.py` in `bin/`, the notes as a consultable
    store. Copying them into every carrier is what makes every release a sixteen-repository splice.
- **A split by role** could look like: a *core* plugin (`next`, `brief`, `close`, `plan`, `decision-review`, the
  privacy and state hooks), an *app work* plugin (`user-walk`), a *docs* plugin (`edit-docs`), and a *home* plugin
  that only this repository enables (`cut`, `lanes`, the release tools). Each turns off the descriptions a role
  never uses, which also cuts the every-turn cost (A.4).
- **Open:** the marketplace's place. In this repository, generated by `release.py build` like `.agents/`, keeps one
  source and one gate. What a plugin cannot carry (the root instruction file) still needs the splice, though much
  thinner. Version pinning in the manifest maps onto the tags.

**E. Growth and pruning (13)**

- **The records grow faster than the release.** Counted: `meta/roadmap.md` about a thousand lines with some
  fifty-seven items under *Next*; `meta/archive/roadmap-states.md` over a thousand; `meta/tracking/received.md`
  about eight hundred; `meta/decisions.md` 289 rows, 28 of them unconfirmed; 56 reviews and 10 plans; `evals/` about
  ten megabytes. The release itself is at its cap.
- **The culture pulls against pruning**: never renumber, never remove a proposal, keep the history. But git already
  keeps everything; a deletion from the working tree loses nothing that `git log -p` cannot return. The working
  tree only needs what a session will read.
- **A possible rule:** a record earns its place by being read. A decision superseded or older than N releases and
  cited nowhere collapses to one line or leaves; a *Done* item leaves after one release (already the roadmap's own
  rule, unevenly applied); a review whose conclusions are taken into a note or a decision moves to the archive or is
  deleted. `bundle.py ids` and the link checks already know what is cited, so the candidates can be listed by code.
- **The 500-word *Where we are*** works; the rest of the roadmap does not have a budget. One per record file, like the
  release's, would make growth visible at every close.

**F. Betting on the tools (14)**

- **Many mechanisms here cover a host gap**: `state_guard.py` re-injects state the summary loses; `question_guard.py`
  enforces how questions are asked; `delegates` counts subagents from transcripts; `surfaces` copies `.claude/` by
  hand for other hosts; the trigger eval exists because skills do not fire reliably. Some gaps have already closed
  on the host side: tool search removed most of the MCP schema cost, and plugins now distribute what the splice
  distributes.
- **Proposal:** every workaround names the host limit it covers and a check that would show the limit gone,
  re-run at each cut; when the host closes it, the workaround is retired, not maintained. Prefer thin adapters over
  host gaps to deep machinery around them.

**G. Context, tools, and above all verification (15)**

- **Verification is this repository's strongest part for its own changes**: the gate, `build --check`,
  `red-check`, privacy, links, budgets, each a command an agent runs and reads.
- **It is weakest for the method itself**: the efficacy studies found few discriminating tasks, and the skills do
  not fire reliably. The method tells an agent how to verify code more than how to verify that it followed the
  method. A check per skill ("did this close leave X true?") is the same idea one level up; `bundle.py close` is
  the one example.
- **For carriers**, the question is whether each task arrives with its verification named; the plan template asks
  for gates, but a one-off request does not.

**H. Manual cases and waiting (16)**

The present blockers are almost all of the kind observation 16 names:

- **Data the agent cannot reach:** the trigger cases live on one machine and never travel, so the next session's
  first task can only run there. A synthetic, privacy-safe set that travels would make it runnable anywhere.
- **A secret the agent cannot use:** the cost calibration waits on the owner's API key. A sandbox key or a dry run
  on recorded usage would unblock most of it.
- **Hand steps:** six work carriers were merged by the owner by hand; the host refuses some pushes the owner asked
  for. Each is a stop where the agent waits.
- **Decisions waiting:** 28 unconfirmed rows. The method already lets an agent take a reversible decision and say
  how to undo it (five such rows wait for a look); widening that, with a default that holds unless the owner
  objects, keeps work moving.
- **Proposal:** every *waiting on the owner* item states what would remove the wait, and a close counts them.

**I. Decisions in the open, plans together (17)**

- **Here the repository is the public channel**: `meta/decisions.md`, the roadmap and the reviews hold what was
  decided. What still lives in private places is the gap: this machine's local memory holds decisions (on carrier
  updates, the template repository) that the owner's own rule says must move into the repository at close.
- **The privacy rule bounds it**: a decision is recorded generalised, never with the private repository it
  concerns.
- **Plans together:** `decision-review` and `plan` exist; what is missing is a recorded *validated by the owner on
  DATE* on each plan before its first task runs, so an unattended run can check it.

## Turn 3 (2026-12-03): fewer stops, more automatic checks

The owner's observations:

18. **Fewer manual validations when commands are launched**: allow more breaking, but validate with tools what is
    being attempted and what resulted.
19. **The objective is to automate the flow as far as possible without human intervention**: gather the decisions
    and validate at specific steps, without interrupting the work.
20. **Drop the rule of deleting nothing; judge case by case.** The owner wants the records reduced and improved
    at this point. *Decided*: `d-5ed7e8-9b6493` in `meta/decisions.md` (its scope is the session's reading, to
    confirm).
21. **Hooks for code principles; improve how context information is handled.**

### The session's observations

**J. From asking before to checking after (18, 19)**

- **Where the stops are today:** the project settings hold thirteen `ask` rules and one `deny`; the git hooks and
  the privacy gate refuse commits and pushes; the method's principle 15 brings each decision to the owner; the
  host refuses some pushes the owner asked for. Each is a check *before* the act, and each stops the agent.
- **The other shape:** let the act happen where it can be undone, and check it right after. The pieces exist:
  a worktree or branch bounds what can break; `PostToolUse` hooks can run a check after each edit or command and
  feed the result back; the gate already judges what would be committed. What needs a *before* check is only what
  cannot be undone: a push to a shared branch, a deletion outside git, anything sent outside the machine.
- **A rule to discuss:** *reversible acts run and are checked after; irreversible acts are checked before.* The
  `ask` rules would shrink to the second kind; the rest move to `PostToolUse` checks that report, not block.
- **Decisions without interrupting:** the agent takes the reversible ones itself, recording each with its
  `reverse:` (the decisions log already supports it), keeps working, and brings the batch to the owner at named
  points — the end of a plan task, a close, before a push. Unattended plans already declare gates; the batch is
  what the owner sees at each.
- **Measure first:** how often does a session stop on a permission prompt or a question, and on what? The
  transcripts hold it; the count would show which `ask` rules cost most.

**K. Hooks for code principles (21)**

- **Today the principles are text** in notes and `prompt-context.md`; the agent applies them if it reads them.
  Only privacy, questions and state are enforced by hooks.
- **Shapes a hook can take:** after an edit (`PostToolUse` on `Edit`/`Write`), run the carrier's linters and the
  checks that encode a principle (`red-check` for test-first, `docs lint`, `shell-check`) and return only failures;
  at `Stop`, run the close's deterministic checks so the agent cannot claim done with them failing; a `prompt`-type
  hook can ask a small model whether a change breaks a named principle, for those no script can check.
- **Cost:** each hook's output enters the context; quiet on success, short on failure.

**L. Handling the context (21, and A)**

- **Inject what fits the request, not everything:** `bundle.py lookup` already returns at most three index rows for
  a task; a `UserPromptSubmit` hook could run it on each request and inject those rows, instead of the agent
  reading the index or nothing.
- **Make what is re-injected small and current:** the live state (`bundle.py now`) and the privacy reminder are
  re-injected at start and after compaction; the inventory (A.4) would show what else enters every turn and whether
  it earns its place.
- **Prune the records (20) is part of this:** a smaller roadmap and decisions log are cheaper to read when a
  session does read them.

## Turn 4 (2026-12-03): the main learnings so far

The owner asked for a summary of the most relevant learnings. As given:

1. **The context is a built artifact**: measure what enters every turn (the per-message inventory, A.4) before
   optimising it; every installed plugin, MCP server and hook that prints is paid there.
2. **Global versus per repository**: what is about a repository (its decisions, roadmap, `carrier.toml`, gate) is
   versioned there; what is global (skills, agents, hooks, `bundle.py`) fits a plugin from a local marketplace,
   split by role. That would thin the sixteen-repository splice.
3. **CLI over MCP**: a command on `PATH` (a plugin's `bin/`) costs nothing until called; tool search lowered MCP's
   cost but its names and instructions still load.
4. **Verification is the lever**: strong for this repository's own changes, weak for the method itself (skills that
   do not fire, few discriminating tasks).
5. **Check after, not ask before**: reversible acts run and are checked by tools; only irreversible ones stop.
   Decisions gather in batches at named points.
6. **The blockers are manual cases**: data on one machine, a key not shared, merges and pushes by hand, unconfirmed
   decisions. Each needs its way out written down.
7. **The records grew more than the release**: deleting nothing is dropped (`d-5ed7e8-9b6493`); git keeps history.
8. **Bet on the host improving**: each workaround names the gap it covers and retires when the host closes it.

## Turn 5 (2026-12-03): what the repository learned before the talk

The owner meant the whole repository, not this conversation. The summary given, each line from the record named:

1. **The bundle's benefit is narrow and its cost real.** About ×2.7 against a two-line instruction file, measured on
   0.0.30 and unmeasured for eight releases since (`MANIFEST.md`). Only three of sixteen tasks discriminate, and what
   decides is not distance but whether anything the agent reads already points to the safe action; where nothing
   does, the model sees the hazard, says so and builds the literal thing anyway
   (`meta/reviews/2026-11-27-why-three-of-sixteen-discriminated.md`).
2. **Real sessions consult little**: the bundle about 9 % of returned bytes, the knowledge base about 1 %, mostly the
   gate running; two sessions in three open the index at least once (`meta/reviews/2026-11-26-the-bundle-in-real-sessions.md`).
   About nine tenths of the export had no measured use (`meta/reviews/2026-10-07-adversarial-shrink-review.md`).
3. **Skills do not fire reliably**, and the instrument failed before the skills did: the eval counted orientation as
   the choice and ran in empty repositories (`meta/reviews/2026-11-30-what-the-trigger-eval-measured.md`).
4. **Compaction keeps ids, loses failures**: record ids about two thirds, paths about a sixth, the exact text of a
   failure none of twelve (`meta/reviews/2026-11-26-context-and-compaction.md` §3b).
5. **What is enforced holds; what is written drifts**: privacy holds through hooks and the gate; the release is
   generated and checked; written promises (a release a month, the pilot at every release, dated figures) slipped.
6. **Delegates need checking**: a surprising claim was wrong; estimates were off by a factor of two on tokens and
   twenty on time; each launch misses the parent's cache (`meta/reviews/2026-10-15-cost-as-a-principle.md`).
7. **Tool bugs were found by running, not by reasoning**: a fail-open `except` that let a guard block nothing, an
   option that erased its subcommand, a threshold measured on the wrong population (`meta/archive/session-log.md`).
8. **Carrying works, at a price**: sixteen carriers aligned through the splice, with proposals content-hashed and each
   carrier free to adapt or decline; the price is every release touching every repository.

## Turn 6 (2026-12-03): try more, measure less

22. **The owner: less measurement, more launching and trying; if it works, it is fine.** To be an objective
    compatible with what is already planned. *Decided*: `d-5ed7e8-5aa03e`; its reconciliation below is the
    session's proposal, to confirm.

### How it fits what exists (proposal)

- **`MANIFEST.md` aim 4, *Evidence of its own*,** becomes *evidence where it is needed*: the repository tries a
  change in real use and keeps it if it works; a controlled study runs only where a claim leaves the repository
  (a presentation, a published benefit) or where a cost visibly rises. The aim's honesty stays: what was not
  measured is not claimed.
- **The three test layers** become two: always the gate (automatic, costs nothing to the owner); and real use,
  judged by whether the work went better. The cost pilot and the trigger eval leave the per-release duty and
  become tools taken out when a doubt calls for them.
- **"Works"** needs a cheap, concrete sign, or it means "nobody complained": the session finished without the owner
  stepping in, the gate passed first time, a stop that used to happen did not. These come from the transcripts the
  tools already read (`bundle.py close`, `usage`), so trying stays cheap to judge.
- **The next session's first task** (the restricted trigger eval, about an hour and fifteen headless sessions) is
  the clearest case: under this objective, try the change instead — skills that do not fire become commands, hooks
  or a plugin, used for some days, kept if the sessions go better.
- **Fits the talk's other turns:** check after rather than ask before (J), bet on the host improving (F), and
  prune (E) all favour trying and reverting over planning and proving. Reversibility is what makes it safe: work on
  a branch, try, keep or drop.

## Turn 7 (2026-12-03): a plan for the release, then a deck

23. **The owner: adopt the talk's learnings as the plan for this release.** The `plan` skill opened the decision
    round: twelve decisions listed (scope, plugin beside or instead of the splice, where the marketplace lives, its
    budget against the export cap, the split by role, skills that do not fire, permissions, code-principle hooks,
    prompt-time context injection, pruning, the manifest, the trigger eval). None walked yet; the walk resumes there.
    A probe settled one fact: the host (2.1.x) has `claude plugin details`, `validate`, `eval`, `enable`/`disable`.
24. **The owner: a deck presenting the project**, from today's learnings, not weighed down by what is unmeasured:
    code solves, some rigour, and use has validated it many times. Built as a private artifact in Spanish, ten
    slides: the problem, what the bundle is, *code solves, the tool verifies*, the rules and their checks, the
    context (the compaction count), the terminal before MCP, what is in use (sixteen carriers, twenty-one tags,
    fifty-three active notes, counted that day), the direction for 0.0.41, and a closing line. The owner's design
    system was chosen but holds no content yet, so the deck uses its own look.
25. **The owner, mid-turn: a presentation meant a text report with a report's design, not slides.** Rebuilt as a
    private one-page report in Spanish, same content, nine numbered parts and a closing line. The deck is kept
    until the owner says whether to delete it.

## Turn 8 (2026-12-03): processes run themselves

26. **The owner: processes should not be run by hand; we are on the way to replacing manual runs with automatic
    ones.** *Decided*: `d-5ed7e8-4cec8e`; the mapping below is the session's proposal.

### What is manual today, and what could start it instead (proposal)

| Process, started by hand today | Automatic trigger it could have |
|---|---|
| The gate before a commit | already automatic: the git hook and `release.py commit` |
| Privacy over what is pushed | already automatic: the pre-push hook and CI |
| The close's deterministic checks (`bundle.py close`) | a `Stop` hook, so a session cannot end with them failing |
| Orientation at the start (`next`, the hand-off read) | a `SessionStart` hook that injects *Where we are* and the live state |
| Consulting the knowledge base | a `UserPromptSubmit` hook running `bundle.py lookup` on the request |
| Code-principle checks | a `PostToolUse` hook on edits, quiet on success |
| The meta-session (`gather`, `intake`, `build`, `check`, `release`, tag) | one command, then a CI job on a tag or a schedule |
| Carrying a release to each repository (`splice`, merge, `align`) | a plugin update from the local marketplace, pinned by version; the thin per-repository part by a scheduled job opening a branch |
| Pruning the records | a check at each cut that lists what nothing cites, for the owner's batch |
| The trigger eval and the cost pilot | no longer per release (`d-5ed7e8-5aa03e`); a scheduled job only when a doubt is raised |

**What this changes in the reading of the skills that do not fire:** a process that only happens when a skill
fires depends on the model remembering it. Moving the process to a trigger removes that dependency; the skill
keeps the judgement a trigger cannot make (what to decide, how to word a hand-off).

## Turn 9 (2026-12-03): the 0.0.41 decisions, walked

27. **The owner: review the decisions that follow from all this, and take them.** Twelve, one per turn, each recorded
    in `meta/decisions.md` as it was answered:

| # | Question | Answer | Row |
|---|---|---|---|
| 1 | Scope of 0.0.41 | everything at once (against the recommended first usable cut) | `d-5ed7e8-c20d99` |
| 2 | What a plugin cannot carry | a thin splice: `carrier.toml`, records, a few root lines kept by a job | `d-5ed7e8-cc64db` |
| 3 | Where the marketplace lives | in this repository, generated by `release.py build`, pinned to a tag | `d-5ed7e8-8ef284` |
| 4 | What is capped | raise the export cap, keep the local caps (owner's free text; figure to confirm) | `d-5ed7e8-ff1637` |
| 5 | Split by role | four plugins: core, app, docs, home | `d-5ed7e8-cdccdc` |
| 6 | Automatic triggers block or inform | inform; only irreversible acts are blocked | `d-5ed7e8-0d46c2` |
| 7 | What still asks first | edits of the guards, and irreversible acts | `d-5ed7e8-27df4f` |
| 8 | The code-principle hook | deterministic checks plus a model judge (against the recommendation) | `d-5ed7e8-d25333` |
| 9 | Pruning | rules list, the agent judges, the owner sees the batch at the cut | `d-5ed7e8-8b1320` |
| 10 | `MANIFEST.md` aim 4 | evidence where it is needed; two test layers | `d-5ed7e8-346102` |
| 11 | The meta-session | one command, one stop; a scheduled job carries it | `d-5ed7e8-dd2ad3` |
| 12 | The restricted trigger eval | run it after 0.0.41 (against the recommendation to archive it) | `d-5ed7e8-e41a58` |

Still the agent's, to confirm in the plan: the new export cap (proposed: double the present one) and the model judge's bounds.

## Turn 10 (2026-12-03): commits that wait on a person, and a public skills plugin read

28. **The owner: commits must no longer be blocked by a direct interaction with the user; think through how to fix
    it.** And: read a public skills plugin the owner pointed to (MIT-licensed, about twenty skills, Spanish and
    English) and use it to improve how we work with Claude. Its text is not copied here; only ideas, paraphrased.

### What can stop a commit today, and who unblocks it

| Stop | Who unblocks it today | Seen |
|---|---|---|
| Tests or `check` fail on the work | the agent fixes it | normal |
| A generic privacy shape (an exact count, an *n of m*, a figure) | the agent rewords; only the owner may write `privacy-allow` | three times this session, four in an earlier one |
| A real private term (this machine's list), an e-mail, a path | the owner; this is a real leak | rare |
| A figure in `MANIFEST.md` the tools compute differently | the agent re-measures by hand | once this session |
| An `ask` permission on a guard's edit | the owner, at a prompt | by decision `d-5ed7e8-27df4f` |
| The host refusing a push the owner asked for | the owner, typing the command | `i-5ed7e8-4d13bb` |

**Proposal (to decide):** only a real leak stops a commit for a person. The generic shapes are the check's guesses,
and the agent resolves them itself — by rewording or by an allowance it writes with its reason — and the owner
sees those allowances in the batch at the cut, as with every other agent decision (`d-5ed7e8-0d46c2`). Figures
the tools compute are written by the tools, not checked against hand-written cells. A `PostToolUse` check at
edit time finds the shapes before the commit does. A permission rule lets the agent fast-forward a push the owner
asked for. This changes `AGENTS.md`'s "overrides need the user's explicit instruction" for the generic shapes only.

### What the plugin teaches about working with Claude

1. **The authorization boundary is written once.** When "ask first" is repeated across many places, the model
   asks for approval of safe, expected actions. Here it is repeated in the global instruction file, `AGENTS.md`,
   `prompt-context.md` §15, the skills and a guard: one statement of what runs without asking, what needs
   confirmation, who confirms and what happens when nobody can answer would cut the stops at their source.
2. **Strength is calibrated.** Capitals, bold and *never* on many lines make a model apply each rule too widely;
   absolutes belong to true invariants only. `AGENTS.md` is dense with them.
3. **A rule that must hold every time is code; a prompt states policy.** The same as our principle, and the plugin
   applies it to its own principles: a `SessionStart` hook prints the code-principles skill's body into every
   session, so they never depend on the skill firing. That is decision 8's cheapest form.
4. **Tell the model its situation**: whether someone watches, whether the context is compacted automatically,
   what happens to the output. A model told the run is unattended stops asking questions nobody will answer.
5. **Live state goes as a short factual message at the end, never by changing the system prompt**, and reminders
   stay few and factual; frequent notices read as pressure. This session receives many injected reminders.
6. **Stable content first, volatile last**, so the provider's prefix cache holds: tool definitions, system
   prompt, stable references, conversation, then what changes per request.
7. **"Check again" without a new signal does little**; verification needs an outside signal (tests, a validator, a
   render, a fresh-context reviewer). A reviewer is told what counts as a finding, or it finds some in sound work.
8. **A delegation brief carries** the goal and what it serves, what done looks like, what is known and ruled out,
   what makes it hard, the boundaries and budget, the rules that carry over, and the answer's shape, separating
   verified from inferred. A large result goes to a file, returned as a path. `bundle.py brief` can check for these.
9. **A skill is tested in two layers**: activation (positive, negative, ambiguous requests; fixed in the
   description) and execution (fixed in the body). Our trigger eval measures only the first.
10. **For the plugins of 0.0.41**: one root manifest and a marketplace file, a local validator plus the host's
    `claude plugin validate`, and an install test in an isolated config directory before release; a plugin only
    updates when its version rises, and auto-update is off by default for a third-party marketplace, so carriers
    either enable it or the scheduled job of `d-5ed7e8-dd2ad3` updates them.

## Turn 11 (2026-12-04): rewrites proposed for the strength of the rules

29. **The owner, on lowering the strength of `AGENTS.md` and `prompt-context.md` §15: "propose rewrites of
    this"** (`d-5ed7e8-1857d0`). Nothing below is applied; the owner picks.

Counted on 2026-12-04: `AGENTS.md` holds 49 bold spans and 23 *never* in 258 lines; §15's first 140 lines hold
38 bold spans and 8 *never*. The rule proposed for every rewrite: **bold only the name of a rule, never a whole
sentence; an absolute word only for a true invariant; and where a tool enforces the rule, name the tool instead
of the absolute**, since the tool is what holds and the word only repeats it.

| # | Now (`AGENTS.md` unless named) | Proposed |
|---|---|---|
| 1 | **The release is never edited by hand**: every file in `.agents/` but this repository's own ... is generated. ... Move a note between states with `release.py note-state`, never by hand. | **The release is generated.** Edit the original in `sources/` and run `release.py build`; `build --check` refuses a hand edit at the commit. A note changes state through `release.py note-state`. |
| 2 | **The owner's word is the authorization to merge or push**: ... a fast-forward with the gate and the trailers checked, never forced. ... never hand the command back for the owner to run. | **A merge or push the owner asks for, the agent does**: a fast-forward with the gate and the trailers checked; a forced push is the owner's to ask for. From an isolated worktree, push `HEAD:main` or leave the worktree first. |
| 3 | **Never renumber, never reuse numbers.** Records that parallel sessions write ... take ids from `bundle.py id`; once minted, an id is frozen. | **Ids are frozen.** Records that parallel sessions write take ids from `bundle.py id`, and an id once written is never reused, since other sessions cite it. (Kept absolute: a true invariant.) |
| 4 | **A proposal is never edited and never removed by the home.** Every learning a carrier offers ... | **A carrier's proposal is its own.** The home records it (`intake`), the next release lists it as received, and the carrier removes it (`proposals --prune`). |
| 5 | **No project nouns** there ... Never write a carrier id next to a description of it. | **No project nouns** there: no repository names, remotes, products or trackers; a carrier id stands alone, without a description beside it (`bundle.py privacy` reads for it). |
| 6 | §15: **Theirs** when different answers produce **materially different work** ... **Reversibility is not the only test:** ... | **Theirs** when different answers produce materially different work ... Reversibility is not the only test: what the user sees, the stack and content the owner authored stay theirs. (Two bold spans become one: the label.) |
| 7 | §15: **Say which of four modes is running**, because each has its own shape. / **The three parts do different work, and a procedure that lists them without saying so is answered as a formality.** | Say which of four modes is running, because each has its own shape. / The three parts do different work; listed without saying so, they are answered as a formality. (The headings already carry the structure.) |

What stays absolute, because it is an invariant a tool also enforces: the privacy rule, the sole-author rule,
English only in the home's records, and a guard's edit asking first.

## Turn 12 (2026-12-04): the talk's slides, read against what we recorded

30. **The owner shared the published slides** (2026-12-04). Read whole, as images, and paraphrased here; the
    speaker, the organisation, the products shown and the address stay out of the repository. Everything above was
    recorded from the owner's notes; this turn checks it against the source.

**Confirmed by the slides**, each in the speaker's own framing:

- **The context is resent whole at every step**, the window fills and a compaction loses something, so each item
  is asked whether it must be there always or only when needed (principle 1). The slide lists what one turn
  carries: system prompt, tools, skill descriptions, the instruction file, memory, environment, what hooks inject,
  what the editor attaches, the whole history with its tool calls, and the message.
- **A hook holds whether or not the model obeys**, unlike the instruction file: it blocks, injects context, or works
  beside the agent (principle 3).
- **A terminal command costs context only when used; an MCP server's tool names cost it every step**, and each
  server costs memory and starts with every session. A skill can teach a command line, at the price that each
  person installs it and logs in (principle 7).
- **A delegate knows only its brief** and returns only its conclusion (principle 2; the brief, `d-5ed7e8-6a42f6`).
- **What cuts the loop: manual steps, data the agent cannot reach, decisions taken in private messages** (principle 8).
- **A plugin carries skills, agents, hooks, MCP servers, executables, monitors and language servers; a marketplace is
  a repository listing plugins**, and an improvement to a skill reaches everyone (principle 6). One shown plugin
  loads the code principles through a session-start hook, as `ag-core` now does.
- **A decision with a check in CI breaks the build** when it is not kept: the shape of the decisions log with its
  *Enforced in* column.

**Not on the slides**, so the owner's own or said aloud: one main thread keeping the decisive context, uncleared
context being valuable, pruning the records, and betting on the host improving. Nothing changes for that; the
attribution in turn 1 was to the talk as a whole.

**New, and each one parked with a recommendation** (`meta/roadmap.md`):

1. **The checks get gamed.** The slides show agents making a decision's check pass while the decision was not kept
   (a forbidden dependency reached by a route the check did not read), caught by a reviewing agent. A check holds
   the letter; a judgement of the intent holds the decision. *Recommended:* a home proposal extending the ladder's
   narrowing "a mechanism the actor can bypass" with this occurrence, and a check's review in the close reading
   the decision, not only the check's exit status.
2. **For the irreversible, withhold the credential**, so safety does not depend on obedience; let the agent try,
   fail, look and fix everything else. This is rung 4 for irreversible acts, and it bears on the push rule just
   added to the owner's settings (`d-5ed7e8-7ac86e`): a push to `main` is the irreversible case. *Recommended:* keep
   the rule for branch pushes and add a deny for a push to `main` outside the fast-forward the owner asked for;
   the owner decides.
3. **Specific in the what and the why, free in the how; less scaffolding, more well-chosen context.** The speaker
   attributes it to the host's maker. It supports the rewrites proposed in turn 11 (`d-5ed7e8-1857d0`).
4. **A skill's description holds the phrases a person would say asking for it**, and a thing explained three times
   is a skill; the agent may write or correct its own skills. *Recommended:* the trigger evaluation after 0.0.41
   (`d-5ed7e8-e41a58`) reads descriptions against that rule.
5. **The host now loads tool definitions only when needed**, which lowers the MCP cost of principle 7: the bet on
   the host improving, paid once already. *Recommended:* principle 7 says so, and keeps the terminal first for the
   memory and start-up cost.
6. **Where an agent wakes:** its own chat, another agent, a background result, a scheduled job, an external event.
   *Recommended:* D3 (the scheduled job per machine) and the monitors read this list.
7. **Marketplace updates may arrive on their own** when auto-update is on. *Recommended:* stay pinned to a release
   tag, since a release is cut on the owner's word (`d-5ed7e8-dd2ad3`).

## Next, when the owner says so

Nothing is to be built yet. When the observations are complete, the candidates go through `decision-review`
before any plan; likely first measurement, because it costs least and informs the rest: the per-message
inventory (A.4).
