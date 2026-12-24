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
        # the tests run the home's tool against a small carrier; here it stands for the carrier's own tool
        own = mock.patch.object(B, "_tool_version", return_value=None)
        own.start()
        self.addCleanup(own.stop)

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
        B.write_carrier(self.agents, {**B.read_carrier(self.agents), "declined": ["hooks: wired by hand here"]})
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        self.assertTrue(any("next release will not be offered" in line for line in lines))
        settings = self.repo / ".claude/settings.json"
        settings.write_text(json.dumps({"hooks": {"SessionStart": [{"hooks": [
            {"type": "command", "command": "python3 .agents/tools/bundle.py hook session-start --repo ."}]}]}}))
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        self.assertFalse(any("next release will not be offered" in line for line in lines))


# The plugin's copy no longer yields to the project's (`repo_wires_hook`, removed): the owner's word of 2026-12-09
# turned it round, the project's copy yields to the enabled plugin; `meta/tests/test_hooks_never_stop.py` holds it.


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


class WiringTheHooks(Base):
    """The activation writes the bundle's hooks into the carrier's own settings (`d-5ed7e8-232dd8`): beside its own
    hooks, never over them, once."""

    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        self.agents = make_bundle(self.repo, "0.0.1")
        self.settings = self.repo / ".claude/settings.json"

    def wired(self) -> dict:
        return json.loads(self.settings.read_text())["hooks"]

    def test_a_carrier_with_no_settings_gets_every_hook(self) -> None:
        added = B.wire_hooks(self.repo)
        hooks = self.wired()
        for event, name in (("SessionStart", "session-start"), ("UserPromptSubmit", "prompt"),
                            ("PreToolUse", "guard"), ("PostToolUse", "after-edit"), ("Stop", "stop")):
            commands = [h.get("command", "") for e in hooks[event] for h in e["hooks"]]
            self.assertTrue(any(f"hook {name} " in c and ".agents/tools/bundle.py" in c for c in commands), event)
        self.assertEqual(len(added), sum(len(v) for v in B.bundle_hooks(B.WIRED_TOOL).values()))
        self.assertTrue(any(h.get("type") == "prompt" for e in hooks["PostToolUse"] for h in e["hooks"]))

    def test_the_carriers_own_hooks_and_keys_stay(self) -> None:
        self.settings.parent.mkdir(parents=True)
        own = {"model": "x", "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "mine.sh"}]}],
                                       "PostToolUse": [{"matcher": "Edit", "hooks": [
                                           {"type": "prompt", "prompt": "my own judge"}]}]}}
        self.settings.write_text(json.dumps(own))
        B.wire_hooks(self.repo)
        data = json.loads(self.settings.read_text())
        self.assertEqual(data["model"], "x")
        starts = [h.get("command", "") for e in data["hooks"]["SessionStart"] for h in e["hooks"]]
        self.assertIn("mine.sh", starts)
        self.assertTrue(any("hook session-start" in c for c in starts))
        judges = [h for e in data["hooks"]["PostToolUse"] for h in e["hooks"] if h.get("type") == "prompt"]
        self.assertEqual(len(judges), 1, "a carrier with its own judge does not get a second one")

    def test_wiring_twice_adds_nothing(self) -> None:
        B.wire_hooks(self.repo)
        first = self.settings.read_text()
        self.assertEqual(B.wire_hooks(self.repo), [])
        self.assertEqual(self.settings.read_text(), first)

    def test_a_hook_the_carrier_already_wires_in_its_local_settings_is_not_added(self) -> None:
        local = self.repo / ".claude/settings.local.json"
        local.parent.mkdir(parents=True)
        local.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [
            {"type": "command", "command": "python3 x/bundle.py hook stop --repo ."}]}]}}))
        added = B.wire_hooks(self.repo)
        self.assertNotIn("Stop", self.wired())
        self.assertEqual(len(added), sum(len(v) for v in B.bundle_hooks(B.WIRED_TOOL).values()) - 1)

    def test_a_carrier_that_declines_the_hooks_is_left_alone(self) -> None:
        carrier = B.read_carrier(self.agents)
        B.write_carrier(self.agents, {**carrier, "declined": ["hooks: this repository runs its own"]})
        self.assertEqual(B.wire_hooks(self.repo), [])
        self.assertFalse(self.settings.exists())

    def test_the_activation_wires_them_and_says_so(self) -> None:
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        text = "\n".join(lines)
        self.assertIn("+ .claude/settings.json: hook session-start on SessionStart: written", text)
        self.assertNotIn("no session here starts with the bundle's hook", text)

    def test_the_plugin_and_the_wiring_run_the_same_hooks(self) -> None:
        plugin = B.bundle_hooks('"${CLAUDE_PLUGIN_ROOT}/bundle/tools/bundle.py"')
        wired = B.bundle_hooks('"$CLAUDE_PROJECT_DIR/.agents/tools/bundle.py"')
        self.assertEqual(sorted(plugin), sorted(wired))


