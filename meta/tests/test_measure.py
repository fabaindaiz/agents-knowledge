"""The per-message context inventory and the daily plugin update, over fixtures only.

`usage measure context` (talk item A.4, `d-5ed7e8-2cf493`) counts what each hook, the rule files and the skills
listing add to a session's context, from synthetic transcripts under a temporary HOME; it prints numbers and
never a word it read. `schedule` (D3, `d-5ed7e8-b7b946`) writes a launchd agent or a crontab line under a
temporary HOME with `launchctl` and `crontab` injected, so no test installs anything on the machine running it.
"""

from __future__ import annotations

import datetime
import json
import os
import plistlib
from pathlib import Path
from unittest import mock

from meta.tests.support import Base, bundle

B = bundle


def human(text: str) -> dict:
    return {"type": "user", "message": {"role": "user", "content": text}}


def hook(event: str, text: str, kind: str = "hook_success") -> dict:
    if kind == "hook_additional_context":
        return {"type": "attachment", "attachment": {"type": kind, "hookEvent": event, "content": [text]}}
    if kind == "hook_blocking_error":
        return {"type": "attachment", "attachment": {"type": kind, "hookEvent": event,
                                                     "blockingError": {"blockingError": text, "command": "c"}}}
    return {"type": "attachment", "attachment": {"type": kind, "hookEvent": event, "content": text, "stdout": text}}


def assistant(tokens: int | None = None) -> dict:
    message: dict = {"content": [{"type": "text", "text": "ok"}]}
    if tokens is not None:
        message["usage"] = {"input_tokens": 10, "cache_creation_input_tokens": tokens - 10, "cache_read_input_tokens": 0}
    return {"type": "assistant", "message": message}


