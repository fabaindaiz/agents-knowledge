# The loose pieces: what fires by itself, and what waits to be remembered

**2026-12-29.** Asked which pieces of this system are loose and how to join them. This is the measurement,
the one pattern it shows, and what joining them would mean. Read-only; nothing here was changed by it.

## How it was measured, including the measurement that was wrong

**First attempt, discarded.** Counting how often each subcommand appears in this machine's session
transcripts. It reported that all but one of the `bundle.py` subcommands, and every one of `release.py`'s, were "used". The
count was of *mentions* — documentation, roadmap rows, this very kind of review — not of runs, and the join
key was wrong in exactly the way `count-both-sides-and-use-a-control-window` describes. It is recorded here
because the figure looked plausible and would have been reported.

**Second attempt, used.** The guard's own log, which records one line per Bash command the host actually
ran. Window: about eighteen hours of one session on one machine, **700 commands**. That is a narrow window
and a single workload, so it supports *which pieces fire on their own* and does **not** support "nobody ever
runs this".

| | ran in the window | silent |
|---|---|---|
| `bundle.py` | about two in five | the rest |
| `release.py` | about one in three | the rest |

Most of the silence is honest: `align`, `register`, `release`, `receive`, `splice`, `gather` and `carriers`
belong to a release's later phases and none was due; `verify` runs inside `check` rather than by name. What
is left, after removing those, is the finding.

## The one pattern

**Every piece that ran without being remembered is wired to a hook or to the gate.** `privacy`, `hook`,
`trailers`, `red-check`, `close`, `commit`, `build`, `check`, `tests` — these fire because something calls
them. The commands a person must remember are the ones that stayed silent, and three of them are worth
naming because their silence is not "not due":

- **`now`, the live state.** Written to be read at every session start, and this session never wrote one: the
  session-start reminder printed *"no live state written yet for this session"* into the context more than
  once, which means the piece announces its own absence and nothing acts on it. A reader with no writer.
- **`lookup`, the card router.** It ran nine times in the window, every one of them typed by hand after the
  prompt hook told the model to consult the index. That is the design (`d-5ed7e8-6bf821`: no hook runs it, the
  model decides which row applies), but the shape is still a hook that nags and a human-in-the-loop that
  complies — a rule enforced by reminder.
- **The question rules, implemented twice.** The home keeps `.claude/hooks/question_guard.py`, which checks
  more than the shipped hook does — it looks for a concrete case and a price in every answer — while
  `bundle.py hook question` checks only the count and the *review more* answer. **The richer copy does not
  ship.** Every carrier runs the poorer one, and the home runs both. This is `two-doors-are-not-a-guard` in
  the rules themselves.

## Where that leaves the enforcement ladder

The method's own ladder says a rule moves **text → gate or hook** when it keeps breaking. Measured here, the
ladder also explains which pieces stay loose: *a piece that is not on a rung is a piece that waits to be
remembered, and the thing that remembers is a context window that ends.* That is one sentence, and it is the
whole result of this review.

It applies to the pieces above, and it applies in advance to anything added next. A turn format that teaches
the owner what the agent decided is text; without something that reads a turn and says the format was not
followed, it will hold for a week and then be the next item in this list.

## What joining them would mean

Four moves, in the order their evidence supports, none of them started:

1. **Give the live state a writer.** Whatever already runs at a session's edges — the prompt hook, the stop
   hook — writes it, so the reader at the next session start has something to read. The piece exists; only
   its trigger is missing.
2. **Ship the richer question rules, and delete the duplicate.** One implementation, in the tool that
   travels. The home stops carrying a private copy that is better than everyone else's.
3. **Decide what a check may say without stopping.** The guard gained a third answer on 2026-12-29 — a note
   handed to the host as context, no decision in it — and exactly one rule uses it. Most of what these loose
   pieces would want to say is of that kind: not a refusal, not a question, a sentence beside the work. If
   that answer is the joining mechanism, it should be said once, as a rule, rather than discovered again per
   check.
4. **Then, and only then, a turn format**, with something that reads it. In that order, because 1–3 are the
   mechanism it would need.

## What this review does not show

It does not show that any silent command is useless: the window is one session on one machine, and a release's
own commands were not due. It does not show that the richer question checks are *right* — their cue for "a
concrete case" is a word search that fails an answer giving a case without the word, which is a separate
defect of that copy and is why it is not simply shipped as it stands. And it does not measure whether any of
the four moves improves an outcome; each would need its own before-and-after, which none of them has.
