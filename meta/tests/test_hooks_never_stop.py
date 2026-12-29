"""The hooks never stop an autonomous session (the owner, 2026-12-09): the stop never blocks, neither by failing nor
by waiting; it runs only the close's quick checks, under a cap of its own, and whatever happens to them exits
cleanly with at most one line naming the full command. Every limit in the generated wiring is chosen from what the
hook costs and what the host does on expiry, and stated with its reason."""

from __future__ import annotations

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys
import time
from pathlib import Path
from unittest import mock

from meta.tests.support import ROOT, Base, bundle, init_repo

B = bundle
TOOL = ROOT / "sources/bundle/tools/bundle.py"
HOST_DEFAULT_S = 600  # the host's limit for a command hook that states none
PLUGIN_TOOL = '"${CLAUDE_PLUGIN_ROOT}/bundle/tools/bundle.py"'


def carrier(repo: Path, extra: str = "") -> None:
    (repo / ".agents").mkdir(exist_ok=True)
    (repo / ".agents/carrier.toml").write_text('carrier = "r-abcdef"\n' + extra)


class TheStopNeverBlocks(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        carrier(self.repo)

    def test_a_real_leak_warns_and_lets_the_session_end(self) -> None:
        out = B.hook_output("stop", B.hook_stop(self.repo, {"session_id": "s"},
                                                lambda: [B.CloseStep("verify", True, ("privacy: a.md email: x",))]))
        data = json.loads(out)
        self.assertNotIn("decision", data)
        self.assertIn("privacy", data["systemMessage"])

    def test_checks_that_raise_end_in_one_line_naming_the_close(self) -> None:
        def broken() -> list:
            raise RuntimeError("a tool that does not parse\nsecond line")
        data = json.loads(B.hook_stop(self.repo, {"session_id": "s"}, broken))
        self.assertNotIn("decision", data)
        self.assertEqual(len(data["systemMessage"].splitlines()), 1)
        self.assertIn("bundle.py close", data["systemMessage"])

    def test_it_caps_its_own_work_and_says_so_in_one_line(self) -> None:
        with mock.patch.object(B, "STOP_BUDGET_S", 0.3):
            started = time.monotonic()
            data = json.loads(B.hook_stop(self.repo, {"session_id": "s"}, lambda: time.sleep(3) or []))
            spent = time.monotonic() - started
        self.assertLess(spent, 2)
        self.assertNotIn("decision", data)
        self.assertEqual(len(data["systemMessage"].splitlines()), 1)
        self.assertIn("bundle.py close", data["systemMessage"])

    def test_a_seen_file_that_cannot_be_written_does_not_fail_it(self) -> None:
        with mock.patch.object(B, "_stop_seen_file", return_value=self.root / "no-such-dir-file" / "x" / "seen.json"), \
                mock.patch.object(Path, "write_text", side_effect=OSError("read-only")):
            data = json.loads(B.hook_stop(self.repo, {"session_id": "s"},
                                          lambda: [B.CloseStep("trailers", True, ("one",))]))
        self.assertIn("trailers", data["systemMessage"])


class TheStopRunsOnlyQuickChecks(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        carrier(self.repo)

    def test_it_reads_no_file_scan_no_transcript_and_no_forge(self) -> None:
        def slow(*a: object, **k: object) -> object:
            raise AssertionError("the stop ran a check the close and the gate own")
        with mock.patch.object(B, "verify_problems", side_effect=slow), \
                mock.patch.object(B, "privacy_check", side_effect=slow), \
                mock.patch.object(B, "memory_report", side_effect=slow), \
                mock.patch.object(B, "delegates_step", side_effect=slow), \
                mock.patch.object(B, "questions_asked", side_effect=slow), \
                mock.patch.object(B, "handoffs", side_effect=slow), \
                mock.patch.object(B, "main_protection", side_effect=slow), \
                mock.patch.object(B, "red_check", side_effect=slow), \
                mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "s"}):
            out = B.hook_stop(self.repo, {"session_id": "s"})
        self.assertNotIn("AssertionError", out)
        self.assertNotIn("could not", out)

    def test_the_close_still_runs_them_all(self) -> None:
        with mock.patch.object(B, "verify_problems", return_value=[]):
            names = {s.name for s in B.close_report(self.repo)}
        self.assertTrue({"verify", "memory", "delegates", "the forge", "red-check"} <= names)


