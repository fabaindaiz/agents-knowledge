"""What the introduction marked as pending, group A (`d-5ed7e8-ffd8c0`): the close drafts a proposal where a carrier
adapts or declines a note, warns where a gate is never seen to fail, and says whether the remote's main is protected."""

from __future__ import annotations

import json
import subprocess
from unittest import mock

from meta.tests.support import Base, bundle, git, init_repo, make_bundle

B = bundle


class ANoteAdaptedOrDeclined(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")
        self.agents = make_bundle(self.repo, "0.0.1")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "base")
        self.base = git(self.repo, "rev-parse", "HEAD").strip()

    def test_a_declined_note_in_the_range_asks_for_a_proposal(self) -> None:
        notes = self.agents / "knowledge/notes/active"
        notes.mkdir(parents=True, exist_ok=True)
        (notes / "fail-closed-defaults.md").write_text("---\nslug: x\n---\n")
        carrier = B.read_carrier(self.agents)
        B.write_carrier(self.agents, {**carrier, "declined": ["fail-closed-defaults: our boot must run without config"]})
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "decline")
        found = B.note_disagreements(self.repo, f"{self.base}..HEAD")
        self.assertEqual(len(found), 1)
        self.assertIn("fail-closed-defaults", found[0])
        self.assertIn("bundle.py propose", found[0])

    def test_nothing_changed_says_nothing(self) -> None:
        self.assertEqual(B.note_disagreements(self.repo, f"{self.base}..HEAD"), [])


class GatesNeverSeenToFail(Base):
    def test_a_carrier_without_red_check_is_warned(self) -> None:
        repo = init_repo(self.root / "carrier")
        make_bundle(repo, "0.0.1")
        self.assertTrue(any("red_check" in w for w in B.red_check_warnings(repo)))

    def test_a_carrier_with_it_is_not(self) -> None:
        repo = init_repo(self.root / "carrier")
        agents = make_bundle(repo, "0.0.1")
        B.write_carrier(agents, {**B.read_carrier(agents), "red_check": {"test": "python3 -m unittest"}})
        self.assertEqual(B.red_check_warnings(repo), [])


class TheRemotesMain(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")

    def answer(self, code: int, out: str = "") -> str:
        done = subprocess.CompletedProcess([], code, out, "")
        with mock.patch.object(B.shutil, "which", return_value="/usr/bin/gh"), \
                mock.patch.object(B.subprocess, "run", return_value=done):
            return B.main_protection(self.repo)

    def test_an_unprotected_main_is_said(self) -> None:
        self.assertIn("not protected", self.answer(1, json.dumps({"message": "Branch not protected"})))

    def test_a_protection_that_refuses_force_and_deletion_is_said(self) -> None:
        body = {"allow_force_pushes": {"enabled": False}, "allow_deletions": {"enabled": False}}
        self.assertIn("refuses a forced push and a deletion", self.answer(0, json.dumps(body)))

    def test_no_gh_says_it_could_not_ask(self) -> None:
        with mock.patch.object(B.shutil, "which", return_value=None):
            self.assertIn("not asked", B.main_protection(self.repo))
