# Blocks

Every restriction the agent meets in this repository, on this owner's machines: what it stops, where it is set,
whether it is **intended** (the rule made impossible on purpose) or **accidental** (it also stops the action when
the owner asks for it), the rule it stands for, and the enforcer that would hold that rule if the block were lifted
(`d-5ed7e8-d900ae`, from the carrier proposal `p-42cb8476f9`). A carrier keeps its own as `docs/blocks.md`.

The main mode is the sandbox off and a guard hook on every Bash command; the sandbox on is the offered alternative
(`d-5ed7e8-380772`). The decisions still open in the review (`meta/reviews/2026-12-04-what-to-block-and-allow.md`)
fill the rows marked *open*.

| Action | Restriction, and where it is set | Kind | Rule it stands for | Enforcer if lifted | Installs it |
|---|---|---|---|---|---|
| A push to `main` | deny `Bash(git push * main)` and four forms, the owner's user settings | intended | the owner pushes `main` (`d-5ed7e8-0ccf86`) | open: the guard hook, which reads every form (decision 4) | owner |
| A forced push | ask on `--force`, `-f`, `--force-with-lease` and `+refspec`, the owner's user settings | intended | history is never rewritten without the owner | the remote's branch protection, where the plan allows it | owner |
| Any other push | allowed, the owner's user settings | intended | a branch push the owner asked for is the agent's (`d-5ed7e8-7ac86e`) | the pre-push hook (privacy, trailers) | — |
| A read of an SSH key, a container or cloud credential, a `.env` file | deny `Read(...)`, the owner's user settings | intended | secrets are never read | open: the guard hook for indirect reads (decision 3) | owner |
| An edit of a `.env` file | deny `Edit(...)`, the owner's user settings | intended | secrets are never written by the agent | — | owner |
| An edit of `.agents/SHA256SUMS` | deny, `.claude/settings.json` | intended | the release is generated | `release.py build --check` at the commit | — |
| An edit of a guard (`.claude/hooks/**`, `.claude/settings.json`, `.githooks/**`) | ask, `.claude/settings.json` | intended | a guard changes only with the owner (`d-5ed7e8-27df4f`) | open (decision 5) | owner |
| A network command | `curl *` allowed, `.claude/settings.local.json` | open (decision 6) | open | open | owner |
| A commit or push that leaks or credits an assistant | refused, `.claude/hooks/privacy_guard.py` and `.githooks/` | intended | privacy first; the owner is the sole author | CI runs the same check | — |
| A question without its options shaped | refused, `.claude/hooks/question_guard.py` | intended | principle 15 | — | — |
| More than three delegates at once | counted at the close, `bundle.py close` | intended | `[delegates] at_once` in `carrier.toml` | open: `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (decision 9) | owner |