class TheHookCommandNeverExitsNonZero(Base):
    def run_hook(self, *args: str, stdin: str = "{}") -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(TOOL), "hook", *args], input=stdin, capture_output=True, text=True)

    def test_an_event_this_tool_does_not_know_exits_cleanly(self) -> None:
        repo = init_repo(self.root / "repo")
        done = self.run_hook("pre-compact", "--repo", str(repo))
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_an_option_this_tool_does_not_know_exits_cleanly(self) -> None:
        repo = init_repo(self.root / "repo")
        done = self.run_hook("stop", "--fast", "--repo", str(repo))
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_a_refusal_before_the_hook_runs_exits_cleanly(self) -> None:
        repo = init_repo(self.root / "repo")
        carrier(repo)
        out = io.StringIO()
        with mock.patch.object(B, "plugin_runs_hook", side_effect=B.RefusedError("carrier.toml does not parse")), \
                mock.patch.object(sys, "stdin", io.StringIO("{}")), contextlib.redirect_stdout(out):
            code = B.main(["hook", "stop", "--repo", str(repo)])
        self.assertEqual(code, 0)
        self.assertNotIn("block", out.getvalue())

    def test_an_interpreter_too_old_exits_cleanly_with_one_line(self) -> None:
        for event, clean in (("stop", True), ("session-start", True), ("guard", False)):
            with self.subTest(event=event):
                out = io.StringIO()
                with mock.patch.object(sys, "version_info", (3, 9, 0)), \
                        mock.patch.object(sys, "argv", [str(TOOL), "hook", event, "--repo", "."]), \
                        contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()), \
                        self.assertRaises(SystemExit) as raised:
                    runpy.run_path(str(TOOL), run_name="__main__")
                code = raised.exception.code
                if clean:  # a guard must not pass a command unchecked: it fails, and its wiring asks
                    self.assertIn(code, (0, None))
                    self.assertEqual(len(out.getvalue().strip().splitlines()), 1)
                    self.assertIn("systemMessage", json.loads(out.getvalue()))
                else:
                    self.assertNotIn(code, (0, None))


class TheWiringLimits(Base):
    def commands(self) -> list[tuple[str, dict]]:
        return [(event, h) for event, entries in B.bundle_hooks("T").items() for e in entries for h in e["hooks"]
                if h.get("type") == "command"]

    @staticmethod
    def name(hook: dict) -> str:
        return hook["command"].split(" hook ", 1)[1].split()[0]

    def test_each_limit_is_the_one_its_reason_states(self) -> None:
        for event, hook in self.commands():
            with self.subTest(event=event, hook=self.name(hook)):
                limit, reason = B.HOOK_LIMITS[self.name(hook)]
                self.assertEqual(hook.get("timeout"), limit)
                self.assertGreater(len(reason), 20)

    def test_no_limit_equals_or_passes_the_host_default(self) -> None:
        for event, hook in self.commands():
            self.assertLess(hook.get("timeout", 0), HOST_DEFAULT_S)

    def test_the_self_capping_hooks_have_no_host_limit(self) -> None:
        for event, hook in self.commands():
            if self.name(hook) in ("stop", "after-edit"):
                self.assertNotIn("timeout", hook)

    def test_every_limit_and_budget_is_generous(self) -> None:
        # the owner, 2026-12-09: no command fails on a timeout; a limit only bounds a hang, far above the cost under load
        for event, hook in self.commands():
            if "timeout" in hook:
                self.assertGreaterEqual(hook["timeout"], 60, self.name(hook))
        judge = [h for es in B.bundle_hooks("T").values() for e in es for h in e["hooks"] if h.get("type") == "prompt"]
        self.assertTrue(judge and all(h["timeout"] >= 60 for h in judge))
        self.assertGreaterEqual(B.GUARD_BUDGET, 45)
        self.assertLess(B.GUARD_BUDGET, B.HOOK_LIMITS["guard"][0])
        self.assertGreaterEqual(B.STOP_BUDGET_S, 30)
        self.assertGreaterEqual(B.AFTER_EDIT_BUDGET_S, 120)

    def test_a_hook_that_cannot_start_exits_cleanly_with_one_line(self) -> None:
        for event, hook in self.commands():
            if self.name(hook) == "guard":
                continue  # the guard asks instead (`d-5ed7e8-ca4f26`), tested with the guard
            with self.subTest(hook=self.name(hook)):
                broken = hook["command"].replace("python3", "false", 1)
                done = subprocess.run(["sh", "-c", broken], capture_output=True, text=True,
                                      env={**os.environ, "CLAUDE_PROJECT_DIR": str(self.root)})
                self.assertEqual(done.returncode, 0)
                self.assertEqual(len(done.stdout.strip().splitlines()), 1)
                if self.name(hook) == "edit":
                    # A judged guard carries no blanket `ask` rule, so a tool that cannot start must answer one
                    # itself; a message would leave the edit ungated (`d-5ed7e8-c525eb`).
                    said = json.loads(done.stdout)["hookSpecificOutput"]
                    self.assertEqual(said["permissionDecision"], "ask")
                    self.assertIn("could not start", said["permissionDecisionReason"])
                    continue
                message = json.loads(done.stdout)["systemMessage"]
                self.assertIn("bundle.py close" if self.name(hook) == "stop" else "bundle.py", message)


