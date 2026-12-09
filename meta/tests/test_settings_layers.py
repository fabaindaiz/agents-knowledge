"""What each settings layer holds (`d-5ed7e8-ce1ea5`): `verify` warns on an empty local settings file, a project key
repeating the user layer's, and hooks wired both in the project and by the enabled core plugin. A `declined` entry
whose reason reads as pending gets a warning too (`d-5ed7e8-46d08d`). Every test runs on temporary folders, with a
temporary host configuration folder and user settings, never this machine's."""

from __future__ import annotations

import json
import os
from pathlib import Path
from unittest import mock

from meta.tests.support import Base, bundle, init_repo, make_bundle

B = bundle

PROJECT_HOOK = {"SessionStart": [{"hooks": [{"type": "command",
                                             "command": "python3 .agents/tools/bundle.py hook session-start"}]}]}
PLUGIN_HOOKS = {"hooks": {"SessionStart": [{"hooks": [{"type": "command",
                                                       "command": 'python3 "${CLAUDE_PLUGIN_ROOT}/bundle/tools/bundle.py" hook session-start'}]}]}}


class SettingsLayers(Base):
    def setUp(self) -> None:
        super().setUp()
        self.config = self.root / "claude"
        self.config.mkdir()
        self.user = self.root / "user-settings.json"
        env = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.config), "HOME": str(self.root / "home"),
                                           "AGENT_GUIDES_USER_SETTINGS": str(self.user)})
        env.start()
        self.addCleanup(env.stop)
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.1")
        (self.repo / ".claude").mkdir(exist_ok=True)

    def write(self, path: Path, data: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data))

    def install_plugin(self, enabled: bool | None = None) -> None:
        install = self.root / "plugin-install"
        self.write(install / "hooks/hooks.json", PLUGIN_HOOKS)
        self.write(self.config / "plugins/installed_plugins.json",
                   {"plugins": {B.PLUGIN_ID: [{"version": "0.0.1", "installPath": str(install)}]}})
        if enabled is not None:
            self.write(self.user, {"enabledPlugins": {B.PLUGIN_ID: enabled}})

    def warned(self) -> list[str]:
        return B.settings_layer_warnings(self.repo)

    def test_an_empty_local_file_is_warned(self) -> None:
        for data in ({}, {"permissions": {"allow": []}}, {"permissions": {"allow": [], "deny": []}, "env": {}}):
            with self.subTest(data=data):
                self.write(self.repo / ".claude/settings.local.json", data)
                found = self.warned()
                self.assertEqual(len(found), 1, found)
                self.assertIn("settings.local.json", found[0])

    def test_a_local_file_holding_an_entry_is_not_warned(self) -> None:
        self.write(self.repo / ".claude/settings.local.json", {"permissions": {"allow": ["Bash(make test)"]}})
        self.assertEqual(self.warned(), [])

    def test_a_project_key_repeating_the_users_is_warned(self) -> None:
        attribution = {"commit": "", "pr": ""}
        self.write(self.user, {"attribution": attribution, "model": "a"})
        self.write(self.repo / ".claude/settings.json", {"attribution": attribution, "model": "b"})
        found = self.warned()
        self.assertEqual(len(found), 1, found)
        self.assertIn("`attribution`", found[0])

    def test_hooks_wired_in_the_project_and_by_the_enabled_plugin_are_warned(self) -> None:
        self.install_plugin()
        self.write(self.repo / ".claude/settings.json", {"hooks": PROJECT_HOOK})
        found = self.warned()
        self.assertEqual(len(found), 1, found)
        self.assertIn("session-start", found[0])

    def test_hooks_a_plugin_runs_as_its_own_copy_are_not_warned(self) -> None:
        # with `--from-plugin` the project's copy yields at run time (`plugin_runs_hook`): the hook runs once
        self.install_plugin()
        flagged = json.loads(json.dumps(PLUGIN_HOOKS).replace("hook session-start", "hook session-start --from-plugin"))
        self.write(self.root / "plugin-install/hooks/hooks.json", flagged)
        self.write(self.repo / ".claude/settings.json", {"hooks": PROJECT_HOOK})
        self.assertEqual(self.warned(), [])

    def test_hooks_with_the_plugin_disabled_or_absent_are_not_warned(self) -> None:
        self.write(self.repo / ".claude/settings.json", {"hooks": PROJECT_HOOK})
        self.assertEqual(self.warned(), [])
        self.install_plugin(enabled=False)
        self.assertEqual(self.warned(), [])

    def test_verify_prints_them(self) -> None:
        self.write(self.repo / ".claude/settings.local.json", {})
        code, out = run_verify(self.repo)
        self.assertIn("settings.local.json", out)


class DeclinedPending(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.1")

    def warned(self, *entries: str) -> list[str]:
        carrier = B.read_carrier(self.repo / ".agents")
        carrier["declined"] = list(entries)
        B.write_carrier(self.repo / ".agents", carrier)
        return B.declined_pending_warnings(self.repo / ".agents")

    def test_a_reason_that_reads_as_pending_is_warned(self) -> None:
        for entry in ("skills: pending a decision on which to keep", "skills: deferred until the owner decides",
                      "skill user-walk: undecided", "skills: decide later", "skills: pendiente de decidir",
                      "skills: por decidir", "skill user-walk: diferido", "skills: lo vemos más adelante"):
            with self.subTest(entry=entry):
                found = self.warned(entry)
                self.assertEqual(len(found), 1, found)
                self.assertIn(entry, found[0])

    def test_a_reason_that_declines_is_not_warned(self) -> None:
        self.assertEqual(self.warned("skills: we keep our own", "skill user-walk: no app here"), [])


def run_verify(repo: Path) -> tuple[int, str]:
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = B.main(["verify", str(repo / ".agents")])
    return code, out.getvalue()
