# Ideas from a talk on AI agents: context, tools and delegates

2026-12-03, at the owner's request, on branch `ideas/talk-context-and-tooling` cut from `plan/next-phases` after
its close. **Brainstorm only: nothing here is decided or to be implemented yet.** The owner will add observations
in later turns; each is appended to the log below as it arrives, then mapped to what the repository already has.
The observations are the owner's, paraphrased and translated; the talk itself is not named.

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

Pending: the delegate's report is entered here when it returns, each claim with its source.

## Next, when the owner says so

Nothing is to be built yet. When the observations are complete, the candidates go through `decision-review`
before any plan; likely first measurement, because it costs least and informs the rest: the per-message
inventory (A.4).