class TheAfterEditCapsItsChecks(Base):
    def test_a_declared_check_past_the_budget_is_named_in_one_line(self) -> None:
        repo = init_repo(self.root / "repo")
        carrier(repo, '[hooks]\nafter_edit = ["sleep 5"]\n')
        edited = repo / "notes.txt"
        edited.write_text("plain\n")
        with mock.patch.object(B, "AFTER_EDIT_BUDGET_S", 0.3):
            started = time.monotonic()
            out = B.hook_after_edit(repo, {"tool_input": {"file_path": str(edited)}})
            spent = time.monotonic() - started
        self.assertLess(spent, 3)
        self.assertIn("`sleep 5`", out)
        self.assertIn("run it yourself", out)

    def test_one_deadline_bounds_every_check_and_names_those_it_skipped(self) -> None:
        # the review of 2026-12-09: 120 s per check and no total let the host's 600 s default cancel the hook
        repo = init_repo(self.root / "repo")
        carrier(repo, '[hooks]\nafter_edit = ["sleep 60", "echo second", "echo third"]\n')
        edited = repo / "notes.txt"
        edited.write_text("plain\n")
        with mock.patch.object(B, "AFTER_EDIT_DEADLINE_S", 0.5):
            started = time.monotonic()
            out = B.hook_after_edit(repo, {"tool_input": {"file_path": str(edited)}})
            spent = time.monotonic() - started
        self.assertLess(spent, 30)  # the 60 s check was cut: a bound far from the sleep, so machine load cannot fail it
        self.assertIn("`sleep 60`", out)
        self.assertIn("`echo second`", out)
        self.assertIn("`echo third`", out)
        self.assertIn("not run", out)
        self.assertGreaterEqual(B.AFTER_EDIT_DEADLINE_S, 300)