class ContextInventory(Base):
    TODAY = datetime.date(2026, 12, 8)
    SECRET = "-".join(("inner", "client", "ledger"))
    FIRST = 2900  # privacy-allow: agent: a synthetic fixture's figure

    def setUp(self) -> None:
        super().setUp()
        environment = mock.patch.dict(os.environ, {"HOME": str(self.root / "home"),
                                                   "XDG_STATE_HOME": str(self.root / "state")})
        environment.start()
        self.addCleanup(environment.stop)
        os.environ.pop("CLAUDE_CONFIG_DIR", None)
        self.repo = self.root / "work"
        self.repo.mkdir()

    def session(self, repo: Path, name: str, silent: int = 1) -> Path:
        """Four prompts: the prompt hook answers three and is silent on one (or `silent` of them).

        Once per session: a skills listing of 600 characters, rule files of 900 (CLAUDE.md and AGENTS.md; a
        memory file beside them is not a rule file), a session-start injection of 300 (200 plain, 100 as added
        context), and a first turn of FIRST tokens. Per turn: 50 from the prompt hook when it speaks, one
        after-edit of 40 and one stop block of 20 in the whole session.
        """
        folder = Path(os.environ["HOME"]) / ".claude/projects" / B._encoded(repo)
        folder.mkdir(parents=True, exist_ok=True)
        secret = self.SECRET
        records = [
            {"type": "attachment", "attachment": {"type": "skill_listing", "isInitial": True, "content": "s" * 600}},
            {"type": "attachment", "attachment": {"type": "instructions", "files": [
                {"path": f"/w/{secret}/CLAUDE.md", "type": "Project", "content": secret + "c" * (400 - len(secret))},
                {"path": f"/w/{secret}/AGENTS.md", "type": "Project", "content": "a" * 500},
                {"path": f"/w/{secret}/memory/MEMORY.md", "type": "AutoMem", "content": "m" * 999}]}},
            hook("SessionStart", "x" * 200),
            hook("SessionStart", "y" * 100, "hook_additional_context"),
        ]
        for turn in range(4):
            records.append(human(f"please fix {secret} number {turn}"))
            if turn >= silent:
                records.append(hook("UserPromptSubmit", "r" * 50))
            records.append(assistant(self.FIRST if turn == 0 else 9000))
            if turn == 1:
                records.append(hook("PostToolUse", "e" * 40, "hook_additional_context"))
                records.append({"type": "user", "message": {"content": [
                    {"type": "tool_result", "tool_use_id": "t", "content": secret}]}})
        records.append(hook("Stop", "z" * 20, "hook_blocking_error"))
        records.append({"type": "user", "isMeta": True, "message": {"content": "<system-reminder>meta"}})
        path = folder / f"{name}.jsonl"
        path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
        return path

    def manifest(self, *repos: Path) -> None:
        path = B._config_dir() / "carriers.toml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("carriers = [\n" + "".join(f'  "{r}",\n' for r in repos) + "]\n", encoding="utf-8")

    def carrier(self, name: str) -> Path:
        repo = self.root / "carriers" / name
        repo.mkdir(parents=True, exist_ok=True)
        return repo

    def measure(self, *rest: str, raw: bool = False) -> list[str]:
        return B.usage_command(self.repo, "measure", ["context", *rest], today=self.TODAY, raw_too=raw)

    def test_one_session_is_counted_by_event_turn_and_first_context(self) -> None:
        row = B.session_context(self.session(self.carrier("one"), "s0"))
        self.assertEqual(4, row["turns"])
        self.assertEqual(300, row["session-start"])
        self.assertEqual(150, row["prompt"])
        self.assertEqual(40, row["after-edit"])
        self.assertEqual(20, row["stop"])
        self.assertEqual(600, row["skills"])
        self.assertEqual(900, row["rules"])           # CLAUDE.md and AGENTS.md; the memory file is not one
        self.assertEqual(1, row["silent"])            # one prompt the prompt hook left unanswered
        self.assertEqual(self.FIRST, row["first_tokens"])
        self.assertEqual(300, row["first_hooks"])     # what the hooks put in before the first answer

    def test_a_hook_linked_to_a_notification_answers_no_typed_prompt(self) -> None:
        # The host links a hook's record to the record it ran for; the prompt hook also runs on a delegate's
        # notification, which follows a typed prompt in the file and must not count as answering it.
        folder = self.root / "linked"
        folder.mkdir()
        records = [{"uuid": "u1", **human("first")},
                   {"uuid": "n1", "type": "user", "message": {"content": "<task-notification>done"}},
                   {"parentUuid": "n1", **hook("UserPromptSubmit", "r" * 50)},
                   {"uuid": "u2", **human("second")},
                   {"parentUuid": "u2", **hook("UserPromptSubmit", "r" * 50)}]
        path = folder / "s.jsonl"
        path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
        row = B.session_context(path)
        self.assertEqual((2, 1, 100), (row["turns"], row["silent"], row["prompt"]))

    def test_a_share_just_short_of_all_reads_as_a_fraction_below_one(self) -> None:
        self.assertEqual("about nine tenths", B._about(0.93))
        self.assertEqual("nearly all of the turns", B._share_of(0.99, "the turns"))
        self.assertEqual("hundreds of compactions", B._order_of(250, "compactions"))
        self.assertEqual("fewer than ten compactions", B._order_of(3, "compactions"))

    def test_the_figures_are_medians_over_every_carrier_and_the_home_is_read_too(self) -> None:
        one, home = self.carrier("one"), self.carrier("home")
        (home / "sources/bundle/tools").mkdir(parents=True)
        (home / "sources/bundle/tools/bundle.py").write_text("# the originals\n")
        for n in range(6):
            self.session(one, f"o{n}")
            self.session(home, f"h{n}", silent=3)
        self.manifest(one, home)

        shown = "\n".join(self.measure(raw=True))
        self.assertIn("read: 12 sessions with a prompt, in 2 carriers", shown)
        self.assertIn("session-start 75.0", shown)    # 300 over four turns
        self.assertIn("prompt 25.0", shown)           # the median of 150 and 50 over four turns
        self.assertIn("skills listing 600", shown)
        self.assertIn("rule files 900", shown)
        # (600 + 900 + 300) characters of the first context, its tokens at 2.9 characters a token
        self.assertIn("first turn median 21.4%", shown)
        self.assertIn("prompt hook silent on 24 of 48 turns", shown)  # privacy-allow: agent: a synthetic fixture's figure
        self.assertIn("caveat:", shown)

    def test_nothing_read_from_a_transcript_is_printed(self) -> None:
        one = self.carrier("one")
        for n in range(10):
            self.session(one, f"o{n}")
        self.manifest(one)
        shown = "\n".join(self.measure() + self.measure(raw=True))
        self.assertNotIn(self.SECRET, shown)
        self.assertNotIn("please fix", shown)

    def test_too_few_sessions_measure_nothing(self) -> None:
        one = self.carrier("one")
        for n in range(3):
            self.session(one, f"o{n}")
        self.manifest(one)
        self.assertIn("too few sessions", "\n".join(self.measure()))

    def test_the_relearning_rate_is_read_from_the_received_ledger(self) -> None:
        one = self.carrier("one")
        for n in range(10):
            self.session(one, f"o{n}")
        self.manifest(one)
        ledger = self.repo / "meta/tracking/received.md"
        ledger.parent.mkdir(parents=True)
        rows = ["| `p-0000000001` | 0.0.1 | another occurrence of `a-note`, to merge |",
                "| `p-0000000002` | 0.0.1 | queued as `b-note` |",
                "| `p-0000000003` | 0.0.1 | another occurrence of `c-note`, merged |",
                "| `p-0000000004` | 0.0.1 | refused by its harvest; recorded in the history |"]
        ledger.write_text("# Proposals received\n\n| Proposal | Received at | Verdict |\n|---|---|---|\n"
                          + "\n".join(rows) + "\n", encoding="utf-8")
        shown = "\n".join(self.measure(raw=True))
        self.assertIn("relearning: 2 of 4 received proposals", shown)  # privacy-allow: agent: a synthetic fixture's figure
        self.assertIn("about half of the proposals received", shown)

    def test_without_the_ledger_the_relearning_rate_is_said_absent(self) -> None:
        one = self.carrier("one")
        for n in range(10):
            self.session(one, f"o{n}")
        self.manifest(one)
        self.assertIn("relearning: no received ledger", "\n".join(self.measure(raw=True)))

    def test_compaction_reads_every_carrier_with_all_projects(self) -> None:
        one, two = self.carrier("one"), self.carrier("two")
        for repo in (one, two):
            folder = Path(os.environ["HOME"]) / ".claude/projects" / B._encoded(repo)
            folder.mkdir(parents=True, exist_ok=True)
            records = [{"type": "assistant", "message": {"content": [{"type": "text", "text": "d-5ed7e8-0b3eda"}]}},
                       {"type": "system", "subtype": "compact_boundary", "compactMetadata": {}},
                       {"type": "user", "isCompactSummary": True, "message": {"content": "kept d-5ed7e8-0b3eda"}}]
            (folder / "s.jsonl").write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
        self.manifest(one, two)
        out = __import__("io").StringIO()
        with __import__("contextlib").redirect_stdout(out):
            code = B.main(["compaction", "--all-projects", "--repo", str(self.repo)])
        self.assertEqual(0, code, out.getvalue())
        self.assertIn("compaction: 2 compactions over 2 transcripts", out.getvalue())


