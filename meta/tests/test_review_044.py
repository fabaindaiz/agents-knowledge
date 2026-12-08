"""The fresh review of 0.0.44 before its cut (2026-12-08): five findings, each seen failing first."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from unittest import mock

from meta.tests.support import Base, bundle, init_repo
from meta.tests.test_delegate_stop_edit_hooks import carrier, launch

B = bundle


class TheDailyUpdateLogsItsRealStatus(Base):
    def test_a_failing_update_is_logged_as_failing(self) -> None:
        with mock.patch.object(B, "_schedule_log", return_value=self.root / "update.log"), \
                mock.patch.object(B, "_schedule_plugins", return_value=["ag-core@x"]):
            script = B._schedule_script("false")
        subprocess.run(["sh", "-c", script], check=False)
        last = (self.root / "update.log").read_text().strip().splitlines()[-1]
        self.assertTrue(last.endswith("exit 1"), last)


class AnotherSessionKeepsItsHeldSlots(Base):
    def test_a_launch_in_one_session_does_not_drop_another_sessions_pending_slots(self) -> None:
        repo = init_repo(self.root / "repo")
        carrier(repo, '\n[delegates]\nat_once = "2"\n')
        now = 1_000_000.0
        B.hook_delegate(repo, launch("s-1"), now=now)
        B.hook_delegate(repo, launch("s-1"), now=now)
        B.hook_delegate(repo, launch("s-2"), now=now + 1)  # another session in the same clone
        out = json.loads(B.hook_delegate(repo, launch("s-1"), now=now + 2))["hookSpecificOutput"]
        self.assertEqual(out.get("permissionDecision"), "deny")


class TheGlossaryReadsOnlyTheRequest(Base):
    def test_english_index_words_are_left_as_they_are(self) -> None:
        self.assertEqual(B._lookup_tokens("base rate todo son"), ["base", "rate", "todo", "son"])

    def test_a_spanish_request_still_reaches_the_index_terms(self) -> None:
        self.assertIn("database", B._lookup_tokens("la base de datos", request=True))

    def test_one_letter_words_do_not_make_a_request_spanish(self) -> None:
        self.assertEqual(B.lookup_language_hint("set y = x o u if no es"), "")


class TheSpareIsNeverReplacedByAnOlderRelease(Base):
    def test_an_older_tool_leaves_a_newer_spare_alone(self) -> None:
        with mock.patch.dict(os.environ, {"XDG_CACHE_HOME": str(self.root / "cache")}):
            spare = B.guard_spare()
            spare.parent.mkdir(parents=True)
            spare.write_text("# newer\n")
            (spare.parent / "VERSION").write_text("99.0.0\n")
            B.refresh_guard_spare()
            self.assertEqual(spare.read_text(), "# newer\n")

    def test_a_newer_or_equal_tool_refreshes_it(self) -> None:
        with mock.patch.dict(os.environ, {"XDG_CACHE_HOME": str(self.root / "cache")}):
            spare = B.guard_spare()
            spare.parent.mkdir(parents=True)
            spare.write_text("# older\n")
            (spare.parent / "VERSION").write_text("0.0.1\n")
            B.refresh_guard_spare()
            self.assertEqual(spare.read_bytes(), Path(B.__file__).read_bytes())


class TheStopBlocksOnlyOnARealLeak(Base):
    def test_a_warning_in_a_proposal_does_not_block(self) -> None:
        step = B.CloseStep("privacy", False, ["privacy: p.md n-of-m: a shape — a warning in a proposal, which the "
                                               "home's intake holds"]) if hasattr(B, "CloseStep") else None
        self.assertIsNotNone(step)
        self.assertFalse(B.stop_blocks([step]))

    def test_a_real_leak_blocks(self) -> None:
        step = B.CloseStep("privacy", False, ["privacy: x.md private-term: FAIL"])
        self.assertTrue(B.stop_blocks([step]))