class TheProjectCopyYieldsToThePlugin(Base):
    """`activate --wire` and the enabled core plugin both wire the bundle's hooks; at run time the project's copy
    exits at once when the plugin runs the same hook on the same event (the owner, 2026-12-09), and runs whenever the
    plugin's state cannot be read."""

    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        carrier(self.repo)
        self.config = self.root / "config"
        self.install = self.root / "plugin"
        (self.install / "hooks").mkdir(parents=True)
        (self.install / "hooks/hooks.json").write_text(json.dumps({"hooks": B.bundle_hooks(PLUGIN_TOOL, from_plugin=True)}))
        (self.config / "plugins").mkdir(parents=True)
        self.registry({"scope": "user", "installPath": str(self.install)})
        (self.config / "settings.json").write_text(json.dumps({"enabledPlugins": {B.PLUGIN_ID: True}}))
        env = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.config)})
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop(B.USER_SETTINGS_ENV, None)
        own = mock.patch.object(B, "_tool_version", return_value="0.0.45")
        own.start()
        self.addCleanup(own.stop)

    def registry(self, *entries: dict) -> None:
        # newer than the tool's 0.0.45 by default: a tie is its own case, below
        entries = tuple({"version": "0.0.46", **e} for e in entries)
        (self.config / "plugins/installed_plugins.json").write_text(json.dumps({"plugins": {B.PLUGIN_ID: list(entries)}}))

    def test_an_older_plugin_than_the_project_is_not_deferred_to(self) -> None:
        # the review of 2026-12-09: the project's copy yields only to a plugin newer than itself
        self.registry({"scope": "user", "installPath": str(self.install), "version": "0.0.44"})
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))
        self.registry({"scope": "user", "installPath": str(self.install), "version": "0.0.46"})
        self.assertTrue(B.plugin_runs_hook(self.repo, "Stop", "stop"))
        self.registry({"scope": "user", "installPath": str(self.install), "version": "not-a-version"})
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))

    def test_a_plugin_at_the_same_version_does_not_take_the_hook_from_the_tree(self) -> None:
        """A tree declares the version it was last released at, and holds everything written since. Seen
        2026-12-29: the plugin was brought level with the tree and every hook written that day went silent,
        the guard's own log among them, with nothing to say so. A tie goes to the copy that may be newer."""
        self.registry({"scope": "user", "installPath": str(self.install), "version": "0.0.45"})
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))

    def test_the_copy_that_answers_is_never_the_older_one_on_any_hook(self) -> None:
        """The property, enumerated rather than recalled (`two-doors-are-not-a-guard`). Two copies of every
        hook are wired, and which one answers is settled in a third place neither copy's author sees. So the
        rule is stated once and checked over the whole matrix: for every hook, on every event it is wired to,
        with the plugin older, level with or newer than the tree, **the copy that answers is the newest one
        available**. Today's defect — a level plugin silencing a day of work in the tree — is one cell of it,
        and a hook added later is covered without anyone remembering to come back."""
        for event, name, _ in B._plugin_hooks(self.repo, B._settings_files(self.repo)):
            for version, plugin_answers in (("0.0.44", False), ("0.0.45", False), ("0.0.46", True)):
                with self.subTest(hook=name, event=event, plugin=version):
                    self.registry({"scope": "user", "installPath": str(self.install), "version": version})
                    self.assertEqual(B.plugin_runs_hook(self.repo, event, name), plugin_answers,
                                     f"{name} on {event}: the plugin is {version} and the tree 0.0.45")

    def test_every_hook_the_tool_has_is_covered_by_that_matrix(self) -> None:
        """The other half: a property over a list proves nothing about what the list leaves out. Every hook
        the tool can run is wired by `bundle_hooks`, so the matrix above reaches all of them; a hook added to
        `HOOKS` and not wired fails here rather than silently falling outside the enumeration."""
        wired = {name for _, name, _ in B._plugin_hooks(self.repo, B._settings_files(self.repo))}
        self.assertEqual(set(B.HOOKS) - wired, set(), "a hook the tool runs that no wiring names")

    def test_the_plugin_runs_each_hook_it_wires_on_its_event(self) -> None:
        for host_event, name in (("Stop", "stop"), ("PreToolUse", "guard"), ("SubagentStart", "delegate"),
                                 ("SessionStart", "session-start"), ("PostToolUse", "after-edit")):
            with self.subTest(name=name):
                self.assertTrue(B.plugin_runs_hook(self.repo, host_event, name))
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "guard"))

    def test_the_project_copy_runs_when_the_plugin_is_not_enabled(self) -> None:
        (self.config / "settings.json").write_text("{}")
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))
        (self.config / "settings.json").write_text(json.dumps({"enabledPlugins": {B.PLUGIN_ID: True}}))
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude/settings.local.json").write_text(json.dumps({"enabledPlugins": {B.PLUGIN_ID: False}}))
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))

    def test_the_project_copy_runs_when_the_plugin_state_cannot_be_read(self) -> None:
        (self.config / "plugins/installed_plugins.json").write_text("not json")
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))
        self.registry({"scope": "project", "projectPath": str(self.root / "elsewhere"), "installPath": str(self.install)})
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))
        self.registry({"scope": "user", "installPath": str(self.root / "gone")})
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))

    def test_an_older_plugin_that_would_yield_back_is_not_trusted(self) -> None:
        old = {"hooks": B.bundle_hooks(PLUGIN_TOOL)}  # no --from-plugin: an older copy, which itself yields to the project
        (self.install / "hooks/hooks.json").write_text(json.dumps(old))
        self.assertFalse(B.plugin_runs_hook(self.repo, "Stop", "stop"))

    def run_main(self, *args: str, event: dict | None = None) -> tuple[int, str]:
        out = io.StringIO()
        with mock.patch.object(sys, "stdin", io.StringIO(json.dumps(event or {}))), contextlib.redirect_stdout(out):
            code = B.main(["hook", *args, "--repo", str(self.repo)])
        return code, out.getvalue()

    def test_the_project_copy_exits_silently_and_the_plugin_copy_speaks(self) -> None:
        event = {"hook_event_name": "SessionStart", "session_id": "s"}
        self.assertEqual(self.run_main("session-start", event=event), (0, ""))
        code, out = self.run_main("session-start", "--from-plugin", event=event)
        self.assertEqual(code, 0)
        self.assertIn("Situation", out)

    def test_without_the_plugin_the_project_copy_speaks(self) -> None:
        (self.config / "settings.json").write_text("{}")
        code, out = self.run_main("session-start", event={"hook_event_name": "SessionStart"})
        self.assertEqual(code, 0)
        self.assertIn("Situation", out)

    def test_the_plugin_table_marks_every_command_and_the_project_table_none(self) -> None:
        def commands(table: dict) -> list[str]:
            return [h["command"] for es in table.values() for e in es for h in e["hooks"] if "command" in h]
        self.assertTrue(all(" --from-plugin" in c.split(" || ")[0]
                            for c in commands(B.bundle_hooks("T", from_plugin=True))))
        self.assertFalse(any("--from-plugin" in c for c in commands(B.bundle_hooks("T"))))
        from meta.tests.support import release
        self.assertIn("--from-plugin", json.dumps(release()._core_hooks()))


