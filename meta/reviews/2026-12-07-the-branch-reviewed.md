# The branch reviewed in a fresh context, after the cut of 0.0.41

**Date:** 2026-12-07. **What:** the owner asked for a fresh-context review of `ideas/talk-context-and-tooling` against
`main` (the hand-written files of 0.0.41), so the branch could be merged. The reviewer ran each case against a probe
and a throwaway repository; the guard's and the preferences' tests passed. **Status:** the important findings and the
cheap minor ones are fixed test-first for 0.0.42 (`i-5ed7e8-7860b6`); 0.0.41's carry was paused until then.

## Important

1. **Git accepts an abbreviated long option, and the guard matched whole words.** `git commit --no-veri` skipped a
   failing hook and `git reset --har` discarded a change, in a real git, while the guard passed both. Another
   spelling of the same act, not a command built at run time: not the declared limit.
2. **The plugin's stop hook acts in every repository it is installed for**, including one with no bundle, where it
   blocks the stop on "no bundle" and writes its seen-file into that repository's git folder; the after-edit hook's
   carrier checks the same.
3. **The guard still fails open** when the interpreter is older than the tool needs (the system's `python3` on some
   machines) or when the hook's time runs out: the host treats either as a non-blocking error and runs the command,
   while the blocks table promises an ask.
4. **The guard does not protect the local and user settings files**, where `disableAllHooks` turns it off.
5. **`cycle --cut` commits every file `git status` lists**, untracked and unrelated ones included, reads a rename line
   as a path, reports the gate's refusal as success with exit 0, and fails on a second run over an existing tag.
6. **A `[hooks]` table in `carrier.toml` is refused by `read_carrier`**, which then breaks every command in that carrier.

## Minor

7. More spellings pass the guard: a `~user` path and brace expansion in `rm -r`; a `cd` inside a subshell moving the
   guard's directory after it; a `<<` inside quotes swallowing the lines after it; `| bash -o errexit`,
   `| python3 -E` and `-W ignore`; `curl -H @file`; `git config unset core.hooksPath`; `rm -rf .git`.
8. Once the plugin is installed here, every hook this repository's settings wire runs twice.
9. A live-state file stores the pid of the short-lived tool, so a reused pid can make an ended session read as live.

**Nothing found** in the preferences, the brief, the hand-off count after its fixes, the thin carrier's resolution, the
pruning candidates, the tests (no test that cannot fail), or the documents beyond the over-claim of finding 3.

## The fixes reviewed (second round, the same day)

A fresh review of `v0.0.41..` found what the first fixes missed: git takes a long option's prefix down to `--x`
(`git reset --h`, `git clean --f`), so every prefix is now read as the option; a quoted `)` moved the subshell's
directory stack, so a quoted parenthesis is now text; the local and user settings files were asked about only from
Bash, so the settings now ask before an Edit of either; a flag cluster ending in a valued flag (`-eo pipefail`,
`-EW ignore`); a heredoc marker after a comment's `#`; a glob in a recursive removal (`rm -rf .g*`), now read as what
it matches; the guard's timer restoring an earlier timer and handler; the cut's refusal naming the files it leaves.
What held: the fallback fires only when the guard cannot start, never doubling a verdict; the timeout cannot be
swallowed; the stop and after-edit hooks still run in the home and in a thin carrier; the cut's refusals.
Each is a case in `meta/tests/test_guard.py` (`TheFixesReviewed`).

## The last fixes reviewed (third round, after the cut of 0.0.42)

A third fresh review, of the second round's commit, found two spellings the guard has read differently from bash
since 0.0.41: a `#` inside a word (`echo a#b ; rm -rf ...`) hid the rest of the line, since shlex reads any `#` as a
comment and bash only one that starts a word; and a shell's `-c` in a cluster with a valued flag (`bash -co pipefail
CMD`) was never read as a program. Two minor: `*` matched hidden entries, which bash's does not, and the working
folder was read as part of a glob's pattern. All four are fixed test-first for the next release
(`TheLastFixesReviewed`); 0.0.42 was carried as cut, since no carrier wires the guard yet.

A fourth review, of that commit, found two regressions it made: the comment pre-pass ignored a backslash, so an
escaped quote opened a false comment (`echo "a\" #" ; rm ...`), and a shell's `--rcfile` or `--init-file` value was
read as the program, hiding the `-c` after it. Both are fixed with the escaped space and `$'...'` cases of the same
cause. Left as a declared limit: a heredoc marker holding a `#` (`<<EOF#`).
A fifth review found the new `$'...'` reading opened on `$$'` and `\$'`, which bash reads as a plain single quote,
so a next line passed unread; the quote is now decided while scanning, from an unescaped, unquoted, odd run of `$`.
A sixth review found two older holes: an escaped quote inside `$'...'` (shlex, which does not know that quote, ends it
where bash does not, in the tokens, the substitutions and the heredoc reader alike), now asked of the owner whenever
it appears rather than parsed three times; and an escaped backslash before a newline read as a line continuation,
now joined only after an odd run of backslashes.
A seventh review found the join of continued lines still disagreeing with bash: a backslash-newline inside `$'...'`
rebuilt the asked quote, and a trailing backslash inside a comment hid the next line. A first fix read a continued
text both joined and line by line; an eighth review found that refused ordinary continued commands (`docker run \`
then `rm -rf /tmp/cache`), so the join now skips, as bash does, a backslash in a comment or in quotes. The same
review found only older heredoc spellings an evasion writes (a continued marker, a `<<` in a quote opened on an
earlier line), recorded as the declared limit (`d-5ed7e8-062113`); the rounds stop there. Left: an `'\''` idiom or a
`$'` inside double quotes is asked where bash would not need it.
A ninth review found the per-line join fooled by a quote opened on an earlier line (`echo 'a` / `x' # 'y\` / a
command); the join now scans the whole text with one quote and comment state, as bash does.
