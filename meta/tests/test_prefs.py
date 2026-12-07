"""The owner's language preferences: asked once, stored, shown and changed with one command.

The conversation's and the questions' language describe the person, so they live per machine, outside every
repository (`d-5ed7e8-3e4701`); the documentation's language describes a repository, so it lives in its `carrier.toml`. The
session-start hook injects them in one line, or says to ask once when the conversation's is missing
(`d-5ed7e8-cd4bf8`); `bundle.py prefs` shows and sets them, under the `prefs` skill (`d-5ed7e8-ddf99b`).
"""

from __future__ import annotations

import os
import tomllib
from unittest import mock

from meta.tests.support import Base, bundle, init_repo

B = bundle


class Preferences(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        (self.repo / ".agents").mkdir()
        (self.repo / ".agents/carrier.toml").write_text('carrier = "r-abcdef"\nadopted = "2026-01-01"\n')
        config = mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": str(self.root / "config")})
        config.start()
        self.addCleanup(config.stop)

    def test_nothing_stored_reads_as_unset(self) -> None:
        self.assertEqual(B.read_prefs(self.repo), {"conversation": None, "questions": None, "documentation": None})

    def test_a_personal_preference_is_stored_outside_every_repository(self) -> None:
        B.set_pref(self.repo, "conversation", "en")
        path = self.root / "config/agent-guides/preferences.toml"
        self.assertEqual(tomllib.loads(path.read_text())["conversation"], "en")
        self.assertNotIn("conversation", (self.repo / ".agents/carrier.toml").read_text())
        other = init_repo(self.root / "other")
        self.assertEqual(B.read_prefs(other)["conversation"], "en")

    def test_the_documentation_language_is_stored_in_the_repository(self) -> None:
        B.set_pref(self.repo, "documentation", "en")
        carrier = tomllib.loads((self.repo / ".agents/carrier.toml").read_text())
        self.assertEqual(carrier["language"]["documentation"], "en")
        self.assertEqual(carrier["carrier"], "r-abcdef")
        B.set_pref(self.repo, "documentation", "es")
        text = (self.repo / ".agents/carrier.toml").read_text()
        self.assertEqual(tomllib.loads(text)["language"]["documentation"], "es")
        self.assertEqual(text.count("[language]"), 1)
        self.assertEqual(B.read_carrier(self.repo / ".agents")["language"], {"documentation": "es"})
        self.assertEqual(B.read_prefs(self.repo)["documentation"], "es")

    def test_questions_follow_the_conversation_unless_set(self) -> None:
        B.set_pref(self.repo, "conversation", "es")
        self.assertEqual(B.effective_prefs(self.repo)["questions"], "es")
        B.set_pref(self.repo, "questions", "en")
        self.assertEqual(B.effective_prefs(self.repo)["questions"], "en")

    def test_a_value_that_is_not_a_language_tag_or_an_unknown_key_is_refused(self) -> None:
        for key, value in (("conversation", "Spanish please"), ("conversation", ""), ("colour", "en")):
            with self.subTest(key=key, value=value), self.assertRaises(B.RefusedError):
                B.set_pref(self.repo, key, value)

    def test_a_language_name_is_read_as_its_tag(self) -> None:
        B.set_pref(self.repo, "conversation", "Spanish")
        self.assertEqual(B.read_prefs(self.repo)["conversation"], "es")
        B.set_pref(self.repo, "conversation", "inglés")
        self.assertEqual(B.read_prefs(self.repo)["conversation"], "en")

    def test_the_start_of_a_session_states_them_or_says_to_ask_once(self) -> None:
        line = B.prefs_line(self.repo)
        self.assertIn("ask the owner once", line)
        B.set_pref(self.repo, "conversation", "en")
        line = B.prefs_line(self.repo)
        self.assertIn("conversation: en", line)
        self.assertIn("bundle.py prefs", line)
        self.assertNotIn("ask the owner once", line)

    def test_the_session_start_hook_carries_the_line(self) -> None:
        B.set_pref(self.repo, "conversation", "en")
        self.assertIn("conversation: en", B.hook_session_start(self.repo, {}))

    def test_a_repository_without_a_carrier_file_keeps_its_documentation_unset(self) -> None:
        bare = init_repo(self.root / "bare")
        self.assertIsNone(B.read_prefs(bare)["documentation"])
        with self.assertRaises(B.RefusedError):
            B.set_pref(bare, "documentation", "en")
