# Blocks

Every restriction the agent meets in this repository, on this owner's machines: what it stops, where it is set,
whether it is **intended** (the rule made impossible on purpose) or **accidental** (it also stops the action when
the owner asks for it), the rule it stands for, and the enforcer that would hold that rule if the block were lifted
(`d-5ed7e8-d900ae`, from the carrier proposal `p-42cb8476f9`). A carrier keeps its own as `docs/blocks.md`.

The main mode is the sandbox off and a guard hook on every Bash command; the sandbox on is the offered alternative
(`d-5ed7e8-380772`). The rows follow the review `meta/reviews/2026-12-04-what-to-block-and-allow.md`; a row whose enforcer is pending
says so until it is built and seen to hold. The guard hook (`bundle.py hook guard`) is wired in
`.claude/settings.json` and in the `ag-core` plugin; its other refusals are covered by `meta/tests/test_guard.py`,
and were replayed over the repository's recorded Bash commands before it was wired (the plan's F1 row).

| Action | Restriction, and where it is set | Kind | Rule it stands for | Enforcer if lifted | Installs it |
|---|---|---|---|---|---|
| A forced push to `main`, or a `--mirror` | the guard hook asks (`d-5ed7e8-2a5a73`); refuses any push to `main` on a machine with `push_main = "owner"` | intended | the agent pushes `main` plainly; rewriting it is the owner's (`d-5ed7e8-2a5a73`, superseding `d-5ed7e8-0ccf86`) | the guard hook, in any form it parses (`d-5ed7e8-5cedf9`); the `pre-push` hook checks privacy and attribution on every push | owner |
| A forced push | ask on `--force`, `-f`, `--force-with-lease` and `+refspec`, the owner's user settings | intended | history is never rewritten without the owner | the remote's branch protection, where the plan allows it | owner |
| Any other push | allowed, the owner's user settings | intended | a branch push the owner asked for is the agent's (`d-5ed7e8-7ac86e`) | the pre-push hook (privacy, trailers) | — |
| A read of an SSH key, a container or cloud credential, a `.env` file | deny `Read(...)`, the owner's user settings **Held** by the guard, wired 2026-12-07; its cases in `meta/tests/test_guard.py`. | intended | secrets are never read | the guard hook refuses any command naming a secret path; the sandbox profile's `denyRead` (`d-5ed7e8-ed03e4`). Inside a heredoc given to an interpreter, the name must be used as a path, not merely held as text: narrowed 2026-12-29, after four refusals of heredocs writing a test fixture or a line of prose that held the name. Residual: a script that builds the path itself, in the main mode | owner |
| An edit of a `.env` file | deny `Edit(...)`, the owner's user settings | intended | secrets are never written by the agent | — | owner |
| An edit of `.agents/SHA256SUMS` | deny, `.claude/settings.json` | intended | the release is generated | `release.py build --check` at the commit | — |
| An edit of a guard (`.claude/hooks/**`, `.claude/settings.json`); for `.githooks/**` only a change that is not a plain addition (`d-5ed7e8-c525eb`) | ask, `.claude/settings.json`; the guard hook asks on a Bash write too **Held** by the guard, wired 2026-12-07; its cases in `meta/tests/test_guard.py`. | intended | a guard changes only with the owner (`d-5ed7e8-27df4f`) | to become a deny with a draft the owner applies (`d-5ed7e8-c343b6`, parked `i-5ed7e8-2991ac`) | owner |
| An upload from the disk, or a download piped to a shell | refused by the guard hook **Held** by the guard, wired 2026-12-07; its cases in `meta/tests/test_guard.py`. | intended | no outbound channel for a secret (`d-5ed7e8-d58e6a`) | the sandbox profile's `allowedDomains` | — |
| Any other `curl` | the host's `auto` classifier; the broad allowance removed 2026-12-06 | intended | `d-5ed7e8-d58e6a` | — | — |
| A commit or push that leaks or credits an assistant | refused, `.claude/hooks/privacy_guard.py` and `.githooks/` | intended | privacy first; the owner is the sole author | CI runs the same check | — |
| A question without its options shaped | refused, `.claude/hooks/question_guard.py` | intended | principle 15 | — | — |
| More than three delegates at once | `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` in `.claude/settings.json`; **held**, seen 2026-12-07: the fourth of four delegates launched together was refused by the host | intended | `[delegates] at_once` in `carrier.toml`; cost (`d-5ed7e8-7e7d0b`) | the close's count | owner |
| Skipping git hooks (`--no-verify`, a `core.hooksPath` override) | refused by the guard hook **Held** by the guard, wired 2026-12-07; its cases in `meta/tests/test_guard.py`. | intended | the gate always runs (`d-5ed7e8-5cedf9`) | CI runs the same checks | — |
| Discarding uncommitted work (`reset --hard`, `checkout -- .`, `clean -f`, `restore`) | **refused** while any affected content is in no object git holds; **asked** when git holds every one of them, since `git cat-file` brings those back (narrowed 2026-12-29 by the owner, after nine refusals of work that was recoverable). **Held** by the guard, wired 2026-12-07; its cases in `meta/tests/test_guard.py`. | intended | uncommitted work is the one loss git cannot undo (`d-5ed7e8-5cedf9`) | — | — |
| A recursive removal outside the repository | **passes** inside the host's scratch folders for this repository's sessions, in either shape it has used; **refused** over the root, the home folder itself, anything holding the repository, or a folder of the system; **asked** anywhere else (narrowed 2026-12-29 by the owner, after thirteen refusals of folders the agent had just made). **Held** by the guard, wired 2026-12-07; its cases in `meta/tests/test_guard.py`. | intended | `d-5ed7e8-5cedf9` | — | — |
| The bypass mode | disabled, `permissions.disableBypassPermissionsMode: "disable"`, the owner's user settings (`d-5ed7e8-6432b7`); `check-local` warns if it returns (`d-5ed7e8-88af7c`) | intended | it skips every prompt, the guards' included | — | owner |

**The guard's declared limit** (`d-5ed7e8-75125a`): a command built while it runs (a value assembled across words,
`eval` of a built string, `xargs` fed from a file, a script that writes its own command) passes the guard; the
sandbox mode (b) is the boundary against it. Its case is kept passing in `meta/tests/test_guard.py`, so a change
that starts refusing it says this paragraph is out of date. A command the guard cannot read is asked of the owner
(`d-5ed7e8-ca4f26`).
