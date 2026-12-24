---
slug: "a-gates-stand-in-for-the-build-is-not-the-build"
topic: "verification"
claim: "A gate that substitutes a faster step for the real build cannot see what only the build enforces, and reports differently from it. Every budget, template rule and variant the build alone checks is unguarded between one manual build and the next, and the gate's green says nothing about them."
confidence: "measured"
phases: ["verify", "review"]
check: "break a rule only the real build enforces — exceed a size budget, misplace a tool option, break one variant — and run the gate: if it stays green, name in the gate's own output what it did not check"
about:
  - {do: "Speed up a gate by replacing the build with a lighter check", wrong_when: "rules enforced only by the build are dropped silently, so green stops meaning what it meant"}
  - {do: "Read a configuration option as covered because a tool accepted the file", wrong_when: "the option sits under a block that tool does not read, so no tool reads it and none complains"}
rests_on: "The distinction between a proxy measure and the measure it stands for"
strength: "settled"
our_evidence: "one repository: a budget failed the real build in about five changes across four sessions, and in one of them three commits landed green over a build broken for every one of six variants"
seen_in: ["mobile-app"]
boundary: "A build that genuinely cannot run in the environment, which is a different problem with a different remedy"
cues: ["lint only", "fast check", "skip build", "--dry-run", "typecheck", "pre-commit", "CI matrix", "variant", "flavor", "size budget", "bundle size", "assembleDebug", "only on main"]
---

# A gate's stand-in for the build is not the build

## Why it works

A gate is made faster by replacing its slowest step with a cheaper one that usually agrees: a type check instead of a compile, one variant instead of all, a lint instead of a package. The substitution is defensible for what the two have in common, and silent about what they do not — and what they do not share is exactly the set of rules that only the real build evaluates.

Three things make the gap hard to notice:

- The gate's green does not change meaning visibly. It looked like this before the substitution and it looks like this after, while now it covers less. Nobody is told which checks left, because nothing in the output names an absent check.
- A rule enforced only by the build goes unguarded for as long as nobody builds. Size budgets, template or manifest rules, resource processing, per-variant configuration — these accumulate violations between one manual build and the next, so the failure arrives as a batch, attributed to whoever happened to build.
- Configuration can fall between the two tools. An option placed under a block the fast tool does not read, and that the build reads from elsewhere, is read by neither: both are satisfied, nothing is enforced, and a direct run of the underlying tool is the only thing that shows it. Two green tools can add up to no coverage.

The remedy is not necessarily to run the build on every change — that may genuinely cost too much. It is to make the substitution visible: the gate says what it did not check, and the rules that only the build enforces get a scheduled real build whose failure is attributed to the range it covers, not to the person who ran it.

## When it does NOT apply

- The stand-in is a superset. Where the faster step checks everything the build does and more, the substitution is simply an improvement.
- The build cannot run at all in this environment, which is a different problem: see `unrunnable-system-moves-the-gate`. Here the build runs and the gate omits it.
- The omitted rules are checked elsewhere and that is written down — a scheduled job, a release step — so the coverage exists even though this gate does not provide it.
- Nothing is enforced only by the build, which is worth verifying rather than assuming.

## What it costs

One line of output naming what was not checked, and a decision about where the omitted rules are enforced instead. The scheduled real build costs its own runtime; the alternative is paying it in batches at unpredictable moments.

## Where it came from

One repository. A per-component size budget failed the real build in about five changes across four sessions — each time a batch, because the budget was only ever evaluated when someone built. In one of those sessions three commits landed green while the build was broken for every one of six variants, since the gate built none of them. Separately, a type-checking option had been placed under a configuration block the checking tool does not read, while the build reads its own: neither tool complained, and only running the underlying tool directly revealed that the option had never been in effect.

The three together are one shape: the gate was reporting on a proxy, and the proxy's silence was read as the build's silence.

## Literature

This is the proxy-measure problem in its plainest form, and the surrounding literature on metrics standing in for the thing measured applies directly. Continuous-integration practice says to build what you ship, and the exceptions are everywhere because builds are slow. What this note adds is the operational consequence of the exception: the omission has to be *stated by the gate*, because a green that silently means less is worse than a slower gate.

## Evidence

One repository, about five budget failures across four sessions, one session with three commits green over a build broken for all six variants, and one configuration option read by neither tool. No second repository. The counts are of failures observed, not of changes that were safe, so no rate can be derived.
