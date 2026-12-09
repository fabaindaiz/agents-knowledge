# Changes waiting for the next release

One file per change to the release, written by the branch that makes it, so that parallel branches never edit
the same lines of the changelog. `release.py build` shows them under `## [Unreleased]` in the shipped
`.agents/CHANGELOG.md`; `release.py release X.Y.Z` compiles them, with any entry written by hand under
`[Unreleased]` in `../bundle/CHANGELOG.md`, into its `## [X.Y.Z] - DATE` section and removes them. This folder
never ships.

A fragment:

- is named `<record id or slug>.md`, lowercase letters, digits, dots and hyphens: the id of the decision or
  roadmap item it carries out, or a slug of the change;
- has a first line naming its section in Keep a Changelog: `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` or
  `Security` (a leading `### ` is allowed);
- has the entry after it, saying what a reader does differently, not what was edited; its lines become one bullet.

```text
Added

`bundle.py example` lists what an example needs, citing the decision that asked for it.
```

A malformed fragment fails the build and the cut, naming the file.
