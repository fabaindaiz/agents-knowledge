### Added

- `bundle.py id` now runs the `id-beside-domain` and `exact-count` privacy rules over the text it mints an id for and
  prints what it would refuse on stderr, so a record row is reworded before the commit gate sees it. The id is still
  minted and stays alone on stdout.
