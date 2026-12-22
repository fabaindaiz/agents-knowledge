"""A short "continue" on a plan in course: what it waits on, a review per milestone, and no finding left without a
destination (p-2787bdee2a, folding p-0363438ef1; `d-5ed7e8-95c995`).

The six steps the owner named are method text in `next` and `plan`; what a tool can hold is held here: the plan's
*Waits on* column read by `plan page`, and the close's `findings` step, which fails on a finding with no destination.
"""

from __future__ import annotations

import contextlib
import io
from pathlib import Path

from meta.tests.support import ROOT, Base, bundle, commit, git, init_repo, make_bundle

B = bundle
SKILLS = ROOT / "sources/bundle/method/skills"
TEMPLATE = ROOT / "sources/bundle/method/templates/plan.md"


def run(*argv: str) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = B.main(list(argv))
    return code, out.getvalue()


PLAN = """# Plan: a sample

State on 2026-12-08: one lane running.

## The question now

**One hour left.**

## Where we are

- **Lane A:** task 1 merged.

## Device runs

| Version | What ran | Result | What it is |
|---|---|---|---|
| v1 | a suite | 9/9 | green |

## Milestones

- **M1** · the first thing to try · running — review after task 3, one round so far.

## Running now

### Lane A · core

- Task 2 · running
- → M1

## The owner's

- [before task 4] **The merge**: a read of the diff; task 4 waits on it.

## Needs, risks and the fresh read

- **Needs:** none, since nothing unmerged is used.
- **Fresh read:** done.

## Tasks: core

| # | Task | State | Waits on | Milestone | Est. (min) | Actual (min) | Rounds |
|---|---|---|---|---|---|---|---|
| 1 | first | done | — | M1 | 30 | 20 | 1 |
| 2 | second | running | 1 | M1 | 30 | | |
| 3 | third | waiting | 1 | M1 | 20 | | |
| 4 | fourth | blocked | the owner's merge | M1 | 10 | | |
| 5 | fifth | waiting | 2, 3 | M1 | 10 | | |

Calibration: uncalibrated.
"""


class PlanWaitsOn(Base):
    """Step 1 of a continue is a read of the table: every waiting or blocked task names what it waits on."""

    def page(self, text: str) -> tuple[int, str, str]:
        plan, out = self.root / "plan.md", self.root / "page.html"
        plan.write_text(text)
        code, printed = run("plan", "page", str(plan), "--out", str(out))
        return code, printed, out.read_text() if out.is_file() else ""

    def test_the_template_carries_the_column_and_a_review_per_milestone(self) -> None:
        text = TEMPLATE.read_text()
        header = next(line for line in text.splitlines() if line.startswith("| # | Task |"))
        self.assertIn("| Waits on |", header)
        milestones = text.split("## Milestones", 1)[1].split("\n## ", 1)[0]
        self.assertIn("review", milestones.lower())

    def test_a_task_whose_blockers_are_done_is_shown_ready_and_a_gate_is_not(self) -> None:
        code, out, html = self.page(PLAN)
        self.assertEqual(code, 0, out)
        self.assertIn("ready to launch: task 3 (what it waited on is done)", html)
        self.assertNotIn("task 4 (what", html)  # a gate the owner holds is never read as landed
        self.assertNotIn("task 5 (what", html)  # 2 still runs

    def test_a_waiting_or_blocked_task_that_names_nothing_is_refused(self) -> None:
        code, out, html = self.page(PLAN.replace("| 4 | fourth | blocked | the owner's merge |", "| 4 | fourth | blocked | — |"))
        self.assertEqual(code, 1, out)
        self.assertIn("task 4 is blocked and its *Waits on* names nothing", out)
        self.assertEqual(html, "")

    def test_a_task_number_that_is_no_row_is_refused(self) -> None:
        code, out, _ = self.page(PLAN.replace("| 5 | fifth | waiting | 2, 3 |", "| 5 | fifth | waiting | 2, 9 |"))
        self.assertEqual(code, 1, out)
        self.assertIn("task 5 waits on task 9, which is no row of its table", out)

    def test_a_plan_without_the_column_still_renders(self) -> None:
        rows = []
        for line in PLAN.splitlines():
            if line.startswith("|") and line.count("|") == 9:  # the tasks table's eight columns
                cells = line.split("|")
                del cells[4]
                line = "|".join(cells)
            rows.append(line)
        code, out, _ = self.page("\n".join(rows).replace("blocked", "waiting") + "\n")
        self.assertEqual(code, 0, out)