class Schedule(Base):
    """`bundle.py schedule`: the daily plugin update per machine, written under a temporary HOME only."""

    def setUp(self) -> None:
        super().setUp()
        self.home = self.root / "home"
        self.home.mkdir()
        environment = mock.patch.dict(os.environ, {"HOME": str(self.home), "XDG_CONFIG_HOME": str(self.home / ".config")})
        environment.start()
        self.addCleanup(environment.stop)
        os.environ.pop("CLAUDE_CONFIG_DIR", None)
        registry = self.home / ".claude/plugins/installed_plugins.json"
        registry.parent.mkdir(parents=True)
        registry.write_text(json.dumps({"plugins": {"ag-docs@agent-guides": [{}], "ag-core@agent-guides": [{}],
                                                    "other@elsewhere": [{}]}}), encoding="utf-8")
        self.calls: list[tuple[list[str], str | None]] = []
        self.crontab = ""

    def runner(self, argv, input=None):
        self.calls.append((list(argv), input))
        if argv[:2] == ["crontab", "-l"]:
            return 0 if self.crontab else 1, self.crontab
        if argv[:2] == ["crontab", "-"]:
            self.crontab = input
        return 0, ""

    def schedule(self, action: str, system: str) -> list[str]:
        return B.schedule(action, system=system, run=self.runner, which=lambda name: "/opt/bin/claude", uid=501)

    def plist(self) -> Path:
        return self.home / "Library/LaunchAgents" / f"{B.SCHEDULE_LABEL}.plist"

    def test_on_macos_install_writes_a_daily_launch_agent_and_loads_it(self) -> None:
        said = "\n".join(self.schedule("install", "Darwin"))
        data = plistlib.loads(self.plist().read_bytes())
        self.assertEqual(B.SCHEDULE_LABEL, data["Label"])
        self.assertIn("Hour", data["StartCalendarInterval"])
        script = data["ProgramArguments"][-1]
        self.assertIn("/opt/bin/claude plugin marketplace update agent-guides", script)
        self.assertIn("/opt/bin/claude plugin update ag-core@agent-guides", script)
        self.assertIn("/opt/bin/claude plugin update ag-docs@agent-guides", script)
        self.assertNotIn("other@elsewhere", script)
        self.assertLess(script.index("ag-core@"), script.index("ag-docs@"))
        self.assertIn(str(self.home / ".config/agent-guides/update.log"), script)
        self.assertIn(["launchctl", "bootstrap", "gui/501", str(self.plist())], [c for c, _ in self.calls])
        self.assertIn("installed", said)

    def test_on_macos_remove_unloads_and_deletes_and_status_says_so(self) -> None:
        self.schedule("install", "Darwin")
        self.assertIn("installed", "\n".join(self.schedule("status", "Darwin")))
        self.schedule("remove", "Darwin")
        self.assertFalse(self.plist().exists())
        self.assertIn(["launchctl", "bootout", f"gui/501/{B.SCHEDULE_LABEL}"], [c for c, _ in self.calls])
        self.assertIn("not installed", "\n".join(self.schedule("status", "Darwin")))

    def test_elsewhere_one_crontab_line_is_added_once_and_removed_alone(self) -> None:
        self.crontab = "0 1 * * * /usr/bin/true\n"
        self.schedule("install", "Linux")
        self.schedule("install", "Linux")
        lines = self.crontab.splitlines()
        self.assertEqual(2, len(lines), lines)
        self.assertIn("0 1 * * * /usr/bin/true", lines)
        self.assertIn(B.SCHEDULE_LABEL, lines[1])
        self.assertIn("plugin update ag-core@agent-guides", lines[1])
        self.assertIn("installed", "\n".join(self.schedule("status", "Linux")))
        self.schedule("remove", "Linux")
        self.assertEqual(["0 1 * * * /usr/bin/true"], self.crontab.splitlines())
        self.assertFalse((self.home / "Library").exists())

    def test_status_shows_the_last_line_of_the_log(self) -> None:
        log = self.home / ".config/agent-guides/update.log"
        log.parent.mkdir(parents=True)
        log.write_text("2026-12-07T10:00:00Z update\n2026-12-07T10:00:09Z exit 0\n\n", encoding="utf-8")
        shown = "\n".join(self.schedule("status", "Darwin"))
        self.assertIn("2026-12-07T10:00:09Z exit 0", shown)

    def test_without_the_claude_command_install_is_refused_and_writes_nothing(self) -> None:
        with self.assertRaises(B.RefusedError):
            B.schedule("install", system="Darwin", run=self.runner, which=lambda name: None, uid=501)
        self.assertFalse(self.plist().exists())
        self.assertEqual([], self.calls)

    def test_the_command_line_takes_one_action(self) -> None:
        with mock.patch.object(B, "schedule", return_value=["ok"]) as called:
            self.assertEqual(0, B.main(["schedule", "--status"]))
        self.assertEqual("status", called.call_args.args[0])
