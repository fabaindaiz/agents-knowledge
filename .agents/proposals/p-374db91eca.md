---
# bundle-proposal: a change this repository offers to the agent-guides bundle. Only the home repository integrates it; nothing here is guidance.
proposal: p-374db91eca
bundle: agent-guides
carrier: r-5ed7e8
base: 0.0.47
digest: 33a67807019b
kind: method
action: new
target: output-read-through-a-filter-is-not-the-output
topic: tools
lacks: a second carrier; and a cheap check, since a filter is not visible in the output it produced
seen: "2026-12-24"
---

# Proposal: output-read-through-a-filter-is-not-the-output

A tool's output read through a filter is not that tool's output, and must not be reasoned about as if it were. Piping a command through a truncation and then drawing a conclusion about what the command said produces a confident, wrong belief about the tool, and the usual next move is to change the tool rather than the filter. The rule is to re-read a surprising result unfiltered before acting on it, and never to raise a defect against a tool whose full output was never seen.

## Evidence

Counted where a listing of a record's required fields was read through a tail that cut its first line, which named the one required field; two attempts failed, and the conclusion drawn was that the tool omitted a required field from its own documentation. Reading it unfiltered showed the field listed first. The same shape is already known in the other direction, where a check is run through a filter and its exit status is lost, so the pattern is one rule read twice: a filter changes what a command means, both for a person reading it and for a gate acting on it.