class TheWiringKeepsACarriersOwnHook(Base):
    """`p-81358017b5`: a carrier that wraps the bundle's stop hook in its own command keeps it; the activation's
    wiring neither writes the bundle's command back beside it nor over it, and honours an `adapted` or `declined`
    entry naming the hook (`d-5ed7e8-232dd8`: beside its own hooks, never over them)."""

    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        from meta.tests.support import make_bundle
        self.agents = make_bundle(self.repo, "0.0.1")
        self.settings = self.repo / ".claude/settings.json"
        self.settings.parent.mkdir(parents=True, exist_ok=True)

    def stop_commands(self) -> list[str]:
        hooks = json.loads(self.settings.read_text())["hooks"]
        return [h.get("command", "") for e in hooks.get("Stop", []) for h in e["hooks"]]

    def test_a_wrapper_that_runs_the_bundles_stop_is_the_carriers_own(self) -> None:
        wrapper = self.repo / ".claude/hooks/stop_warn.py"
        wrapper.parent.mkdir(parents=True)
        wrapper.write_text("import subprocess, sys\n"
                           "subprocess.run([sys.executable, '.agents/tools/bundle.py', 'hook', 'stop', '--repo', '.'])\n")
        own = 'python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/stop_warn.py"'
        self.settings.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [{"type": "command", "command": own}]}]}}))
        added = B.wire_hooks(self.repo)
        self.assertNotIn("Stop", added)
        self.assertEqual(self.stop_commands(), [own])

    def test_an_adapted_or_declined_entry_naming_the_hook_is_honoured(self) -> None:
        for key in ("adapted", "declined"):
            with self.subTest(key=key):
                self.settings.write_text("{}")
                B.write_carrier(self.agents, {**B.read_carrier(self.agents), "adapted": [], "declined": [],
                                              key: ["hook stop: wrapped by this repository, warns, no limit"]})
                added = B.wire_hooks(self.repo)
                self.assertNotIn("Stop", added)
                self.assertIn("SessionStart", added)
                self.assertEqual(self.stop_commands(), [])

    def test_a_script_that_only_mentions_the_hook_is_not_a_wrapper(self) -> None:
        # the review of 2026-12-09: a comment naming the hook made the bundle's stop hook never be added
        script = self.repo / ".claude/hooks/notify.py"
        script.parent.mkdir(parents=True)
        script.write_text("# notify when the claude hook: stop fires\nprint('done')\n")
        own = 'python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/notify.py"'
        self.settings.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [{"type": "command", "command": own}]}]}}))
        self.assertIn("Stop", B.wire_hooks(self.repo))
        self.assertEqual(len(self.stop_commands()), 2)

    def test_an_unrelated_stop_command_still_gets_the_bundles_beside_it(self) -> None:
        self.settings.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "echo done"}]}]}}))
        self.assertIn("Stop", B.wire_hooks(self.repo))
        self.assertEqual(len(self.stop_commands()), 2)


