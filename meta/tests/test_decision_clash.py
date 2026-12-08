"""An accepted decision that a newer accepted row says it replaces, with neither row saying `supersedes`, is
warned of: the log otherwise holds two live rules that disagree (`d-5ed7e8-2cf493`, the review of 2026-12-08)."""

from __future__ import annotations

import datetime

from meta.tests.support import Base, bundle, init_repo

B = bundle
HEAD = "| Id | Status | Decision | Why | Enforced in |\n|---|---|---|---|---|\n"


class ImplicitSupersession(Base):
    def check(self, rows: str) -> list[str]:
        repo = init_repo(self.root / "repo")
        path = repo / "docs/decisions.md"
        path.parent.mkdir(parents=True)
        path.write_text("# Decisions\n\n" + HEAD + rows)
        return B.decision_check([path], today=datetime.date(2026, 12, 8))[1]

    def test_a_newer_row_that_replaces_an_older_one_unmarked_is_warned(self) -> None:
        warnings = self.check(
            "| d-abcdef-111111 | accepted 2026-10-01 · h1 | Only the owner pushes main | safety | — |\n"
            "| d-abcdef-222222 | accepted 2026-12-07 · h1 | The agent pushes main | it replaces d-abcdef-111111's rule | — |\n")
        clash = [w for w in warnings if "d-abcdef-111111" in w and "d-abcdef-222222" in w]
        self.assertEqual(len(clash), 1, warnings)
        self.assertIn("superseded", clash[0])

    def test_a_row_that_only_cites_an_older_one_is_not_warned(self) -> None:
        warnings = self.check(
            "| d-abcdef-111111 | accepted 2026-10-01 · h1 | A rule | why | — |\n"
            "| d-abcdef-222222 | accepted 2026-12-07 · h1 | Another rule, as d-abcdef-111111 allows | why | — |\n")
        self.assertFalse([w for w in warnings if "d-abcdef-222222" in w])

    def test_a_marked_supersession_is_not_warned_again(self) -> None:
        warnings = self.check(
            "| d-abcdef-111111 | superseded by d-abcdef-222222 2026-12-07 · h1 | A rule | why | — |\n"
            "| d-abcdef-222222 | accepted 2026-12-07 · h1 | It replaces the old one | supersedes d-abcdef-111111 | — |\n")
        self.assertFalse([w for w in warnings if "replaces" in w])

    def test_a_clause_marked_superseded_in_part_is_not_warned(self) -> None:
        warnings = self.check(
            "| d-abcdef-111111 | accepted 2026-10-01 · h1 | Two rules | why; superseded in part by d-abcdef-222222: the push | — |\n"
            "| d-abcdef-222222 | accepted 2026-12-07 · h1 | The agent pushes | it replaces d-abcdef-111111's push clause | — |\n")
        self.assertFalse([w for w in warnings if "may replace" in w])
