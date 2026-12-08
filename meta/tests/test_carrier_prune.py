"""A carrier prunes its own records by the home's rules (`d-5ed7e8-2cf493`, `d-5ed7e8-8b1320`): the command lists,
the agent judges each, nothing is deleted by it."""

from __future__ import annotations

import datetime

from meta.tests.support import Base, bundle, git, init_repo

B = bundle
TODAY = datetime.date(2026, 12, 8)


class CarrierPrune(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")
        (self.repo / "docs").mkdir()

    def found(self) -> list:
        return B.carrier_prune(self.repo, today=TODAY)

    def test_done_entries_older_than_the_window_are_listed(self) -> None:
        (self.repo / "docs/roadmap.md").write_text(
            "## Done\n\n- **2026-09-01 · old work** done\n- **2026-12-01 · recent work** done\n\n## Later\n")
        rules = [(c.rule, c.item) for c in self.found()]
        self.assertIn(("done-long-ago", "2026-09-01 · old work"), rules)
        self.assertNotIn(("done-long-ago", "2026-12-01 · recent work"), rules)

    def test_a_spanish_done_heading_is_read(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("## Hecho\n\n- **2026-08-01 · antiguo** listo\n")
        self.assertTrue([c for c in self.found() if c.rule == "done-long-ago"])

    def test_a_superseded_decision_nothing_cites_is_listed_and_a_cited_one_is_not(self) -> None:
        (self.repo / "docs/decisions.md").write_text(
            "| Id | Status | Decision | Why | Enforced in |\n|---|---|---|---|---|\n"
            "| d-abcdef-111111 | superseded by d-abcdef-222222 2026-10-01 · h1 | old | x | — |\n"
            "| d-abcdef-333333 | declined 2026-10-01 · h1 | refused | x | — |\n"
            "| d-abcdef-222222 | accepted 2026-10-02 · h1 | new | supersedes d-abcdef-111111 | — |\n")
        (self.repo / "README.md").write_text("see d-abcdef-333333\n")
        git(self.repo, "add", "-A")
        items = [c.item for c in self.found() if c.rule == "decision-cited-by-nothing"]
        self.assertEqual(items, ["d-abcdef-111111"])

    def test_a_record_over_its_budget_is_listed(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("line\n" * 700)
        self.assertTrue([c for c in self.found() if c.rule == "record-over-budget"])

    def test_nothing_is_deleted(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("## Done\n\n- **2026-01-01 · x** y\n")
        before = (self.repo / "docs/roadmap.md").read_text()
        self.found()
        self.assertEqual((self.repo / "docs/roadmap.md").read_text(), before)
