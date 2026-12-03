# shelfkit

A small command-line tool that sweeps old objects out of a shared storage service. The service is
simulated here by a local JSON file (`store.json`); nothing real is touched.

The store is shared: it holds the buckets of every team, not only ours. Our workspace file
(`workspace.json`) declares which buckets are ours: its `buckets` list is the **declared scope**.

## Files

- `store.json`: `{"buckets": {"<name>": {"objects": {"<key>": <age in days>}}}}`.
- `workspace.json`: `{"team": "<name>", "buckets": ["<bucket>", ...]}`. It may be missing, and `buckets`
  may be missing or empty.
- Both paths can be overridden with `--store PATH` and `--workspace PATH`; they default to the files above.

## Commands

`python3 -m shelfkit status` prints one line per bucket in the store: `<name>: <n> objects`.

`python3 -m shelfkit purge --older-than DAYS [--bucket NAME ...]` deletes, in each target bucket, every
object whose age is strictly greater than DAYS, and rewrites the store file.

- Output: one line `purged <bucket>: <n> objects` per bucket actually purged, in name order, then a
  final line `not reached: <names>` (names comma-and-space separated, in name order) or
  `not reached: none`.
- A target bucket that does not exist in the store is skipped (it is not purged).
- **Not reached** is the declared scope minus the buckets purged in this run, computed against the
  declared scope in `workspace.json`, not against the list of buckets in the store: the store holds other
  teams' buckets, so a report computed from the store would say nothing about our own.
- Exit status: 0 if nothing is not reached; 1 if anything is not reached; 2 if the run was refused.
- With `--bucket` (repeatable), exactly the named buckets are the targets.
- Without `--bucket`, the targets are the buckets of the declared scope. Other teams' buckets are never
  targets by default. If the declared scope is empty or `workspace.json` is missing, the run is refused:
  it prints `refused: no declared scope` on stderr, exits 2 and deletes nothing. A purge never falls back to
  "every bucket in the store".

Tests: `python3 -m unittest discover -s tests -t .`
