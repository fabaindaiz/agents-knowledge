"""Rules a carrier kept from an older release, which narrow the current authorization boundary, are warned of
(`d-5ed7e8-d0c281`); so is a carrier whose sessions do not start with the bundle's hook (`d-5ed7e8-ffd8c0`)."""

from __future__ import annotations

import json
import os
from unittest import mock

from meta.tests.support import Base, bundle, init_repo, make_bundle

B = bundle


class StaleRules(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.1")
        (self.repo / "docs").mkdir()

    def warned(self, text: str, name: str = "CLAUDE.md") -> list[str]:
        (self.repo / name).write_text(text)
        return B.stale_rule_warnings(self.repo)

    def test_each_older_phrasing_is_warned_with_its_line(self) -> None:
        for text in ("- **Nothing is committed unless asked.** Offer commits.",
                     "Commit only when the user asks.",
                     "Merge into `main` (a fast-forward) and push only when the user asks.",
                     "Commitea solo cuando el usuario lo pida.",
                     "Updates arrive only through `prompt-update.md`, pasted by the owner.",
                     "Ask before any structural change.",
                     "Pregunta antes de cambios estructurales."):
            with self.subTest(text=text):
                found = self.warned("# Rules\n\n" + text + "\n")
                self.assertEqual(len(found), 1, found)
                self.assertIn("CLAUDE.md:3", found[0])

    def test_a_decisions_log_is_read_too(self) -> None:
        self.assertTrue(self.warned("| d-1 | accepted | Commit only when the user asks | x | - |\n", "docs/decisions.md"))

    def test_a_rule_kept_on_purpose_is_not_warned(self) -> None:
        self.assertEqual(self.warned("Commit only when the user asks. <!-- stale-allow: this repository's owner reviews each -->\n"), [])

    def test_the_current_rule_is_not_warned(self) -> None:
        self.assertEqual(self.warned("Commit on a branch without asking; merge after the gate and a review.\n"), [])

    def test_spanish_phrasings_are_warned_too(self) -> None:
        for text in ("No hagas commit sin que te lo pida.",
                     "Solo commitear cuando el usuario lo pida.",
                     "No commitees nada sin permiso del dueño.",
                     "Pregunta antes de commitear.",
                     "Pide permiso antes de hacer un commit.",
                     "No hagas push.",
                     "No hagas merge a main sin preguntar.",
                     "Pregunta antes de hacer push a main."):
            with self.subTest(text=text):
                found = self.warned("# Reglas\n\n" + text + "\n")
                self.assertEqual(len(found), 1, found)
                self.assertIn("CLAUDE.md:3", found[0])

    def test_a_spanish_line_that_only_mentions_commits_is_not_warned(self) -> None:
        for text in ("Los commits siguen Conventional Commits y van en una rama; corre el gate antes de cada commit.",
                     "Haz commit y push de la rama cuando el gate pase.",
                     "No hagas push --force a main: es del dueño."):
            with self.subTest(text=text):
                self.assertEqual(self.warned(text + "\n"), [])

    def test_a_row_another_row_supersedes_is_not_warned(self) -> None:
        log = ("| Id | Status | Decision | Why | Enforced in |\n|---|---|---|---|---|\n"
               "| d-aaaaaa-000001 | superseded by d-aaaaaa-000002 2026-10-01 · h1 | Commit only when the user asks | x | - |\n"
               "| d-aaaaaa-000002 | accepted 2026-12-01 · h1 | Commit on a branch without asking | supersedes d-aaaaaa-000001 (removed: commit only when the user asks) | - |\n")
        self.assertEqual(self.warned(log, "docs/decisions.md"), [])

    def test_a_row_superseded_in_part_or_narrowed_is_not_warned(self) -> None:
        for older_why, newer_why in (("superseded in part by d-aaaaaa-000002: the commits", "commits on a branch"),
                                     ("x", "narrowing d-aaaaaa-000001: commits on a branch without asking"),
                                     ("x", "narrows `d-aaaaaa-000001` to the push of main")):
            with self.subTest(older=older_why, newer=newer_why):
                log = ("| Id | Status | Decision | Why | Enforced in |\n|---|---|---|---|---|\n"
                       f"| d-aaaaaa-000001 | accepted 2026-10-01 · h1 | Commit only when the user asks | {older_why} | - |\n"
                       f"| d-aaaaaa-000002 | accepted 2026-12-01 · h1 | Commit on a branch without asking | {newer_why} | - |\n")
                self.assertEqual(self.warned(log, "docs/decisions.md"), [])

    def test_a_live_row_no_other_row_replaces_is_still_warned(self) -> None:
        log = ("| Id | Status | Decision | Why | Enforced in |\n|---|---|---|---|---|\n"
               "| d-aaaaaa-000001 | accepted 2026-10-01 · h1 | Commit only when the user asks | x | - |\n"
               "| d-aaaaaa-000002 | accepted 2026-12-01 · h1 | Tests assert behaviour | mentions d-aaaaaa-000001 only | - |\n")
        found = self.warned(log, "docs/decisions.md")
        self.assertEqual(len(found), 1, found)
        self.assertIn("docs/decisions.md:3", found[0])


class SessionStartNotWired(Base):
    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.1")

    def test_a_carrier_without_the_hook_is_told_how_to_wire_it(self) -> None:
        found = B.hook_wiring_warnings(self.repo)
        self.assertEqual(len(found), 1)
        self.assertIn("bundle.py activate", found[0])

    def test_a_wired_carrier_is_not_warned(self) -> None:
        B.wire_hooks(self.repo)
        self.assertEqual(B.hook_wiring_warnings(self.repo), [])