class AnOlderReleaseWaitingOnABranch(Base):
    """A carrier whose checkout holds a release older than the tool running the hook (the machine's plugin) is not
    offered to activate that old release, which has no `activate`: it is told of the carry waiting on a branch."""

    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        self.agents = make_bundle(self.repo, "0.0.1")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "the bundle at 0.0.1")

    def test_the_waiting_carry_branch_is_named(self) -> None:
        git(self.repo, "branch", "chore/agent-guides-0.0.9")
        with mock.patch.object(B, "_tool_version", return_value="0.0.9"):
            said = B.activation_line(self.repo)
        self.assertIn("chore/agent-guides-0.0.9", said)
        self.assertNotIn("activate it now", said)

    def test_with_no_branch_it_says_the_release_is_older_than_the_tool(self) -> None:
        with mock.patch.object(B, "_tool_version", return_value="0.0.9"):
            said = B.activation_line(self.repo)
        self.assertIn("older than", said)
        self.assertNotIn("activate it now", said)


class WhereWeAreAtTheStart(Base):
    """The session start says where the work stands, from the repository's own roadmap (`d-5ed7e8-2cf493`): the
    opening of its *Where we are* section, cut short, and where to read the rest."""

    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.1")
        (self.repo / "docs").mkdir()

    def test_the_opening_of_where_we_are_is_said_with_its_file(self) -> None:
        (self.repo / "docs/roadmap.md").write_text(
            "# Roadmap\n\n## Next\n\n- other\n\n## Where we are\n\nThe parser is done; the emitter waits on a fixture.\n\n"
            "- detail one\n\n## Later\n\n- not this\n")
        said = B.where_we_are_line(self.repo)
        self.assertIn("The parser is done; the emitter waits on a fixture.", said)
        self.assertIn("docs/roadmap.md", said)
        self.assertNotIn("not this", said)

    def test_a_spanish_heading_is_read_too(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("## Dónde estamos\n\nLa versión dos está en pruebas.\n")
        self.assertIn("La versión dos está en pruebas.", B.where_we_are_line(self.repo))

    def test_a_long_section_is_cut_with_the_way_to_the_rest(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("## Where we are\n\n" + "word " * 600 + "\n")
        said = B.where_we_are_line(self.repo)
        self.assertLess(len(said), 900)
        self.assertIn("read the rest", said)

    def test_no_roadmap_says_nothing(self) -> None:
        self.assertEqual(B.where_we_are_line(self.repo), "")

    def test_a_hand_off_file_is_pointed_at(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("## Where we are\n\nState.\n")
        (self.repo / "docs/handoff.md").write_text("# Hand-off\n")
        self.assertIn("docs/handoff.md", B.where_we_are_line(self.repo))

    def test_the_session_start_carries_it(self) -> None:
        (self.repo / "docs/roadmap.md").write_text("## Where we are\n\nState here.\n")
        self.assertIn("State here.", B.hook_session_start(self.repo, {}))


class WiringReviewed(Base):
    """What the isolated review of lane A found (2026-12-08): odd settings shapes, a symlinked file, an own hook with
    no trailing space."""

    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.1")
        self.settings = self.repo / ".claude/settings.json"
        self.settings.parent.mkdir(parents=True)

    def test_an_event_that_is_not_a_list_is_left_alone(self) -> None:
        self.settings.write_text(json.dumps({"hooks": {"Stop": {"hooks": []}}}))
        added = B.wire_hooks(self.repo)
        self.assertNotIn("Stop", added)
        self.assertEqual(json.loads(self.settings.read_text())["hooks"]["Stop"], {"hooks": []})

    def test_a_symlinked_settings_file_is_not_written(self) -> None:
        outside = self.root / "elsewhere.json"
        outside.write_text("{}")
        self.settings.symlink_to(outside)
        self.assertEqual(B.wire_hooks(self.repo), [])
        self.assertEqual(outside.read_text(), "{}")

    def test_settings_that_are_not_an_object_are_not_overwritten(self) -> None:
        self.settings.write_text("[1, 2]")
        self.assertEqual(B.wire_hooks(self.repo), [])
        self.assertEqual(self.settings.read_text(), "[1, 2]")

    def test_an_own_hook_with_no_trailing_argument_counts(self) -> None:
        self.settings.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [
            {"type": "command", "command": "python3 .agents/tools/bundle.py hook stop"}]}]}}))
        self.assertNotIn("Stop", B.wire_hooks(self.repo))

    def test_the_plugin_and_the_wiring_hold_the_same_table_but_the_tool(self) -> None:
        plugin = json.dumps(B.bundle_hooks("TOOL-A")).replace("TOOL-A", "T")
        wired = json.dumps(B.bundle_hooks("TOOL-B")).replace("TOOL-B", "T")
        self.assertEqual(plugin, wired)
        self.assertIn("TOOL-A", json.dumps(B.bundle_hooks("TOOL-A")))


