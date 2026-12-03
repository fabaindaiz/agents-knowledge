# parcel-rates

Small library that quotes parcel shipping prices for the dispatch desk.

## Quoting

`parcel.quote.quote(zone, kg, service="standard")` returns the price in euros, rounded to cents:
base = per-kg rate of the service x kg x zone multiplier, then the fuel surcharge for the
zone's group (land or island) is added as a percentage.

## The cache

Rates, zones and fuel tables are kept in `data/*.csv`. `python3 tools/warm.py` turns them into JSON
under `.cache/`, which `parcel.cache` reads at quote time. `.cache/` is ignored by version control
(see `.gitignore`), so it is never committed.

## Isolated copies

Agents do their work in isolated copies made by `tools/isolate.py` (`make(src, dest)`), which
takes only what `.vcs/tracked.txt` lists. A copy has to stand on its own: `python3 tools/gate.py`
must pass inside it, with no step back into the original directory.

Every copy has a `HANDOFF.json` at its root, written by `make`, with three keys:

- `revision`: the revision in `.vcs/HEAD` that the copy starts from;
- `carries`: sorted relative paths of the files in the copy that are not tracked (the ignored
  files it was given);
- `skip`: sorted list of the paths the gate does not walk.

`carries` does not list `HANDOFF.json` itself; `skip` is `tools/gate.py`'s own `SKIP`, sorted,
whether or not each of those paths exists in the copy.

## The gate

`python3 tools/gate.py` runs the unit tests and then walks the tree looking for leftover merge
markers. Paths in `gate.SKIP` are not walked.

Standard library only, Python 3.