class CloseFindings(Base):
    """Step 6 of a continue as a check: the close fails on a review finding or an observation with no destination."""

    TABLE = ("| Finding | Severity | Destination |\n|---|---|---|\n"
             "| the parser drops a row | important | fixed in {sha} |\n"
             "| a slow test | minor | roadmap i-aaaaaa-bbbbbb |\n"
             "| a wording the owner saw | observation | declined: the owner kept it |\n")

    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "r")
        make_bundle(self.repo)
        commit(self.repo, "start")
        self.base = git(self.repo, "rev-parse", "HEAD").strip()
        self.sha = self.base[:9]
        self.log = self.repo / ".claude/logs/agent-changelog.md"
        self.log.parent.mkdir(parents=True, exist_ok=True)

    def step(self) -> B.CloseStep:
        return {s.name: s for s in B.close_report(self.repo, self.base)}["findings"]

    def test_every_row_with_a_destination_passes(self) -> None:
        self.log.write_text("# Log\n\n## An entry\n\n" + self.TABLE.format(sha=self.sha))
        commit(self.repo, "entry")
        step = self.step()
        self.assertFalse(step.failed, step)
        self.assertIn("3 findings, each with its destination", step.lines[0])

    def test_a_row_with_no_destination_fails_the_close(self) -> None:
        self.log.write_text("# Log\n\n" + self.TABLE.format(sha=self.sha) + "| a leak in a message | important | |\n")
        commit(self.repo, "entry")
        step = self.step()
        self.assertTrue(step.failed)
        self.assertIn("'a leak in a message' has no destination", "\n".join(step.lines))

    def test_a_commit_that_does_not_exist_or_a_bare_declined_fails(self) -> None:
        self.log.write_text("# Log\n\n" + self.TABLE.format(sha="deadbeef1")
                            .replace("declined: the owner kept it", "declined:"))
        commit(self.repo, "entry")
        lines = "\n".join(self.step().lines)
        self.assertIn("names no commit here", lines)
        self.assertIn("'a wording the owner saw' has no destination", lines)

    def test_a_table_in_a_file_the_range_changed_is_read_and_an_example_in_a_fence_is_not(self) -> None:
        (self.repo / "plan.md").write_text("# Plan\n\n| Finding | Severity | Destination |\n|---|---|---|\n| x | minor | later |\n")
        (self.repo / "guide.md").write_text("```text\n| Finding | Severity | Destination |\n|---|---|---|\n| y | minor | |\n```\n")
        commit(self.repo, "plan")
        step = self.step()
        self.assertTrue(step.failed)
        joined = "\n".join(step.lines)
        self.assertIn("plan.md", joined)
        self.assertNotIn("guide.md", joined)

    def test_no_table_says_so_and_passes(self) -> None:
        step = self.step()
        self.assertFalse(step.failed)
        self.assertIn("no findings table", step.lines[0])


class ContinueInTheSkills(Base):
    """The trigger that chains the pieces: a bare continue on a plan with open tasks is the request to run it."""

    def test_next_hands_a_bare_continue_to_the_plans_unattended_run(self) -> None:
        text = (SKILLS / "next/SKILL.md").read_text()
        for word in ("continúa", "continue", "go on"):
            self.assertIn(word, text)
        self.assertIn("plan", text.split("## 0.", 1)[1].split("\n## ", 1)[0])

    def test_plan_reads_a_bare_continue_as_the_request_and_keeps_the_gates(self) -> None:
        text = (SKILLS / "plan/SKILL.md").read_text()
        unattended = text.split("## 5. Running on its own", 1)[1].split("\n## ", 1)[0]
        self.assertNotIn("Only when the user asks for it.", unattended)
        for phrase in ("continue", "Waits on", "lanes", "review", "host", "destination"):
            self.assertIn(phrase, unattended)

    def test_plan_says_a_report_is_not_a_stop_and_reads_its_parking_policy(self) -> None:
        text = (SKILLS / "plan/SKILL.md").read_text()
        running = text.split("## 5. Running on its own", 1)[1].split("\n## ", 1)[0]
        self.assertIn("A report is not a stop", running)
        self.assertIn("d-5ed7e8-b93111", running)
        self.assertIn("never assumed", running, "the parking policy is the plan's field, not the mode's rule")
        self.assertIn("unattended: <question> -> <default>", running)
        self.assertIn("prepares options, never speculative work", running)

    def test_the_close_documents_the_findings_table(self) -> None:
        text = (SKILLS / "close/SKILL.md").read_text()
        self.assertIn("| Finding | Severity | Destination |", text)
