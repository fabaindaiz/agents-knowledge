# Sources for six topics: documentation, talk-slides, delegated-implementers, debug-instrumentation, environment, implementation

Research for the owner's decision of 2026-12-09 that the topic documents be researched and referenced in 0.0.45; by
a read-only research delegate (`s-5ed7e8-4deb5e`), about 8 minutes of tool time and 75k tokens. "Read" means the
page was fetched and the cited point found; ASSUMPTION marks what was not read.

## Answer

Only `talk-slides` can be sourced almost fully, from sources a carrier's own guide already cited. `documentation`,
`environment` and `implementation` are partly sourced by third parties. `delegated-implementers` and
`debug-instrumentation` are mostly carriers' practice, which their text already says. **One rule is in tension with
its source:** `delegated-implementers` rule 3, "a delegate does not delegate", states as fact what the host offers as
a setting (nested subagents, with a depth that can turn them off): it is this method's policy, to be worded so.

## Per topic

**documentation.** Name the readers and their decisions: partly sourced (Diátaxis organises documentation by reader
need). Every claim carries where it is checked: partly sourced (Write the Docs, "Docs as code": documentation
reviewed and tested like code). Every example executed by a test: sourced (Python's `doctest`). Entry points and
critical places, no value the code states, the drift steps, a quoted number reproducible, the newcomer test, the
meaning fingerprint: carriers' practice. The explainer-page rules: sourced through `talk-slides`.

**talk-slides.** The title is a claim and the body evidence before bullets: sourced (Alley, the assertion-evidence
approach). Few words and titles of at most two lines: partly sourced (Alley, *The Craft of Scientific
Presentations*, quoted by a carrier's guide, not read here). Open with the problem, one central idea, prepared cuts:
cited by a carrier's guide from Peyton Jones, "How to give a great research talk" (ASSUMPTION: the quotes were not
found on the fetched page). Close on the contribution, not a thank-you slide: Winston, "How to Speak", MIT
OpenCourseWare (headings read, content ASSUMPTION). Notes as script, time as budget, numbers traced, rendering at
projection size, backups, one motif, the night-before checklist: carriers' practice.

**delegated-implementers.** Standing rules and a brief naming objective, output, tools and boundaries: sourced
(Anthropic, "How we built our multi-agent research system": vague tasks led to duplicated work and gaps). One tree
per delegate: the host's worktree isolation exists (its sub-agent documentation), not that it is required. Never the
stash where worktrees share one: sourced by inference (git-worktree documentation: refs are shared across worktrees
but for a listed few, and the stash is not among them). Watching cost: the same Anthropic post (multi-agent systems
spend several times a chat's tokens). Rule 3: in tension, as above. The rest: carriers' practice.

**debug-instrumentation.** Measure the release build: sourced (Android Developers, Macrobenchmark overview: benchmark
a non-debuggable build close to release). Detail logging switched at run time: the platform's run-time check exists
(`Log.isLoggable`); the rest ASSUMPTION. All other rules: carriers' practice; Zeller's *Why Programs Fail* and Agans's
*Debugging* are the natural sources, not read.

**environment.** A verdict depends on where it was produced: sourced (reproducible-builds.org, "Definition"; Bazel,
"Hermeticity": same inputs, same output, isolated from the host; source identity tied to a commit). Run the gate on
every intermediate tree: partly sourced (Fowler, "Continuous Integration": a self-testing build, headings read). The
Twelve-Factor App's config and dev/prod parity support the mechanism paragraph only. Formatting, generated churn,
anchored scripted edits, the gate's own limits: carriers' practice.

**implementation.** A double given the real dependency's refusals: sourced (Fowler, "The Practical Test Pyramid":
contract tests keep a double honest). Plant the defect and watch the check turn red, and a guard deletable with no
red test: sourced (Petrovic and Ivankovic, "State of Mutation Testing at Google"). Two versions at once: sourced
(Fowler, "Parallel Change": expand, migrate, contract). Write the check first: Beck, *Test-Driven Development: By
Example* (ASSUMPTION, not read). The enforcement ladder, the second path, the superset, bulk tools one run at a time,
the report of checks: the home's and carriers' practice.

## Not read, to verify before citing

Mayer, Reynolds, Duarte, Tufte, Zeller, Agans, Beck, Humble and Farley, OpenTelemetry's primer (fetched, the key
sentence not found), Google's developer documentation style guide, the Peyton Jones and Alley quotes, Winston's
content beyond its headings.
