# The carriers' automatic flow, their older rules, and how much they ask

2026-12-08, at the owner's request: "los repositorios siguen sin seguir el flujo automático, tienen decisiones
antiguas que contradicen algunas de las cosas que apuntamos ahora y siguen preguntando mucho", reviewed across this
repository and the carriers open on this machine, together with which of the talk's proposals
(`2026-12-03-ideas-from-a-talk.md`) are still not taken. Read-only: three delegates swept the ten carriers under the
usual projects folder and the talk's record; the controller checked their main claims against the repositories.
The six carriers elsewhere on the machine were not read. Counts below come from this machine's transcripts and are
approximate (the method is under each finding).

## 1. The automatic flow runs nowhere but here

- **No carrier runs the session-start hook.** One carrier wires the session-start and prompt hooks in its own
  settings; one more enables the `ag-core` plugin, which no machine has installed; the rest wire none of the four
  (start, prompt, after edit, stop). Three carriers run hooks of their own (a check after edits, a watch script, one
  of which points into another repository's folder and does not resolve).
- **The carriers' `main` is behind the release.** Eight of the ten carriers hold 0.0.40 on `main` and one holds
  0.0.32 on its working branch; in those, `bundle.py hook` does not exist ("invalid choice"). Their
  `chore/agent-guides-0.0.43` branches were carried on 2026-12-07 and are not merged; on two of them the carried
  settings still wire no hook, so a merge alone would not start the flow.
- **Nothing writes the wiring.** The release ships the hooks and the plugin; the carry (`release.py splice`) copies
  `.agents/` and the skills but never a carrier's `.claude/settings.json`, and `bundle.py activate` (on its branch)
  only warns that no hook is wired.
- **Tried read-only**, the plugin's tool on that branch prints the situation and the preferences correctly, stays
  silent where the repository wires its own hook, and offers a carrier holding 0.0.40 to "activate 0.0.40", with a
  tool that release does not have: the offer has to name the waiting carry instead.

## 2. Older rules that narrow the current boundary

The current boundary is `AGENTS.md` §*What runs without asking*. Read against it, the carriers' own instruction files
and decision logs hold rules left from older releases:

| Rule | Carriers | Read as |
|---|---|---|
| Commit only when the user asks; offer commits and stop | 7 | leftover: the release's rule since 0.0.41 is to commit on a branch without asking |
| Merge and push `main` only when the user asks | 3 | leftover: `d-5ed7e8-2bb865`, `d-5ed7e8-2a5a73` |
| Update only by pasting `prompt-update.md` | 2, plus decision rows in one | leftover: superseded by the activation on offer (`d-5ed7e8-254d5b`) |
| Ask before any structural change | 3 | leftover in its absolute form |
| Every question through a disambiguation ceremony | 1 | leftover |
| An important change is asked first even when reversible, branch deletions included | 1 | deliberate, with its reason |
| The merge waits for the owner | 1 | deliberate |
| New interface text goes to the owner's approval | 1 | deliberate: what the user sees is the owner's |

Several carriers also restate the release's own rules (principle 15, the sole-author rule) in their own words, which
drift as the release moves. One carrier's attribution setting lacks `sessionUrl: false`.

## 3. How much they ask

Counted per carrier over its recent sessions: `AskUserQuestion` calls, plus assistant turns whose last text ends in a
question mark. Five carriers have no transcripts on this machine.

| Carrier | Sessions read | Question calls | Turns ending in a question |
|---|---|---|---|
| r-cb33ef | 4 | about 440 | about 190 |
| r-7c8794 | 1 | 106 | 4 |
| r-7985ee | 1 | 85 | 14 |
| r-a2f271 | 1 | 68 | 12 |
| r-498de0 | 1 | 27 | 4 |
| r-3d2584 | 1 | 14 | 0 |
| r-419136 | 1 | 4 | 11 |
| r-5ed7e8 (this repository) | 4 | 132 | not counted |

Sampled and paraphrased, about half are the owner's by any rule (what the user sees, wording, design). The rest are
permission to proceed ("commit now or go on?", the same asked three or four times in one session), choices reversible
in minutes (which pending item to launch, a probe, a worktree), or questions a record already answered; and
reviews asked one item per turn (a harvest's candidates, one per question, to the last; a decision review counted
out one at a time) where one batch would do. The causes read
off the files: the leftover rules of §2, and the one-per-turn habit of older releases. Here, the question guard
refused five of fifty-six calls in one session for a missing *review more* answer, each one asked again.

## 4. The talk's proposals, against what landed

Seventy-odd proposals read against the decisions, the roadmap, the changelog and the code (the table is the
delegate's working file; the summary here):

- **Done:** the plugins and the local marketplace, the thin carrier, the meta-session as one command, the guard and
  the agent's push of `main`, only a real leak stopping a commit, the agent's privacy allowances, the export cap, the
  rewrites for the strength of the rules, all twelve decisions of turn 9 recorded.
- **Partial:** the session start prints the situation, the preferences and (on its branch) the activation offer,
  but not the *Where we are* nor the hand-off that plan task B1 counted as done; pruning lists, and only in the home;
  the question guard and the one batch exist only in the home.
- **Decided, not built:** D3, the daily plugin update per machine: designed (`d-5ed7e8-b7b946`) and placed in 0.0.42
  (`d-5ed7e8-37cb0c`), in neither 0.0.42 nor 0.0.43.
- **Untouched:** the per-message context inventory (A.4), which the talk called the likely first measurement; a
  workaround naming its host gap; every wait stating what would remove it; the stops counted per session; a check
  that finds an accepted decision a newer one contradicts.

## The owner's answers, 2026-12-08

| Question | Answer | Recorded |
|---|---|---|
| How do the hooks reach the carriers? | "Ambos": a command writing them into each carrier's settings, and the plugin on this machine | `d-5ed7e8-232dd8` |
| Merge the carriers' 0.0.43 branches now? | "Esperar a la 0.0.44" | `d-5ed7e8-5c15bc` |
| The older rules? | "Reescribir las viejas": the leftovers rewritten, the deliberate ones listed, a warning in `verify` | `d-5ed7e8-d0c281` |
| What of the talk enters 0.0.44? | all four groups offered: context at start, questions batched, prune, A.4 and D3 | `d-5ed7e8-2cf493` |
| The plugin outside the usual folder? | "Que corra en todos" | `d-5ed7e8-0dae16` |

The plugin is installed from the 0.0.44 tag at its cut, not from a branch now (`d-5ed7e8-708ef4`, the agent's,
unconfirmed). The work is `i-5ed7e8-c23685` in the roadmap.

## 5. What the introduction marks as failing or pending

The introduction for a first-time reader (`docs/introduccion.html`, written the same day) names thirty-five
failures, limits, gaps and caveats. Read against the repository, they fall in three groups, and the owner chose "A
ahora, B tras la carga" (`d-5ed7e8-ffd8c0`):

- **A, in 0.0.44, the agent's:** `verify` warns when the session-start hook is not wired; `release.py report` lists the
  notes still inherited (learned elsewhere, unverified) and the rules still written with no enforcer; the "seen to
  fail" check reaches the gates a carrier declares; a warning when the remote's default branch is not protected; a
  proposal drafted at the close when a carrier adapts or declines a note; lookups that returned nothing logged for
  sampling; the compaction loss and the relearning rate measured from this machine's data.
- **B, the session after the carry:** questions per session in the carriers, the consult rate with the lookup hook
  on, and whether each carrier's session start fires.
- **C, the owner's, in the roadmap with a recommendation each:** the guard asking before an in-place formatter runs
  over unsaved work; branch protection on the remotes (`i-5ed7e8-b14c1a`); the cost calibration, which needs the
  owner's API key; the designed external-task study; whether the Cursor and Copilot copies leave experimental.

The cost and results figures the page shows are marked there as due for the next measurement, a debt, not a fault.
