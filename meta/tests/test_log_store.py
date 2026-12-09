"""The session log out of git, by the carrier's choice (records step a, the owner: an optional field the activation
offers). `log_store = "machine"` in `carrier.toml` sends new entries to this machine's store, outside every repository,
one folder per carrier id; the log the repository kept stays as read-only history, and readers read both."""

from __future__ import annotations

import contextlib
import io
import os
from pathlib import Path
from unittest import mock

from meta.tests.support import ROOT, Base, bundle, git, init_repo, make_bundle

B = bundle
LOG = "# Session log\n\n## 2026-01-01 · s-aaaaaa-111111 — Old work\n\n**What went wrong.** a slow gate, again.\n"


def run(*argv: str) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = B.main(list(argv))
    return code, out.getvalue()


class LogStore(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "carrier")
        self.agents = make_bundle(self.repo, "0.0.1")
        self.own = B.read_carrier(self.agents)
        self.old = self.repo / ".claude/logs/agent-changelog.md"
        self.old.parent.mkdir(parents=True)
        self.old.write_text(LOG)
        self.store = self.root / "config/agent-guides/logs" / self.own["carrier"] / "session-log.md"

    def opt_in(self) -> None:
        B.write_carrier(self.agents, {**self.own, "log_store": "machine"})

    def test_without_the_field_the_log_is_the_repository_s_as_before(self) -> None:
        self.assertEqual(B.carrier_log(self.repo), self.old)
        self.assertEqual(B.carrier_logs(self.repo), [self.old])

    def test_opted_in_the_log_is_this_machine_s_store_by_carrier_id_in_the_config_folder_of_the_moment(self) -> None:
        self.opt_in()
        self.assertEqual(B.carrier_log(self.repo), self.store)
        self.assertFalse(self.store.is_relative_to(self.repo))
        self.assertEqual(B.carrier_logs(self.repo), [self.store, self.old])  # the old log stays, read as history
        self.assertNotIn("log_store", "\n".join(B.verify_problems(self.agents)))

    def test_verify_fails_a_log_store_that_is_not_machine(self) -> None:
        B.write_carrier(self.agents, {**self.own, "log_store": "machines"})
        self.assertTrue(any("log_store" in p and "machines" in p for p in B.verify_problems(self.agents)))
        self.assertEqual(B.carrier_log(self.repo), self.old)

    def test_a_new_entry_is_written_to_the_store_and_the_repository_log_is_untouched(self) -> None:
        self.opt_in()
        code, out = run("new", "entry", "A", "session", "--repo", str(self.repo), "--bundle", str(ROOT / ".agents"), "--write")
        self.assertEqual(code, 0, out)
        self.assertIn("— A session", self.store.read_text())
        self.assertEqual(self.old.read_text(), LOG)
        self.assertEqual(sorted(p.name for p in self.repo.rglob("*.md") if ".agents" not in p.parts), ["agent-changelog.md"])

    def test_a_new_store_writes_its_first_entry_in_the_repository_log_s_own_format(self) -> None:
        # "Its own format wins": a store begun with only its header stated none, and the entry came out in the
        # method's English fields beside a log kept in Spanish.
        self.old.write_text("# Registro de sesiones\n\n## Formato\n\n```markdown\n### AAAA-MM-DD · s-id — título\n"
                            "**Qué.** Lo que cambió.\n**Por qué.** La razón.\n**Qué salió mal.** Lo que costó.\n```\n")
        self.opt_in()
        code, out = run("new", "entry", "Una", "sesión", "--repo", str(self.repo), "--bundle", str(ROOT / ".agents"), "--write")
        self.assertEqual(code, 0, out)
        written = self.store.read_text()
        self.assertIn("**Qué.**", written)
        self.assertNotIn("**What.**", written)
        self.assertRegex(written, r"(?m)^### \d{4}-\d{2}-\d{2} · s-")  # the log's own heading level

    def test_count_reads_the_store_and_the_old_log(self) -> None:
        self.opt_in()
        self.store.parent.mkdir(parents=True)
        self.store.write_text("# Session log\n\n## 2026-02-01 · s-aaaaaa-222222 — New work\n\n**What went wrong.** a slow gate.\n")
        with mock.patch.object(B, "OWN_REPO", self.repo):
            code, out = run("count", "slow gate")
        self.assertIn("Old work", out)
        self.assertIn("New work", out)

    def test_the_close_s_findings_read_the_store(self) -> None:
        self.opt_in()
        self.store.parent.mkdir(parents=True)
        self.store.write_text("# Log\n\n## 2026-02-01 · s-aaaaaa-222222 — W\n\n| Finding | Severity | Destination |\n"
                              "|---|---|---|\n| a thing | minor | somewhere vague |\n")
        step = B.findings_step(self.repo, None)
        self.assertTrue(step.failed, step)

    def test_prune_lists_an_oversized_store_without_failing_on_its_path(self) -> None:
        self.opt_in()
        self.store.parent.mkdir(parents=True)
        self.store.write_text("x\n" * (B.RECORD_BUDGET_LINES + 5))
        found = B.carrier_prune(self.repo)
        self.assertTrue(any(c.rule == "record-over-budget" and "session-log.md" in c.item for c in found), found)


class ActivationOffersTheStore(Base):
    """The owner's standing rule: the activation attempts every change, and the carrier may refuse it, the refusal
    recorded in `declined`; nothing is skipped silently."""

    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.repo = init_repo(self.root / "carrier")
        self.agents = make_bundle(self.repo, "0.0.1")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "the bundle")
        own = mock.patch.object(B, "_tool_version", return_value=None)
        own.start()
        self.addCleanup(own.stop)

    def test_the_offer_names_the_change_to_apply_or_the_refusal_to_record(self) -> None:
        lines = B.log_store_offer(B.read_carrier(self.agents))
        self.assertEqual(len(lines), 1)
        self.assertIn('log_store = "machine"', lines[0])
        self.assertIn("declined", lines[0])
        lines, _ = B.activate(self.repo)
        self.assertTrue(any('log_store = "machine"' in line for line in lines), lines)

    def test_an_applied_or_a_declined_store_is_reported_as_settled(self) -> None:
        own = B.read_carrier(self.agents)
        self.assertIn("applied", B.log_store_offer({**own, "log_store": "machine"})[0])
        refused = {**own, "declined": ["log_store: the log is read by a script in this repository"]}
        self.assertIn("declined", B.log_store_offer(refused)[0])
        self.assertNotIn("apply it", B.log_store_offer(refused)[0])
