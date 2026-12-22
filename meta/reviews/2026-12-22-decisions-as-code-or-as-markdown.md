# Decisions as code, or decisions as Markdown: what the sources say, and what this repository did

Written 2026-12-22, from two read-only delegates launched in one session: one on primary external sources
(about 2 minutes, 57k tokens, against an estimate of 8 minutes and 70k), one auditing this repository's own
mechanisation decisions (about 3 minutes, 122k tokens, against 10 minutes and 90k). Both estimates were wrong in
the same direction on time and in opposite directions on tokens, which is why the pairs are kept.

**The question**, as it was put: someone said that expressing an agent's memory as *code* — scripts that generate,
validate and query it — rather than as interlinked Markdown "generates artifacts", and asked what the references
say, and whether any of this repository's own mechanisation should return to plain Markdown.

## The answer, in one paragraph

**The claim has no established name and no measured support.** No controlled comparison of structured or
code-validated stores against hand-written Markdown exists for coding-agent recall, drift or correctness. Every
vendor whose documentation was read prescribes plain Markdown for persistent agent knowledge. The case for
"decisions as code" rests entirely on named practices borrowed from adjacent fields — docs-as-code, architectural
fitness functions, mechanically enforced pipeline rules — each of which is prescriptive advice, not a measurement.
The canonical sources for decision records prescribe Markdown, sequential numbering and supersession, with a
creation CLI and no validation. Meanwhile this repository's own mechanisation is better evidenced than the premise
of the question assumed: most of it cites counted incidents, and the repository has repeatedly removed mechanisms
that stopped paying.

## What the external sources say

Verification levels are the delegate's own and are kept: *read* means the page was fetched whole; *summary* means
it was read only through a summarising fetch and is not verified against the page text; *abstract* means an arXiv
abstract page only.

| Claim | Level | Source |
|---|---|---|
| Claude Code's persistent store is Markdown: `CLAUDE.md` in plain text, loaded each session, imported with `@path`; auto memory is notes the agent writes itself | read | code.claude.com/docs/en/memory.md |
| Those files are **context, not enforced configuration**; to block an action the documentation points to a `PreToolUse` hook — that is, to code | read | same |
| Skills are `SKILL.md` files that may bundle scripts as supporting files | read | code.claude.com/docs/en/skills.md |
| The API memory tool is a client-side directory of memory files; no schema is imposed | read | platform.claude.com memory-tool |
| Context engineering recommends agent note-taking and just-in-time retrieval, specifies no note format, and reports no measurement of note-taking | summary | anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| Codex concatenates `AGENTS.md` from the repository root down, with a default size cap | read | developers.openai.com/codex/guides/agents-md.md |
| Copilot uses Markdown instruction files, path-scoped by frontmatter | summary | docs.github.com Copilot custom instructions |
| **Context files did not generally improve success** across the tasks tested, and raised cost by over 20% on average; instructions were followed, repository overviews did not help, and the useful case was non-standard practices | abstract | arXiv 2602.11988 |
| Any external memory beat none for multi-session software agents (about 12% without, 46–54% with), but **the memory formats were not significantly separated**, and the authors decline to rank them | summary | arXiv 2608.20664 |
| A schema-grounded memory paper reports a large win on its own end-to-end benchmark, including over "code-generated Markdown harnesses" — a vendor paper, on non-coding memory, with baselines and sample sizes absent from the abstract | abstract | arXiv 2604.27906 |
| The canonical decision record: short Markdown files, numbered sequentially, never renumbered, superseded records kept and marked; the stated reason is that large documents are never kept up to date and small modular ones have a chance | read | cognitect.com, Nygard, 2011 |
| `adr-tools` is a bash CLI that creates and supersedes Markdown records; its README mentions **no validation** | read | the project's README |
| Industry radar entries for lightweight decision records: store them in source control with simple markup; automation and validation are not mentioned | summary | thoughtworks.com radar |
| "Architectural fitness function" is a named practice — an objective, automatic check of an architectural characteristic — offered as advice, with no evidence attached | summary | thoughtworks.com radar |
| A current radar entry advises enforcing important rules mechanically with pre-push and server-side gates so agents cannot push broken changes | summary | thoughtworks.com radar |