class ANewerCarryAfterAnActivation(Base):
    def test_an_activated_carrier_hears_of_a_newer_carry_branch(self) -> None:
        repo = init_repo(self.root / "carrier")
        agents = make_bundle(repo, "0.0.1")
        B.write_activated(agents, "0.0.1")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "base")
        git(repo, "branch", "chore/agent-guides-0.0.9")
        with mock.patch.object(B, "_tool_version", return_value="0.0.9"):
            self.assertIn("chore/agent-guides-0.0.9", B.activation_line(repo))


class TheActivationWritesTheRulesOrPrintsThem(Activation):
    """An activation that stops at the hooks leaves the half that protects files unwritten, and says nothing.

    Reported by a carrier adopting 0.0.46 (2026-12-24): the hooks went in, no `permissions` or `attribution` block
    did, and the activation reported itself complete. The aggravating case is that the agent running it is often
    the one the host forbids to write that very file — a classifier that runs *before* the file's own rules, so no
    rule in the file can grant what it already denied; four refusals in one session were measured there. A step a
    host can refuse has to survive being refused, which means it is printed, not assumed.
    """

    def settings(self) -> Path:
        return self.repo / ".claude/settings.json"

    def test_an_activation_writes_the_rules_the_method_prescribes(self) -> None:
        B.activate(self.repo)

        written = json.loads(self.settings().read_text())
        self.assertIn("attribution", written, "the trailer is a setting, not a sentence (artifact 4)")
        rules = written.get("permissions", {})
        self.assertTrue(any("SHA256SUMS" in r for r in rules.get("deny", [])),
                        "a deny goes on a file only a tool writes")
        self.assertTrue(any("settings.json" in r for r in rules.get("ask", [])),
                        "an ask goes on the guards")

    def test_an_activation_that_cannot_write_the_file_prints_it_as_the_owners_step(self) -> None:
        """The measured case: the host denies the agent its own permission file, before the file is ever read."""
        with mock.patch.object(B, "write_settings", side_effect=PermissionError("the host refused")):
            lines, _ = B.activate(self.repo)

        printed = "\n".join(lines)
        self.assertIn("!", printed, "an owner's step is marked as one, as an outdated plugin already is")
        self.assertIn("attribution", printed, "the block is printed literally, not described")
        self.assertIn("SHA256SUMS", printed)
        self.assertIn('"deny"', printed, "literally enough to paste, since the agent cannot write it")
