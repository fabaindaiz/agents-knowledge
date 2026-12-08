"""The guard keeps running when its own file cannot start (2026-12-08: a merge left conflict markers in the
repository's copy of the tool, and every command was asked of the owner with a reason that blamed the interpreter).
It keeps a copy of the last version that ran, and the wired command falls back to it before asking."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from unittest import mock

from meta.tests.support import Base, bundle, init_repo

B = bundle
TOOL = Path(B.__file__)


class TheSpareCopy(Base):
    def setUp(self) -> None:
        super().setUp()
        cache = mock.patch.dict(os.environ, {"XDG_CACHE_HOME": str(self.root / "cache")})
        cache.start()
        self.addCleanup(cache.stop)
        self.repo = init_repo(self.root / "repo")

    def test_a_guard_that_ran_leaves_its_copy(self) -> None:
        B.refresh_guard_spare()
        spare = B.guard_spare()
        self.assertTrue(spare.is_file())
        self.assertEqual(spare.read_bytes(), TOOL.read_bytes())

    def test_the_wired_command_falls_back_to_the_copy_when_the_tool_does_not_parse(self) -> None:
        B.refresh_guard_spare()
        broken = self.repo / ".agents/tools/bundle.py"
        broken.parent.mkdir(parents=True)
        broken.write_text("<<<<<<< HEAD\n")
        guard = next(h for e in B.bundle_hooks('"$CLAUDE_PROJECT_DIR/.agents/tools/bundle.py"')["PreToolUse"]
                     for h in e["hooks"] if "hook guard" in h.get("command", ""))
        event = json.dumps({"tool_name": "Bash", "tool_input": {"command": "git push --force origin main"}})
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.repo), "PATH": os.path.dirname(sys.executable) + ":/usr/bin:/bin"}
        done = subprocess.run(["sh", "-c", guard["command"].replace("python3", sys.executable)], input=event,
                              capture_output=True, text=True, env=env)
        decision = json.loads(done.stdout)["hookSpecificOutput"]
        self.assertNotIn("could not start", decision["permissionDecisionReason"])
        self.assertIn(decision["permissionDecision"], ("ask", "deny"))

    def test_when_nothing_starts_the_reason_names_the_real_causes(self) -> None:
        self.assertIn("does not parse", B.GUARD_FALLBACK)
