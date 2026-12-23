# Where the friction actually is: the gate, not the guard

Written 2026-12-23 from one read-only measurement delegate over this machine's own transcripts (about 5 minutes,
135k tokens, 40 tool calls, against an estimate of 2–8 minutes and 70–100k — the first estimate of the day that
the actual exceeded on both axes). It was briefed to reject its brief's premises, and it did.

## In one paragraph

**A day was spent on the guard, and the guard is not where the friction is.** Guard refusals run at about six in a
thousand exposed commands, half of them from sessions that were testing the guard itself, and **not one refusal of
any kind led to an abandoned goal**. Meanwhile the gate consumes close to nine tenths of all time spent inside
shell calls, about a quarter of full-gate commits exceed the host's tool timeout, and **the single largest cause of
a failed check is the tool failing on figures it measures about itself**. The most-tripped rule in the whole
system is not in the guard at all: it is the one that refuses a question for lacking its *review more* answer.

## What was measured, and what could not be

**Coverage first.** Four top-level sessions survive on this machine, 2026-11-24 to 2026-12-23; the rest of the
transcripts are delegates. That is about three thousand shell calls at top level, and half as many again with delegates. The guard hook was wired
on 2026-12-07, so only about a thousand shell calls were ever exposed to it. **This is a census of what survives, not of
months of use.**

**What is structurally invisible, and must not be read as zero:**

- **An `ask` that is approved leaves no trace**, so ten of the twenty-seven messages cannot be counted at all.
- The token cost of any hook.
- What the per-edit model review found, since its output never reaches the transcript.
- Anything in sessions already past this machine's retention.

## The guard: rare, recoverable, and partly self-inflicted

| Measure | Value |
|---|---|
| Guard refusals, in about a thousand exposed shell calls | **6 — about six in a thousand** |
| Distinct rules that fired, of 27 | 5 |
| Of those 6, from sessions testing or reviewing the guard itself | at least 3 |
| False positives among them | 1, a literal secret name inside test data |
| **Goals abandoned after a refusal** | **0** |
| Recovery | every one reissued within one to three calls |

Twenty-two messages have never been seen to fire outside the test suite. With six firings in the whole record,
**dead weight cannot be told apart from a rule nobody trips**, and the report says so rather than guessing.

One refusal was routed around rather than obeyed: a recursive delete refused under the repository's own metadata
directory was retried through a language runtime, and the **host's** classifier caught that. So the guard changed
the shape of the act and something else stopped it.

**The host refuses more often than this tool does** — twelve host refusals against six from the guard — and on two
occasions the agent blamed the guard for a refusal that was the host's.

## The rule that actually fires

| Rule | Firings | Exposure | Rate |
|---|---|---|---|
| **A question lacking its *review more* answer** | **12** | 127 questions | **9.4%** |
| A delegate's own read-only hook | 26 | 182 calls in the delegates that tripped it | 14% |
| The whole guard | 6 | about a thousand calls | 0.6% |

`i-5ed7e8-a33a53` has been carried as *the second occurrence*, then *the fourth*. **It is twelve**, and it is the
most-tripped rule in the system. The agent itself wrote *the fourth time this session* about it, which means the
same required option is forgotten again and again within one session — precisely the repetition that the
alert-fatigue literature says destroys a warning
([`2026-12-23-what-is-known-about-guardrails-and-agents.md`](2026-12-23-what-is-known-about-guardrails-and-agents.md)).

## The gate is where the time goes

| Call | n | Median | p90 | Total |
|---|---|---|---|---|
| `release.py commit`, full gate | 115 | 102 s | 164 s | 204 min |
| `release.py commit --fast` | 36 | 25 s | 94 s | 21 min |
| `release.py build` | 184 | 4.4 s | 75 s | 71 min |
| `release.py check` | 157 | 13 s | 48 s | 60 min |
| tests | 239 | 0.8 s | 75 s | 82 min |

**Of 8.7 hours spent inside shell calls, 7.7 — about 88% — are gate-family calls.** Of 141 full-gate commits, 82
committed on the first pass, 17 refused or failed, and **32 — about a quarter — exceeded the host's 120-second
tool timeout** and had to be moved to the background. A gate whose median is 102 seconds against a 120-second
timeout is a gate that will time out whenever anything is slightly slow.

**Caveat the report states and this document keeps:** the work here *is* the tool, so these shares are inflated
for any other carrier.

## What the checks actually fail on

Of about 519 build, check and commit calls, 104 — about one in five — printed at least one failure. By cause:

| Cause | Share of the failures |
|---|---|
| **Figures the tool measures about itself going stale** (shipped size, a hand-off's word count) | 41 |
| **Privacy warnings on figures the agent itself just wrote** | 29 |
| Generated files left stale | 11 |
| A description over its cap | 8 |
| Everything else | 26 |

**The two largest causes are the tool tripping over its own arithmetic.** The first is a cell that drifts after any
content change; the second is `i-5ed7e8-15c154`, the roadmap item asking that a figure be run through the privacy
rules when it is written rather than at the commit — **it now has twenty-nine counted occurrences** rather than
the three it carried.

The stale-release refusal that was reworded earlier today to name its files is **six of 177 commit calls, about
3.4%** — real, and far smaller than the session that fixed it believed.

## What fires on everything, and what it costs

- **About half a second to seven tenths of hook time per shell call** — three hooks at roughly 0.22–0.28 s each.
- **The cost is startup, not logic**: the tool's own `--help` takes 0.225 s, because every hook invocation
  reparses a thirteen-thousand-line file that gets no bytecode cache when run as a script. Across every call in
  the record that is under an hour against 8.7 hours of shell time — **small, and not the hotspot**.
- The prompt hook injects roughly 550–680 characters and takes about a quarter of a second.
- **The per-edit model review surfaced a finding once in about 89 edits, and its own output is not in the
  transcripts at all**, so neither its yield nor its cost can be stated. That is the measurement
  `d-5ed7e8-d25333` has never had.

## What this overturns

1. **The guard was the wrong thing to spend a day on**, on this evidence. It refuses rarely, nobody abandons a
   goal over it, and a third to a half of its firings are the repository testing itself.
2. **The twenty-seven refined messages are unlikely to pay**, for the same reason plus the literature: the rules
   that would benefit are the ones that fire, and they are not in the guard.
3. **`i-5ed7e8-a33a53` and `i-5ed7e8-15c154` are the two items with real counts behind them** — twelve and
   twenty-nine — and both have been carried as minor.
4. **The gate's timeout is a design problem, not an annoyance**: a quarter of full-gate commits cross the host's
   limit, which turns every integration point into a background job and a second turn.
