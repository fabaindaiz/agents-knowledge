# Secrets typed by the owner, and the software around agents

**Date:** 2026-12-07. **Asked by:** the owner, two ideas sent during the guard fixes: an easy way to give the agent a
credential that never enters the chat, and what software people use with agents, by kind. **How:** two read-only
delegates on primary sources; each claim below is marked **V** (the primary source was read) or **R** (reported, from
a summary, a search result or memory: an ASSUMPTION until verified). **Status:** research only; nothing is decided.

## 1. A secret the agent uses and never sees

**No agent host offers "the human types a secret, the agent sees only a path".** The hosts' features keep secrets the
agent already has out of its commands or output:

- Claude Code's sandbox (V, sandboxing page): it protects nothing by default. `sandbox.credentials` can *deny* a file
  or variable, or *mask* it: the command sees a placeholder, and a TLS-terminating proxy puts the real value back on
  requests to named hosts. *Mask* needs `network.tlsTerminate` and is read only from user or managed settings. On macOS
  a masked file is unreadable. Read, hooks, local MCP servers and `excludedCommands` run outside the sandbox.
  `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` removes credentials from every subprocess.
- The `!` prefix adds the command **and its output** to the conversation (V, interactive mode page). A tool run that
  way must print no value.
- Another CLI agent's environment policy can drop variables named like KEY, SECRET or TOKEN, but its own page says
  the default keeps them (V). A third agent's variable redaction is off by default and "best effort", and it loads
  `.env` files from the project and its parents unless told not to (V).
- Password-manager CLIs put values into one child process's environment at run time (`op run`, V). Other processes of
  the same user can read that environment, per its own page. A third-party macOS broker over a password manager asks the
  owner through a native dialog that shows the command, then runs it with the values (V). It brokers stored items; it
  does not capture a new one.

**Where a secret leaks anyway** (R unless marked):
- the command's own output, returned to the model (`curl -v`, a server echoing headers);
- `env`, `printenv`, `set -x`;
- the process list, when the value is in argv;
- the transcripts on disk, kept for `cleanupPeriodDays` (V that the setting exists);
- shell history.

The one fix for the transcript is that the value never enters it.

**A design to try** (R: the commands were not run here):
1. `bundle.py secret ask NAME` opens a hidden-input dialog:
   - macOS: `osascript` `display dialog ... with hidden answer`;
   - Linux: `zenity --password` or `kdialog --password`, falling back to `read -rs </dev/tty`.
2. It writes the value with `umask 077` to a session folder outside every repository (the folder and the file readable by the owner alone).
3. It prints only the path. It never prints the value or its length.
4. Commands use the secret by path, never by value:
   - `curl -H @PATH` for a header file, or `--netrc-file` / `-K PATH`;
   - for a variable, `bundle.py secret run NAME -- CMD` sets it only in that child.
5. The guard refuses reading the folder (`cat`, `cp`, `base64`, interpreters), as it does `.ssh` and `.env` now.
6. The settings deny `Read(<folder>/**)`. In the sandbox mode (b), `credentials.files` denies the folder.
7. A time limit or the close removes the folder.

**Risks:**
- A command the parser does not read still reaches the file; only the sandbox closes that.
- The program that uses the secret can echo it.
- A dialog the agent opens can be used to ask for a secret it should not have, so the dialog names the command that
  will use it.
- Files left on disk, including in backups.

## 2. The software around agents

**What the slides name** (read whole, 61 pages):
- harnesses: Claude Code, Codex, Cursor, OpenCode, "the same loop";
- their native tools;
- MCP (tools, resources, prompts; local or remote; costs a process and tool names per step);
- skills, hooks, subagents, plugins and marketplaces, monitors;
- the skill-plus-CLI pattern;
- services given to the agent as context or tools: a tracker, a chat, product analytics, mail.

The rest is concepts, already in `2026-12-03-ideas-from-a-talk.md`. Two kinds of software, and how each keeps context
(V unless marked):

