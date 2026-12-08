"""A release received is activated on offer, not by hand (`d-5ed7e8-254d5b`).

`activated` in the carrier file names the last version whose activation finished; while it is behind the version
held, the session start offers the activation, and `bundle.py activate` runs the part that needs no judgement and
prints the triage left. `--done` records it once the bundle verifies.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from unittest import mock

from meta.tests.support import Base, bundle, git, init_repo, make_bundle

B = bundle


class Activation(Base):
    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        self.agents = make_bundle(self.repo, "0.0.1")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "the bundle at 0.0.1")

    def set_version(self, version: str) -> None:
        readme = self.agents / "README.md"
        data, body = B.read_frontmatter(readme.read_text())
        data["version"] = version
        readme.write_text(B.dump_frontmatter(data) + body)

    def test_a_carrier_that_never_recorded_an_activation_is_behind(self) -> None:
        self.assertEqual(B.activation_gap(self.repo), ("0.0.1", None))

    def test_an_activation_recorded_at_the_version_held_leaves_nothing_to_offer(self) -> None:
        B.write_activated(self.agents, "0.0.1")
        self.assertIsNone(B.activation_gap(self.repo))
        self.assertNotIn("Release:", B.hook_session_start(self.repo, {}))

    def test_a_newer_release_received_is_offered_at_the_session_start(self) -> None:
        B.write_activated(self.agents, "0.0.1")
        self.set_version("0.0.2")
        self.assertEqual(B.activation_gap(self.repo), ("0.0.2", "0.0.1"))
        said = B.hook_session_start(self.repo, {})
        self.assertIn("agent-guides 0.0.2, activated at 0.0.1", said)
        self.assertIn("offer in one question to activate it", said)

    def test_the_home_is_never_offered_an_activation(self) -> None:
        B.write_carrier(self.agents, {**B.read_carrier(self.agents), "upstream": ""})
        (self.repo / "sources/bundle").mkdir(parents=True)
        self.assertIsNone(B.activation_gap(self.repo))

    def test_a_bundle_held_without_a_carrier_file_is_offered_the_bootstrap(self) -> None:
        (self.agents / "carrier.toml").unlink()
        self.assertIn("without having adopted it", B.hook_session_start(self.repo, {}))

    def test_the_triage_starts_at_the_version_git_last_held(self) -> None:
        self.set_version("0.0.2")
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, code = B.activate(self.repo)
        self.assertEqual(code, 0)
        text = "\n".join(lines)
        self.assertIn("0.0.2, activated never; the changes since 0.0.1", text)
        self.assertIn("bundle.py changelog --since 0.0.1", text)
        self.assertIn("activate --done", text)

    def test_done_records_the_version_and_keeps_the_carriers_own_text(self) -> None:
        path = self.agents / "carrier.toml"
        path.write_text("# mine, kept\n" + path.read_text() + '\n[skills]\nreview = "my-review"\n')
        with mock.patch.object(B, "verify_problems", return_value=[]):
            _, code = B.activate(self.repo, done=True)
        self.assertEqual(code, 0)
        text = path.read_text()
        self.assertTrue(text.startswith("# mine, kept\n"))
        self.assertEqual(B.read_carrier(self.agents)["activated"], "0.0.1")
        self.assertEqual(B.read_carrier(self.agents)["skills"], {"review": "my-review"})
        with mock.patch.object(B, "verify_problems", return_value=[]):
            B.activate(self.repo, done=True)
        self.assertEqual(path.read_text().count("activated ="), 1)

    def test_done_is_refused_while_the_bundle_fails_to_verify(self) -> None:
        with mock.patch.object(B, "verify_problems", return_value=["SHA256SUMS: a file changed"]):
            lines, code = B.activate(self.repo, done=True)
        self.assertEqual(code, 1)
        self.assertNotIn("activated", B.read_carrier(self.agents))
        self.assertIn("not recorded as activated", lines[-1])

    def test_a_missing_subagent_is_copied_and_a_different_one_only_named(self) -> None:
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        self.assertTrue((self.repo / ".claude/agents/knowledge-reviewer.md").is_file())
        (self.repo / ".claude/agents/knowledge-reviewer.md").write_text("mine\n")
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        self.assertTrue(any("differs from the release's" in line for line in lines))
        self.assertEqual((self.repo / ".claude/agents/knowledge-reviewer.md").read_text(), "mine\n")

    def test_activation_says_when_no_session_start_hook_would_offer_the_next_release(self) -> None:
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        self.assertTrue(any("next release will not be offered" in line for line in lines))
        settings = self.repo / ".claude/settings.json"
        settings.write_text(json.dumps({"hooks": {"SessionStart": [{"hooks": [
            {"type": "command", "command": "python3 .agents/tools/bundle.py hook session-start --repo ."}]}]}}))
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        self.assertFalse(any("next release will not be offered" in line for line in lines))


class PluginBesideTheRepositorysOwnHooks(Base):
    def test_the_plugins_copy_stays_silent_where_the_repository_wires_the_same_hook(self) -> None:
        repo = init_repo(self.root / "r")
        (repo / ".claude").mkdir()
        (repo / ".claude/settings.json").write_text(json.dumps({"hooks": {"SessionStart": [{"hooks": [
            {"type": "command", "command": "python3 .agents/tools/bundle.py hook session-start --repo ."}]}]}}))
        self.assertTrue(B.repo_wires_hook(repo, "session-start"))
        self.assertFalse(B.repo_wires_hook(repo, "guard"))
        self.assertFalse(B.repo_wires_hook(Path(B.OWN_REPO), "session-start"))


class Lineage(Base):
    def test_each_version_recorded_adds_no_blank_line(self) -> None:
        agents = make_bundle(self.root / "c", "0.0.31")
        readme = agents / "README.md"
        for version in ("0.0.31", "0.0.32", "0.0.33"):
            data, body = B.read_frontmatter(readme.read_text())
            data.update({"version": version, "home": "r-0a0a0a"})
            readme.write_text(B.dump_frontmatter(data) + body)
            B.record_lineage(agents, today="2026-12-08")
        text = (agents / "carrier.toml").read_text()
        self.assertNotIn("\n\n]", text)
        self.assertEqual(len(B.read_carrier(agents)["lineage"]), 3)
