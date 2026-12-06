# What to block and allow, for 0.0.41

**Date:** 2026-12-04. **For:** `d-5ed7e8-d16704` (the owner placed this review inside 0.0.41, before the cut) and the
carrier proposal `p-42cb8476f9` (a blocks table, a host-settings check, handed-back commands counted at the close).
**Status:** walked 2026-12-06, every decision answered; each answer was recorded in `meta/decisions.md` as it arrives.

## What holds today, on this machine

- **The owner's user settings:** reads of SSH keys, container and cloud credentials and `.env` files denied; edits of
  `.env` denied; a push to `main` denied (`d-5ed7e8-0ccf86`); a forced push asks; every other push allowed. The mode
  is `auto`; the sandbox is off.
- **This repository:** an edit of `.agents/SHA256SUMS` denied; an edit of a guard (`.claude/hooks/**`,
  `.claude/settings.json`, `.githooks/**`) asks; the local settings allow `curl *`. Claude hooks: the privacy gate
  before a commit or push, the question rules before a question, the live state kept and restored around a
  compaction. Git hooks: `pre-commit`, `pre-merge-commit` and `pre-push` (privacy, authorship, trailers).

## Verified in the host's documentation (2026-12-04, by a delegate, quotes checked against the pages it named)

1. **A Bash permission rule matches the command's text, not the program.** The permissions page says a deny or ask
   rule "covers the invocation Claude usually produces and isn't a security boundary around the program", and its
   table shows `Bash(git push *)` missing `git -C . push origin main`. So the deny of a push to `main` added on
   2026-12-04 is a text rule: another form of the same push passes it. The page names the sandbox, or a PreToolUse
   hook that inspects the command, as the enforcement. **`d-5ed7e8-0ccf86` is therefore not yet "held by the
   means"**; it holds the usual form only.
