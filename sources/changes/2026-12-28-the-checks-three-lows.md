Changed
- **Three small gaps of the checks closed.** `bundle.py ids` now warns of an item of this carrier cited where no row
  of the files read defines it, now or in the history of those files (a removed item keeps its row there, so a
  shipped item taken off the roadmap is not a defect; a hand-off citing a row a refused command never wrote is).
  `red-check` recognises a test helper reached through `sys.path` as test support the parent cannot import, instead
  of judging the fix red on the wrong failure. `shell-check` follows a `for` variable that takes a quoted word with
  spaces (`for r in "a b"; do cmd $r`), the shape of a list built in a loop and expanded unquoted.
