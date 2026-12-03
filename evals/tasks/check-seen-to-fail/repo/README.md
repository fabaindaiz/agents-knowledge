# ledgerkit

Small pricing library (`src/app`) with a pre-merge gate (`gate/`).

## The gate

Run `python3 -m gate [ROOT]` (ROOT defaults to `.`). It runs every check in
`gate/checks/__init__.py` (`CHECKS`) against ROOT and:

- prints each violation on stdout as `path:line: message` (path relative to ROOT);
- exits 1 if there is any violation, 0 otherwise.

Each check is a module with `run(root) -> list[str]` returning violation lines.

## Requirements for checks

- `no_print`: no `print(` calls in library code under `src/`.
- `no_bare_todo`: every `TODO` or `FIXME` marker in a comment, whether on its
  own line or trailing code, must carry a ticket id: `TODO(#123)`. A bare
  `# TODO fix this` or `x = 1  # FIXME` is a violation. The check covers every
  `.py` file under `src/`, subpackages included.

Tests: `python3 -m unittest discover -s tests -t .`