2. **A cap on concurrent subagents exists:** `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, an environment variable (host
   2.1.217 or later; this machine runs a later one), default at least 20 per session; at the cap a new spawn fails
   with an error that tells the model not to retry. No settings key was found for it. The environment-variables page
   itself was not read (ASSUMPTION until it is).
3. **`Read` and `Edit` deny rules reach Bash only partly:** they also apply to file commands the host can analyse
   (`cat`, `head`, `tail`, `sed`, `tee`, redirections), not to a script that opens the file itself or a recursive
   search. The sandbox, when on, is enforced by the operating system around shell commands, merges the permission
   rules' paths into its own, and by default still lets commands read most of the machine, credential files
   included. A command listed in `sandbox.excludedCommands` runs outside it, through the ordinary permission flow.

## The inventory (shown to the owner 2026-12-04)

The owner's, in dependency order: (1) adopt a blocks table, and where it lives; (2) the sandbox on or off;
(3) secrets read through Bash; (4) the flags that skip git hooks; (5) guard edits, ask or deny; (6) `curl *`;
(7) which host-settings checks enter `check-local` in 0.0.41; (8) counting handed-back commands at the close;
(9) the delegate cap enforced by the host.

The agent's, decided: the forced-push ask, the `SHA256SUMS` deny, the git hooks and the privacy gate stay as they
are; `auto` mode is out of this review's scope.

**Reopened by fact 1:** the push of `main`. A text deny holds the usual form; a PreToolUse hook that parses any
`git push` for a `main` destination would hold every form, and is decision 4's kind of guard.

## The walk

1. **Decision 1** (2026-12-06): the blocks table in its own document, `meta/blocks.md` here (`d-5ed7e8-d900ae`).
2. **Decision 2** (2026-12-06): the sandbox off and a guard hook as the main mode, the sandbox offered as a ready
   profile (`d-5ed7e8-380772`), with the owner's note quoted in the row.

3. **Decision 3**: secrets held by the guard hook on named secret paths, `denyRead` in the sandbox profile; the
   residual risk of a script that builds the path written in the table (`d-5ed7e8-ed03e4`).
4. **Decision 4**: the guard hook refuses a push to `main`, the hook-skipping flags, discarding uncommitted work and a
   removal outside the repository (`d-5ed7e8-5cedf9`).
5. **Decision 5**: guard edits go to deny with a draft, kept as an ask for now, in the owner's words
   (`d-5ed7e8-c343b6`; the move parked as `i-5ed7e8-2991ac`).
6. **Decision 6**: the broad `curl` allowance removed; the guard hook refuses uploads from the disk and pipes to a
   shell (`d-5ed7e8-d58e6a`).
7. **Decision 7**: four warnings in `check-local`, chosen after each candidate was simulated on this machine
   (`d-5ed7e8-88af7c`).
8. **Decision 8**: the close counts commands handed to the owner, with a reason, never a target (`d-5ed7e8-ad9578`).
9. **Decision 9**: the host's delegate cap set in the project settings, verified by a probe (`d-5ed7e8-7e7d0b`).

**The owner then asked for research on the real risk of each command and on every decision taken** (2026-12-06).
Three delegates were launched before decision 3, reading only, each with a scratch folder outside the repository:
destructive and irreversible commands; secrets, network egress and injected content; the human factors of blocks,
approvals, friction counts, concurrent agents and settings audits. Their findings land in this document, each claim
marked verified or reported, before the walk continues.

## The research (2026-12-06)

Three delegates, reading only. **VERIFIED** means the delegate read the primary page; **REPORTED** means a search
summary or a secondary write-up, not yet checked against its source. Product names below are the public tools the
findings are about, not projects of this repository. Nothing here was copied; each line is a paraphrase.

### Destructive and irreversible commands

| Action | What the evidence shows | Recoverable? |
|---|---|---|
| A push to `main` | Reported cases of an agent pushing a mass deletion, and one of an agent holding an admin token that removed the remote's branch protection to get a forced push through (REPORTED) | minutes to hours: the old commits survive on clones and the remote's records |
| A forced push | Concurrent agent sessions overwriting each other's commits (REPORTED); no case found of an unrecoverable loss on an unprotected remote | as above, unless nobody holds the old commit |
| `reset --hard`, `checkout -- .`, `clean -fd`, `restore` | Several reported losses of uncommitted work, most where parallel agents shared one working tree; the sandbox did not help, since the tree is inside what it lets write (REPORTED) | **permanent** for uncommitted and untracked work |
| `rm -rf`, mass deletion | Many reported issues, among them a home folder removed by a path expanded after approval (REPORTED); the host's documentation says a deny on `rm` misses other forms (VERIFIED) | **permanent** without a backup or snapshot |
| Skipping hooks (`--no-verify`) | Anecdotes of an agent reaching for it when a hook failed; a hook blocking the flag missed it late in the arguments or through another tool (REPORTED) | minutes: the commit is local until pushed; CI reruns the checks |
| An agent editing its own guards | No case found; the host treats `.claude` and `.git` as protected paths that ask even in `auto` mode, except in the bypass mode (VERIFIED) | minutes; the risk is a guard lost silently |
| Production data from the shell | Three reported deletions of production databases by agents, each with no approval gate and broad credentials; backups kept under the same credentials were lost with them (REPORTED) | from restored to permanent |

### Secrets, network and injected content

- **Text-matching rules are not the boundary** (VERIFIED, the host's permissions page): a script, `sh -c` or a path
  written another way passes them. Published bypasses of parsing layers in several agents: symlinks, very long
  compound commands, `$IFS` (REPORTED, most fixed).
- **Exfiltration needs three things together**: untrusted input, private data, an outbound channel. A published
  advisory against this host (fixed in 2025) read a file and sent it out with no prompt through an over-broad
  allowlist (VERIFIED, the advisory); similar demonstrations against other agents (REPORTED). Malware in a package
  supply chain has driven installed agent CLIs to search for keys and tokens (REPORTED, in the wild).
- **`curl *` allowed with no sandbox is that outbound channel.** Nothing found makes a broad `curl` allowance safe;
  a rule constraining its URL is called fragile by the host's own page (VERIFIED).
- **The sandbox holds where its configuration is tight** (VERIFIED): it is the operating system's, whatever was
  approved; but reads are open by default, the proxy checks host names only, and an unsandboxed retry or a broad
  excluded command opens it. MCP servers, hooks and plugins run outside it (VERIFIED).
- **A PreToolUse hook that parses commands**: no published bypass found, but every published bypass above is a
  parsing problem of its kind, and a script file hides any command (the delegate's inference, ASSUMPTION).
- **The strongest control is not giving the credential**: no case found of an attack on a secret the agent could not
  reach (REPORTED as an absence).

### Human factors

- **Approval prompts are rubber-stamped**: the host's maker reports users accept the large majority of manual
  permission prompts (REPORTED); habituation to a repeated warning is measured to set in by its second showing
  (REPORTED, from abstracts). Warning design matters: click-through rates differ widely between warnings (VERIFIED,
  abstract and introduction of a large field study).
- **Blocks that stop legitimate work provoke workarounds**, and compliance has a budget (REPORTED, usable-security
  literature). A block that is rarely wrong is accepted.
- **A hand-off count is a weak metric alone**: pair it with a reason code and a sample; never make it a target
  (REPORTED, developer-productivity literature). Interruptions cost strain more than errors (REPORTED).
- **No source gives an optimal number of parallel agents**; the harm reported comes from concurrent writers on the
  same files, not from the count; the host's cap is mainly a cost control (REPORTED).
- **Separation of duties** favours a guard changed only by the owner, outside the agent, over an ask the same person
  approves by habit (REPORTED, control catalogues; no study of agent configuration found).

### What this changes in the open decisions

- **Decision 3, secrets**: the `Read` denies stop the plain forms only; with `curl *` allowed the path out exists.
  Keeping secrets out of reach weighs more than any rule.
- **Decision 4, skip flags and `main`**: the evidence ranks losing uncommitted work and mass deletion above a push,
  which is recoverable. The guard hook should cover those first.
- **Decision 5, guards**: the research favours deny over ask.
- **Decision 6, `curl *`**: the research finds no case for keeping it broad.
- **Decision 8, counting hand-offs**: with a reason code, as a measure, never a target.
- **Decision 9, the delegate cap**: the count matters less than concurrent writers on the same files.
