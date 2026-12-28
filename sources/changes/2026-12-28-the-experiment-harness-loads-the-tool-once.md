### Fixed

- The experiment harness loads the shipped tool once per process. One caller executed it as a module
  several hundred times inside a single test, and the re-execution — not any fixture — was most of the
  slowest shard in the whole test suite. The sibling loader beside it had been cached all along.
