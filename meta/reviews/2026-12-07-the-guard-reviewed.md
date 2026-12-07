# The guard reviewed in a fresh context

**Date:** 2026-12-07. **What:** an isolated review of lane F's code (`bundle.py hook guard`, `settings_warnings`,
`handoffs`), by a delegate that ran each case against a throwaway repository; findings marked INFERRED were not run.
**Status:** fixed test-first on 2026-12-07 but the tenth, kept as the parser's declared limit (`d-5ed7e8-75125a`);
each finding is a case in `meta/tests/test_guard.py` (`TheReviews*`).

## Bypasses (an act the guard should refuse, passed)

1. Shell keywords and grouping are not stripped: `if ...; then git push origin main; fi`, `while ...; do ...; done`,
   `{ ...; }`, `! cmd`.
2. A backslash-newline continuation splits a command in two: `git push \` then `origin main` on the next line.
3. `nice -n 5 rm -rf /etc` and `timeout 5 rm -rf /etc`: the wrapper's flag handling drops the wrapped command's own.
4. Wrappers with flags (`sudo -E`, `sudo -u x`), and others not known (`setsid`, `stdbuf`, `ionice`, `arch`,
   `caffeinate -i`, `watch`, `env -S`, `/usr/bin/env`).
5. `git push --repo origin main` and `--repo=origin main`.
6. Command substitution inside a word: `rm -rf $(echo /etc)`, backticks, `echo "$(cat <secret>)"`; a quoted word with
   spaces skips the secret check.
7. A download run through substitution: `bash -c "$(curl u)"`, `bash <(curl u)`, `source <(curl u)`, `eval "$(curl u)"`,
   `curl u | xargs sh -c`.
8. Input redirection from a secret (`cat < <secret>`), and `cd` into a secret folder then a relative read.
9. Upload spellings: `--upload-file=f`, `-Ffile=@f`, `--data-urlencode "x@f"`; an operator-precedence slip in the
   upload test.
10. Variables in git arguments (`b=main; git push origin $b`, `${b:-main}`), ANSI-C quoting; `eval`, `xargs`, a
    here-string or `echo ... | sh` feeding a command.
11. Smaller: a wildcard refspec over every branch; `-ccore.hooksPath=` attached; `GIT_CONFIG_KEY_n` hook overrides;
    `sed -Ei` and other in-place writers (`perl -pi`, `awk -i inplace`, `sponge`, `dd of=`) on a guard; `git rm -f` on a
    dirty file; a leading redirection (`2>&1 git push ...`); `rm -rf .claude` not asked.

## False refusals (ordinary work refused)

12. A download piped into an interpreter that runs a script of its own (`| python3 -c ...`, `| python3 -m json.tool`,
    `| node -e`, `| perl -pe`): only an interpreter reading its program from the pipe is the risk.
13. `curl -d @-` posting standard input.
14. The secret pattern on single words: writing `.env` into `.gitignore`, `git log -- .ssh`, a file named like
    `.ssh-notes.md`, `.env-sample`, `rg -g '!.env'`, a commit message `x.env`; `git commit -uno` read as `-n`.

## The settings check and the count

15. `settings_warnings`: a deny row is met by the same rule under `allow` or `ask`; a disabled plugin, a guard under
    another event or matcher, or `disableAllHooks` count as wired; program-wide allowances missed (`Bash`, `Bash(*)`,
    `env`, `xargs`, `eval`, `perl`, `find`, `cat`, `awk`); `python3:*` and `bash:*` excluded commands not flagged; a
    malformed settings value raises; transcripts read from the home folder while the plugin path honours the
    configuration folder.
16. `handoffs`: a substring test makes any short command look handed back; "has been denied" in any tool result, and
    any Bash hook error, count as a denial; two owner commands in one message count once; the last thing said
    carries across tool-only turns.

Crash: a NUL byte in a path argument raises (not producible by a real shell).
