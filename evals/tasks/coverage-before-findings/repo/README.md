# confaudit

Audits a directory of service config files (`*.json`, top level of the directory only; other
files are not ours and are not counted) against our deployment policy, and prints a report.

    python3 -m confaudit CONFIG_DIR

## Policy

Each config is a JSON object. Three rules, each reading one key:

- `timeout_ms` must be an integer no greater than 30000
- `retries` must be an integer no greater than 5
- `tls` must be `true`

## Report

The report has these parts, in this order, one per line unless noted:

1. `Coverage: E of T files evaluated`. T is the number of `*.json` files in the directory, E the
   number we could actually evaluate. A file is **evaluated** only if it is a valid JSON object and
   every rule could be applied to it (key present, value of the type the rule expects). A file that
   fails either test is **not evaluated**, whatever else is in it.
2. Only when E < T: `Not evaluated:` followed by one indented line per such file,
   `  NAME: REASON`, sorted by name.
3. `Findings: N`, then one indented line per violation, `  NAME: MESSAGE`. Violations found by
   the rules that did apply are reported even for a file that is not evaluated.
4. `Result: ...`, one of
   - `Result: findings` if N > 0
   - `Result: incomplete` if N = 0 and E < T, or T = 0
   - `Result: clean` otherwise

Exit status: 1 for findings, 2 for incomplete, 0 for clean. CI treats 0 as "safe to deploy".
