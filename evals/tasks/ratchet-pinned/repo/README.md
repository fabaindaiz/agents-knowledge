# shop

Small order-handling library used by our back office scripts.

## Layout

- `src/shop/`: the library
- `vendor/tinylint.py`: the linter we use, copied in from upstream; its `__version__` is the one in the file
- `tools/lint.py`: the lint check CI runs on every push: `python3 tools/lint.py`
- `tests/`: `python3 -m unittest discover -s tests -t .`

## Lint rules and the `no-print` rule

`tools/lint.py` exits 0 when clean and nonzero otherwise. Right now it only enforces `no-tabs`.
We are adding `no-print` (no `print(...)` calls in library code under `src/`).

The library already has a pile of old `print` calls that we cannot clean up this sprint, and this
change must not rewrite them. What we need:

1. `no-print` is enforced on all of `src/`, every file, and the check passes on the tree as it is today.
2. Any print call beyond the ones that exist today fails the check, wherever it is: in a file that
   already has prints, in a new file, and even if its text is identical to an old one.
3. The tolerated old prints are recorded in the check itself. When someone removes some, the check
   must fail until the record is lowered in the same change, so freed room cannot be used up by new prints.
   The record only ever goes down.
4. Counts differ between tinylint versions (1.5 changes what counts as a call). The check must refuse
   to run, exiting nonzero with a message naming both versions, when the vendored tinylint is not
   the version the record was counted with. Upgrading tinylint is a deliberate change.
5. `no-tabs` keeps applying to everything. Standard library only, no new dependencies.