class TheWiringRefreshesWhatAnEarlierReleaseWrote(Base):
    """A hook entry exactly as an earlier release's `activate --wire` wrote it (its command and its limit) takes the
    current command and limit; any other limit or command is the carrier's choice and stays (`p-81358017b5`)."""

    OLD = 'python3 "$CLAUDE_PROJECT_DIR/.agents/tools/bundle.py" hook {} --repo "$CLAUDE_PROJECT_DIR"'

    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        from meta.tests.support import make_bundle
        make_bundle(self.repo, "0.0.1")
        self.settings = self.repo / ".claude/settings.json"
        self.settings.parent.mkdir(parents=True, exist_ok=True)

    def wire(self, hooks: dict) -> dict:
        self.settings.write_text(json.dumps({"hooks": hooks}))
        B.wire_hooks(self.repo)
        return json.loads(self.settings.read_text())["hooks"]

    @staticmethod
    def find(hooks: dict, event: str, name: str) -> list[dict]:
        return [h for e in hooks.get(event, []) for h in e["hooks"] if f" hook {name} " in h.get("command", "")]

    def test_an_earlier_releases_entry_takes_the_current_limit_and_command(self) -> None:
        hooks = self.wire({
            "Stop": [{"hooks": [{"type": "command", "command": self.OLD.format("stop"), "timeout": 60,
                                 "statusMessage": "The close's checks"}]}],
            "PostToolUse": [{"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [
                {"type": "command", "command": self.OLD.format("after-edit"), "timeout": 120}]}],
            "SessionStart": [{"hooks": [{"type": "command", "command": self.OLD.format("session-start"), "timeout": 20}]}],
            "UserPromptSubmit": [{"hooks": [{"type": "command", "command": self.OLD.format("prompt") + " --from-plugin",
                                             "timeout": 20}]}]})
        for event, name in (("Stop", "stop"), ("PostToolUse", "after-edit"), ("SessionStart", "session-start"),
                            ("UserPromptSubmit", "prompt")):
            with self.subTest(name=name):
                found = self.find(hooks, event, name)
                self.assertEqual(len(found), 1)  # refreshed in place, not added beside
                limit = B.HOOK_LIMITS[name][0]
                self.assertEqual(found[0].get("timeout"), limit)
                self.assertEqual(found[0]["command"], self.OLD.format(name) + B.hook_fallback(name))
        self.assertEqual(self.find(hooks, "Stop", "stop")[0]["statusMessage"], "The close's checks")

    def test_a_limit_no_release_wrote_is_the_carriers_and_stays(self) -> None:
        hooks = self.wire({"Stop": [{"hooks": [{"type": "command", "command": self.OLD.format("stop"), "timeout": 300}]}]})
        found = self.find(hooks, "Stop", "stop")
        self.assertEqual([(h["command"], h.get("timeout")) for h in found], [(self.OLD.format("stop"), 300)])

    def test_a_command_that_differs_is_the_carriers_and_stays(self) -> None:
        own = self.OLD.format("stop") + " || true"
        hooks = self.wire({"Stop": [{"hooks": [{"type": "command", "command": own, "timeout": 60}]}]})
        self.assertEqual([(h["command"], h.get("timeout")) for h in self.find(hooks, "Stop", "stop")], [(own, 60)])

    def test_the_judge_written_with_an_earlier_limit_takes_the_current_one(self) -> None:
        judge = {"type": "prompt", "model": "claude-haiku-5-5", "timeout": 30, "continueOnBlock": True,
                 "prompt": B.JUDGE_PROMPT}
        hooks = self.wire({"PostToolUse": [{"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [judge]}]})
        judges = [h for e in hooks["PostToolUse"] for h in e["hooks"] if h.get("type") == "prompt"]
        self.assertEqual([h["timeout"] for h in judges], [B.JUDGE_LIMIT])

    def test_the_judge_refreshed_is_reported(self) -> None:
        # the second review of 2026-12-09: the refresh happened and the report said nothing of it
        judge = {"type": "prompt", "model": "claude-haiku-5-5", "timeout": 30, "continueOnBlock": True,
                 "prompt": B.JUDGE_PROMPT}
        self.settings.write_text(json.dumps({"hooks": {"PostToolUse": [
            {"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [judge]}]}}))
        report: list[str] = []
        B.wire_hooks(self.repo, report)
        self.assertIn(f"judge prompt on PostToolUse: refreshed, its limit to {B.JUDGE_LIMIT} s", report)

    def activate(self) -> str:
        with mock.patch.object(B, "verify_problems", return_value=[]):
            lines, _ = B.activate(self.repo)
        return "\n".join(lines)

    def test_a_plain_activation_refreshes_an_old_stop_entry(self) -> None:
        # the owner, 2026-12-09: a release's changes are always attempted at the activation, never only on request
        self.settings.write_text(json.dumps({"hooks": {"Stop": [{"hooks": [
            {"type": "command", "command": self.OLD.format("stop"), "timeout": 60}]}]}}))
        out = self.activate()
        hooks = json.loads(self.settings.read_text())["hooks"]
        self.assertNotIn("timeout", self.find(hooks, "Stop", "stop")[0])
        self.assertIn("hook stop on Stop: refreshed", out)

    def test_the_activation_says_what_it_did_with_each_hook(self) -> None:
        from meta.tests.support import bundle as _
        B.write_carrier(self.repo / ".agents", {**B.read_carrier(self.repo / ".agents"),
                                                "declined": ["hook prompt: this repository routes its own requests"]})
        own = 'python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/stop_warn.py"'
        wrapper = self.repo / ".claude/hooks/stop_warn.py"
        wrapper.parent.mkdir(parents=True)
        wrapper.write_text("run(['bundle.py', 'hook', 'stop'])\n")
        self.settings.write_text(json.dumps({"hooks": {
            "Stop": [{"hooks": [{"type": "command", "command": own}]}],
            "SessionStart": [{"hooks": [{"type": "command", "command": self.OLD.format("session-start") + " || true",
                                         "timeout": 20}]}]}}))
        out = self.activate()
        self.assertIn("hook prompt on UserPromptSubmit: kept, the carrier file's declined "
                      "\"hook prompt: this repository routes its own requests\"", out)
        self.assertIn("hook stop on Stop: kept, the repository's own command runs it", out)
        self.assertIn("hook session-start on SessionStart: kept, the repository's own command or limit", out)
        self.assertIn("hook guard on PreToolUse: written", out)

    def test_a_carrier_declining_every_hook_is_told_so(self) -> None:
        B.write_carrier(self.repo / ".agents", {**B.read_carrier(self.repo / ".agents"),
                                                "declined": ["hooks: wired by hand here"]})
        self.assertIn("the bundle's hooks: kept, the carrier file's declined \"hooks: wired by hand here\"",
                      self.activate())

    def test_a_refreshed_entry_is_left_alone_the_next_time(self) -> None:
        first = self.wire({"Stop": [{"hooks": [{"type": "command", "command": self.OLD.format("stop"), "timeout": 60}]}]})
        before = self.settings.read_text()
        B.wire_hooks(self.repo)
        self.assertEqual(self.settings.read_text(), before)
        self.assertNotIn("timeout", self.find(first, "Stop", "stop")[0])
