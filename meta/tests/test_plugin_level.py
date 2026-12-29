"""What the session is told about the plugin it is actually running (`i-5ed7e8-2cf3f2`, `i-5ed7e8-fb52db`)."""
from __future__ import annotations

import json
from pathlib import Path
from unittest import mock

from meta.tests.support import Base, bundle, init_repo, make_bundle

B = bundle


class WhichReleaseTheSessionRuns(Base):
    """A hook this repository edits is not the hook it runs: the installed plugin wires the same events to the
    bundle inside its own release, both fire, and the stricter answer wins. The gap was invisible — nothing
    reported it and a session read its own source and believed it — and was measured once at three releases
    behind. It is reported, never failed: between a change and a cut, behind is the normal state."""

    def tree(self, held: str) -> Path:
        repo = init_repo(self.root / "r")
        make_bundle(repo, version=held)
        return repo

    def line(self, held: str, running: str | None) -> str:
        with mock.patch.object(B, "_plugin_version", return_value=running):
            return B.plugin_level_line(self.tree(held))

    def test_a_plugin_behind_the_tree_is_named_with_both_versions(self) -> None:
        said = self.line("0.0.48", "0.0.45")
        self.assertIn("0.0.45", said)
        self.assertIn("0.0.48", said)
        self.assertIn("not what a session runs", said)

    def test_a_plugin_level_with_the_tree_says_so_without_alarm(self) -> None:
        said = self.line("0.0.48", "0.0.48")
        self.assertIn("level with this tree", said)
        self.assertNotIn("Cut a release", said)

    def test_a_plugin_ahead_is_not_reported_as_behind(self) -> None:
        self.assertIn("level with this tree", self.line("0.0.48", "0.0.49"))

    def test_no_plugin_installed_says_nothing(self) -> None:
        self.assertEqual(self.line("0.0.48", None), "")

    def test_the_prefixed_skill_name_is_answered_by_the_same_line(self) -> None:
        """`i-5ed7e8-fb52db`: both copies load and neither shadows the other, so the bare name is this
        repository's own and `plugin:<name>` is the release's. What the plugin runs is what that name reads."""
        self.assertIn("plugin:<name>", self.line("0.0.48", "0.0.45"))

    def test_the_session_start_carries_it(self) -> None:
        repo = self.tree("0.0.48")
        with mock.patch.object(B, "_plugin_version", return_value="0.0.45"):
            said = B.hook_session_start(repo, {})
        self.assertIn("0.0.45", said)

    def test_it_is_said_in_a_home_too_which_is_where_it_bites(self) -> None:
        """`plugin_ref_warnings` returns early in a home, so a home was never told. A home is exactly where
        hooks are edited and where the running copy is therefore most often not the edited one."""
        repo = self.tree("0.0.48")
        (repo / ".agents/carrier.toml").write_text('carrier = "r-000000"\nupstream = ""\n')
        for rel in ("sources/bundle/tools/bundle.py", "meta/tools/release.py"):
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_text("")
        with mock.patch.object(B, "_plugin_version", return_value="0.0.45"):
            self.assertIn("0.0.45", B.plugin_level_line(repo))