**"Generates artifacts" is not a term of art.** No source uses it. The nearest named ideas are docs-as-code and
fitness functions, both of which claim continuous objective checking and neither of which reports an outcome.

**Not established:** any controlled comparison for coding-agent memory; one vendor's rules documentation could not
be fetched; the sample sizes and methods inside all three memory papers, read at abstract level only.

## What this repository actually did

Roughly sixty decision rows mechanised something. The tool is about 13k lines in its original and exposes about
forty subcommands; the release tool about 3.5k lines and nineteen; the test suite holds on the order of a thousand
test methods. Against the premise that this is over-mechanisation, the audit found the opposite more often than not:

- **Most mechanisms cite counted incidents, not preferences**: three incidents with the rule loaded; three fixes
  that went in with their test in the same command; four of a session's own questions refused; nine duplicated
  hook pairs; a global identity overridden unseen across dozens of commits.
- **The repository removes mechanisms as readily as it adds them**: a product-noun check deleted, a word list cut
  by about thirty entries, documentation-lint failures downgraded to warnings, a standing rule that hooks never
  stop the work for small things, and the decisions log itself pruned by more than half.
- **A correction to the premise of the audit's own brief:** the "broken or restated twice, counted by searching"
  threshold lives in the owner's cross-repository instructions, not in this repository's `AGENTS.md`, and the
  nearest rule here — the enforcement ladder — speaks of a trap broken twice *in one session*. Neither is written
  as a gate, so no mechanism can be said to have failed it.

## Candidates to simplify, for the owner to decide

Ranked by the strength of the evidence against them, each with the audit's quoted grounds. Nothing is deleted by
this document.

1. **The model judge that runs on every source edit.** Its own row records it as chosen *against* the
   recommendation ("deterministic plus a model judge over the recommended deterministic only") and marks its bounds
   as the agent's, unconfirmed. It cites no incident, its principles already exist as prose, and this repository
   ships almost no application code for it to judge.
2. **Generators and checks nothing invokes**: the spec check, the plan page and the decision page are run only by a
   skill or by hand; the spec check's stated reason is prospective, with no count. If one is skipped, nothing
   fails.
3. **The warning on a "declined" reason that reads as pending.** It cites a single occurrence, while the same row
   refuses a neighbouring field until a second one. The rule is applied to the field and not to the warning.
4. **Measurement commands with no caller**: usage, compaction, turns, memory-diff, schedule, home. A standing
   decision already says less measurement and more trying, with controlled measurement reserved for a claim made
   outside the repository or a visibly rising cost. These sit against it. The scheduler command is additionally
   idle by decision (`d-5ed7e8-db8381`: Phase B waits).
5. **Two implementations of the question guard**, one in this repository's hooks and one in the shipped tool.
6. **Migration-only stale-rule warnings**, which grow a phrasing at a time and say nothing once the carriers are
   rewritten — though several carriers are not rewritten yet, so they are not idle today.

## What this says about the original claim

The honest reading is narrower than either extreme. **Code is right where a rule has been broken and counted, and
where a human cannot see the breach**: a leak, a lost commit, a duplicated hook, a push to a protected branch.
**Markdown is right where the content is read by a person or a model and nothing can mechanically know it is
wrong**: a decision's reasoning, a method, a note. The repository's own history is an unusually good illustration
of both halves, including the part where it takes mechanisms back out.

What is *not* supported by any source read here is the general claim that moving agent memory from interlinked
Markdown to code improves how an agent remembers. On the only independent measurement found, adding context files
at all did not generally help and cost more.
