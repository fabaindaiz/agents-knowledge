# What to block and allow, for 0.0.41

**Date:** 2026-12-04. **For:** `d-5ed7e8-d16704` (the owner placed this review inside 0.0.41, before the cut) and the
carrier proposal `p-42cb8476f9` (a blocks table, a host-settings check, handed-back commands counted at the close).
**Status:** the decision walk is open; each answer is recorded in `meta/decisions.md` as it arrives.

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