| Kind | Examples | How context and memory are kept |
|---|---|---|
| **Places to work with the agent** | | |
| Terminal harness | Claude Code, Codex CLI, OpenCode, Aider (R) | instruction files, the transcript, a summary at compaction; Claude Code also has auto memory: a per-project `MEMORY.md` and topic files, its first lines loaded every session, switchable off |
| IDE or desktop app | Cursor, VS Code, a desktop chat app | the editor attaches files and selections; rules files (R) |
| Web or cloud workspace | hosted chat, cloud agent sessions | hosted session state and remote MCP servers |
| Parallel-agent dashboard | a terminal manager of several agent sessions | one git worktree per task; no shared memory |
| **Tools given to the agent** | | |
| Memory as a service | mem0; a stateful-agent runtime (formerly MemGPT) | vector and entity indexes, hosted or self-run; the runtime's figures are its vendor's own |
| Memory as a graph | a temporal knowledge graph library; the reference MCP memory server | facts with validity windows; a local graph file |
| Memory as notes | a Markdown-notes MCP server; the "memory bank" convention (R) | Markdown files, readable by people and git |
| Repository map | Aider's repo map | ranked by the dependency graph, computed per request to a token budget, not stored |
| Code search and symbols | a symbol-level MCP server | an index from language tooling (R) |
| Library documentation | a versioned-docs service, as a CLI plus skill or as MCP | fetched on demand |
| Browser | a browser-automation MCP, whose own page recommends CLI plus skill for coding agents | page state only |
| Sandbox | cloud sandboxes for generated code; isolated VMs | throwaway machines |
| Tracing | a self-hostable LLM tracing service | its own database |
| Secret broker | an MCP server holding the token; the password-manager CLIs of section 1 | outside the model's context |

**Against this repository:**
- **It covers:** the terminal harness, skills, hooks, subagents, plugins and a marketplace, memory as files in git,
  and a CLI.
- **It lacks:** memory services, vector or graph indexes, code search, a sandbox layer (beyond the host's), tracing,
  and a secret broker.
- **Worth trying, cheapest first**, each costing a skill's one-line description per turn and nothing until called:
  - the docs service as a CLI plus skill;
  - browser checks as a CLI plus skill, for carriers with a screen;
  - a decision on the host's auto memory: it loads every session and holds what this repository says must live in
    git (`memory-diff` already compares the two).
- **Not now:** memory services and graphs add a service and a retrieval step for what the decisions log and git
  already give, with provenance.

## 3. Tools: how one is defined, and a secret used without being read

Asked by the owner the same day, on widening the secret deny rules: "I want ways to use them with the agent without
them being read and passed into the conversation; a proposed mechanism that keeps security and privacy, maybe a
tool". Read in the host's hooks, sandboxing, plugins, MCP, settings and Agent SDK pages (V); the MCP specification
itself was not read (R).

**The ways to give the agent a tool:**

| Way | Where it runs | Context per turn | Output reaches the model | Can hold a secret unseen |
|---|---|---|---|---|
| MCP server, local or remote (also a plugin's `.mcp.json`) | its own process; whether the sandbox covers it is unverified | tool names and the server's instructions; schemas on demand | yes, capped | yes, when no tool echoes it |
| A plugin's `bin/` | as a Bash command, inside the sandbox and the rules | nothing until called | as Bash output | only from a file or a keychain it may read |
| A skill with scripts | as Bash | its description | yes | as `bin/` |
| A hook | a host subprocess | nothing unless it injects text | PreToolUse `updatedInput` rewrites a command before it runs; PostToolUse `updatedToolOutput` replaces what the model sees (the original stays in telemetry) | yes |
| A custom tool of the Agent SDK | inside the host application | deferred | yes | yes |
| `sandbox.credentials` *mask* | sandboxed Bash; a proxy swaps a placeholder for the value on requests to named hosts | nothing | only the placeholder | yes; needs `network.tlsTerminate` (experimental), user-level settings only; on macOS file masks fall back to *deny*; tools that ignore the proxy (ssh, most database drivers) cannot use it |

**A secret used, never read**, four ways compared:
1. **A server holding the secret and exposing only operations.** It is the strongest: redaction is entirely under
   its control. It is also the costliest to build.
2. **A wrapper, `secret run NAME -- CMD`.** It puts the value in the child's environment only. A PreToolUse hook
   admits only known forms of it, and a PostToolUse hook replaces the value and its encodings in the output. That
   replacement is best-effort: a transformed value escapes it.
3. **The host's credential mask.** It is configuration only and the strongest where it applies (HTTP APIs).
4. **A password manager's CLI.** It works like (2) with the store outside the code, but needs a signed-in session.

**The delegate's recommendation, to decide:**
- Build (2) as a plugin's `bin/` command, outside `bundle.py`, backed by the keychain or a password manager.
- Add the two hooks.
- Add (3) for the HTTP APIs it covers.
- Move to (1) only when code nobody reviewed runs with the secret.

Residual risks: any command allowed the value can send it to an allowed host or a file; redaction is a pattern;
telemetry keeps the original output.

**Which of this repository's functions should be tools:** none. Its commands are gates and reports, run rarely and
printing much; as a CLI each costs nothing until called, which is the rule "the terminal before MCP". The marginal
candidates (`lookup`, `id`, `privacy --paths`, `prefs`, `brief`) gain too little from typed parameters to pay a tool
name every session.
