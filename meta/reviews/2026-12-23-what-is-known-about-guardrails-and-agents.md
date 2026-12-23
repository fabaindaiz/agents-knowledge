# What is known about guardrails, refusals and an agent's interaction — and what this repository was assuming

Written 2026-12-23 from one read-only research delegate on primary sources (about 1.5 minutes, 84k tokens, 23
tool calls, against an estimate of 2–8 minutes and 70–100k). Verification levels are the delegate's own and are
kept: *read* means the paper or page was fetched and read, with the pages named; *abstract* means an abstract only;
*snippet* means a search summary, which is an ASSUMPTION and not a source.

## In one paragraph

**The shape of a refusal message, which this repository spent a day refining, has no measured support for agents,
and the nearest human evidence cuts both ways.** What *is* well measured is that **repetition, not wording, is
what destroys a warning**: acceptance falls about a third for each additional alert in one sitting, and once a
repeated alert has been overridden the first time, it is overridden almost every later time. Separately, the one
controlled study of instruction files for coding agents finds that **written instructions are obeyed, cost over a
fifth more, and do not improve success** — which is an argument for moving a rule into a check rather than into
more prose, and this repository has been doing that for months without knowing the number.

## The findings, by what they bear on

### Repetition is the thing that kills a guard, not wording

| Finding | Level | Source |
|---|---|---|
| Acceptance of a reminder falls about 30% for each extra reminder in the same encounter (IRR 0.70, p<.001) | read, pp. 1–6 | Ancker et al., BMC Med Inform Decis Mak 17:36, 2017 |
| Acceptance falls about 10% for each 5-point rise in the share of *repeat* alerts | read | same |
| **Once the first instance of a repeat is overridden, 88% of later reminders and 99.9% of later drug alerts are overridden too** | read | same |
| Workload was *not* associated with acceptance; desensitisation over time was *not* supported (6 alerts) | read | same |
| Override rates of 49–96% across 17 studies | abstract | van der Sijs et al., JAMIA 13(2):138–147, 2006 |

The cohort is 112 clinicians over more than a million reminders. The mechanism it supports is **volume and
repetition within one sitting**, not habituation over months. Note the paper's own limit: *repeat* is a proxy for
low information value, not a measurement of it.

**What this says here.** A guard that fires twice for the same thing in one session has, on this evidence, already
lost the second one. The design that follows is not a better sentence; it is firing less, and never twice for the
same cause in one session.

### More explanation does not reliably change behaviour

| Finding | Level | Source |
|---|---|---|
| Over 25M browser warning impressions; clickthrough from 7.2% to 70.2% depending on browser and warning | read, pp. 1–12 | Akhawe & Felt, USENIX Security 2013 |
| **Only 1.6% of users opened "Help me understand"**, and essentially none opened the technical details | read | same |
| One browser's clickthrough barely varied by error type **although its dialog named the error** — read by the authors as users not understanding the explanation | read | same |
| A one-click bypass and a three-click bypass gave similar clickthrough, so friction alone did not explain the gap | read | same |

This is a field study of people, not agents, and it is the strongest measured evidence available on explanatory
text in a refusal. **It does not support the premise that a fuller explanation earns compliance.**

### The one study that supports a structured message

| Finding | Level | Source |
|---|---|---|
| 106 novices, six buggy programs, three message kinds: **handwritten messages beat both the compiler's and a model's explanations**, on objective and subjective measures | read, pp. 1–2 | Santos & Becker, UKICER 2024 (arXiv 2409.18661) |
| The handwritten messages used a fixed structure: the error, the source excerpt, then a Help/Note with a **suggested fix** | read | same |
| A model's explanation beat the compiler's in a single task of the six | read <!-- privacy-allow: agent: a figure from a published study, naming no repository, person or system --> | same |
| Earlier work improving error messages showed "weak to insignificant" effects on student outcomes | read | same, citing its own background |

**The confound is fatal to using it as proof:** whole messages were compared, never cause against consequence
against remedy, so it cannot say which part did the work. The population is novice students. What it is consistent
with is that **the remedy is the part that pays** — which is the only part of the shape this repository can claim
any support for.

### Instructions are obeyed, cost more, and do not improve success

| Finding | Level | Source |
|---|---|---|
| Context files do not significantly change success: −0.5% and −2% for model-written, +2.4% for developer-written (p=0.21) | read, pp. 1–8 | Gloaguen et al., arXiv 2602.11988v3, 2026 |
| Developer-written files beat model-generated ones (p=0.038) | read | same |
| **Inference cost rises by more than a fifth on average** | read | same |
| **Instructions are followed**: a named tool was used 1.6 times per instance when mentioned, under 0.01 when not | read | same |
| Codebase overviews did not shorten the steps before the agent first touched a file the fix changes | read | same |

One run per task, four agents, two benchmarks. **This is the most directly relevant measurement found**, and its
shape is uncomfortable: writing a rule down changes what the agent does, charges for it, and does not make the
work better. It is a strong argument for the enforcement ladder this repository already uses — text, then a check,
then a home proposal — and against answering any friction by adding prose.

### A refusal that costs a turn is expensive

| Finding | Level | Source |
|---|---|---|
| Average drop of 39% from single-turn to multi-turn across 15 models and 200k+ simulated conversations, with models failing to recover after a wrong turn | read, pp. 1–2 | Laban et al., arXiv 2505.06120, 2025 |

Underspecified conversations over six generation tasks, not permission flows. But the direction matters for a
guard: a refusal that leaves the agent on a wrong path costs more than the turn it took.

## What is not known, stated plainly

The delegate searched for each of these and found nothing. Each is a gap, not a negative result:

- **No controlled study of an LLM agent's permission prompts** and their effect on the work's quality or cost.
- **No study comparing a rule given with its rationale against the bare rule**, for an agent.
- **No controlled test of cause + consequence + remedy against rule-only**, for agents or for humans.
- **No measured false-positive rate at which people stop reading a tool's output.** The nearest is Ancker's
  continuous gradient, which is not a threshold.
- One vendor's published claim that users accept 93% of permission prompts, which is offered as evidence of
  approval fatigue; the method behind it was not in the part of the page read, and an acceptance rate alone does
  not establish fatigue.

**Not reached, and worth a second round:** interruption cost in software engineering; the warning-design
experiments of Bravo-Lillo and of Egelman; two agent-guardrail preprints (`2607.20982`, `2611.02332`), one of
which reportedly blocks denied calls without a significant loss of task success; and the 2019 working-group report
on compiler error messages.

## What this costs this repository's own reasoning

Three of today's acts rest on less than they assumed, and the honest accounting is:

1. **Refining 27 guard messages to say why, what it implies and what to do** has no measured support for agents.
   The nearest human evidence is split: a structured, remedy-bearing message beat its alternatives in one novice
   study, while explanatory text in browser warnings was opened by 1.6% of users and changed little. **The remedy
   clause is the defensible part; the cause and consequence clauses are a reasonable guess.**
2. **Narrowing the compound-command guard** (`d-5ed7e8-00d857`) looks better under this evidence than it did as a
   design argument, because every rule that fires on a shape rather than on a loss is a rule that will fire
   repeatedly, and repeated firing is what the Ancker gradient punishes.
3. **The enforcement ladder — text, then a check** — is the part that the strongest study actually supports, from
   the opposite direction: instructions are obeyed and charged for without improving the work, so a rule that can
   become a check should stop being prose.

**Unlicensed sources are ideas only**: nothing above is quoted at length, and no code, text or data from any
source enters this repository.
