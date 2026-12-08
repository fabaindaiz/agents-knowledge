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
