"""The hooks a carrier offered to change at 0.0.44: the delegate ceiling enforced at launch (`p-d335dc3d59`), the
stop that warns instead of blocking (`p-96c486f136`), and the after-edit privacy check scoped to what leaves a
private carrier (`p-dc1df05ff1`)."""

from __future__ import annotations

import json
import subprocess
import sys

from meta.tests.support import ROOT, Base, bundle, init_repo

B = bundle


def carrier(repo, extra: str = "") -> None:
    (repo / ".agents").mkdir(exist_ok=True)
    (repo / ".agents/carrier.toml").write_text('carrier = "r-abcdef"\n' + extra)


def launch(session: str = "s-1", tool: str = "Agent", prompt: str = "p") -> dict:
    return {"hook_event_name": "PreToolUse", "session_id": session, "tool_name": tool,
            "tool_input": {"description": "d", "prompt": prompt, "subagent_type": "Explore"}}


def started(agent: str, session: str = "s-1") -> dict:
    return {"hook_event_name": "SubagentStart", "session_id": session, "agent_id": agent, "agent_type": "Explore"}


def stopped(agent: str, session: str = "s-1") -> dict:
    return {"hook_event_name": "SubagentStop", "session_id": session, "agent_id": agent, "agent_type": "Explore",
            "stop_hook_active": False}


class TheDelegateCeilingAtLaunch(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        carrier(self.repo, '\n[delegates]\nat_once = "2"\n')
        self.now = 1_000_000.0

    def decision(self, event: dict) -> str:
        out = B.hook_delegate(self.repo, event, now=self.now)
        return json.loads(out)["hookSpecificOutput"].get("permissionDecision", "") if out else ""

    def run_one(self, agent: str, session: str = "s-1") -> None:
        self.assertNotEqual(self.decision(launch(session)), "deny")
        B.hook_delegate(self.repo, started(agent, session), now=self.now)

    def test_a_launch_under_the_ceiling_passes_and_says_the_count(self) -> None:
        out = B.hook_delegate(self.repo, launch(), now=self.now)
        data = json.loads(out)["hookSpecificOutput"]
        self.assertNotIn("permissionDecision", data)
        self.assertIn("1 of 2", data["additionalContext"])  # privacy-allow: agent: a test fixture's count, not a figure

    def test_a_launch_at_the_ceiling_is_refused_naming_what_runs(self) -> None:
        self.run_one("agent-a")
        self.run_one("agent-b")
        out = json.loads(B.hook_delegate(self.repo, launch(), now=self.now))["hookSpecificOutput"]
        self.assertEqual(out["permissionDecision"], "deny")
        self.assertIn("2 delegates", out["permissionDecisionReason"])
        self.assertIn("Explore", out["permissionDecisionReason"])

    def test_the_old_tool_name_is_matched_too(self) -> None:
        self.run_one("agent-a")
        self.run_one("agent-b")
        self.assertEqual(self.decision(launch(tool="Task")), "deny")

    def test_a_finished_delegate_frees_its_slot_whatever_the_id_prefix(self) -> None:
        self.run_one("agent-a")
        self.run_one("agent-b")
        B.hook_delegate(self.repo, stopped("b"), now=self.now)  # the stop names it without the prefix
        self.assertNotEqual(self.decision(launch()), "deny")

    def test_launches_in_one_message_count_before_they_start(self) -> None:
        self.assertNotEqual(self.decision(launch(prompt="one")), "deny")
        self.assertNotEqual(self.decision(launch(prompt="two")), "deny")
        self.assertEqual(self.decision(launch(prompt="three")), "deny")
        self.now += B.DELEGATE_PENDING_S + 1  # a launch that never started (refused later) stops counting
        self.assertNotEqual(self.decision(launch(prompt="four")), "deny")

    def test_one_launch_fired_twice_takes_one_slot(self) -> None:
        """`i-5ed7e8-3eb141`: the host fires PreToolUse more than once for a single launch, so a counted
        slot per firing spent the whole ceiling on one delegate and refused the rest of the batch."""
        again = launch(prompt="the same launch, seen twice")
        self.assertNotEqual(self.decision(again), "deny")
        self.assertNotEqual(self.decision(dict(again)), "deny")

        out = json.loads(B.hook_delegate(self.repo, launch(prompt="a second, different launch"),
                                         now=self.now))["hookSpecificOutput"]

        self.assertNotIn("permissionDecision", out)

    def test_a_batch_at_the_ceiling_passes_although_each_launch_is_fired_twice(self) -> None:
        for prompt in ("lane A", "lane B"):
            self.assertNotEqual(self.decision(launch(prompt=prompt)), "deny")
            self.assertNotEqual(self.decision(launch(prompt=prompt)), "deny")

        self.assertEqual(self.decision(launch(prompt="lane C, over the ceiling of two")), "deny")

    def test_a_resumed_delegate_counts_as_running(self) -> None:
        self.run_one("agent-a")
        B.hook_delegate(self.repo, stopped("agent-a"), now=self.now)
        B.hook_delegate(self.repo, started("agent-a"), now=self.now)  # resumed: SubagentStart fires again
        self.run_one("agent-b")
        self.assertEqual(self.decision(launch()), "deny")

    def test_another_session_does_not_count(self) -> None:
        self.run_one("agent-a")
        self.run_one("agent-b")
        self.assertNotEqual(self.decision(launch("s-2")), "deny")

    def test_a_delegate_silent_past_the_stale_limit_is_dropped(self) -> None:
        self.run_one("agent-a")
        self.run_one("agent-b")
        self.now += B.DELEGATE_STALE_S + 1
        self.assertNotEqual(self.decision(launch()), "deny")

    def test_no_ceiling_declared_is_no_refusal(self) -> None:
        carrier(self.repo)
        for agent in "abcde":
            self.run_one(agent)
        self.assertEqual(B.hook_delegate(self.repo, launch(), now=self.now), "")

    def test_it_fails_open(self) -> None:
        self.run_one("agent-a")
        self.run_one("agent-b")
        B._delegate_file(self.repo).write_text("{not json")
        self.assertNotEqual(self.decision(launch()), "deny")
        self.assertEqual(B.hook_delegate(self.repo, {"hook_event_name": "PreToolUse", "tool_name": "Agent"}), "")
        self.assertEqual(B.hook_delegate(self.root, launch()), "")  # no carrier, no git
        other = B.hook_delegate(self.repo, {**launch(), "tool_name": "Bash"}, now=self.now)
        self.assertEqual(other, "")

    def test_the_command_line_fails_open_on_unreadable_input(self) -> None:
        done = subprocess.run([sys.executable, str(ROOT / "sources/bundle/tools/bundle.py"), "hook", "delegate",
                               "--repo", str(self.repo)], input="not json", capture_output=True, text=True)
        self.assertEqual(done.returncode, 0)
        self.assertNotIn("deny", done.stdout)

    def test_it_is_in_the_one_table_on_the_three_events(self) -> None:
        table = B.bundle_hooks("T")
        pre = [e for e in table["PreToolUse"] if any("hook delegate " in h.get("command", "") for h in e["hooks"])]
        self.assertEqual([e["matcher"] for e in pre], ["Agent|Task"])
        for event in ("SubagentStart", "SubagentStop"):
            self.assertTrue(any("hook delegate " in h.get("command", "") for e in table[event] for h in e["hooks"]))


class TheStopWarns(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        carrier(self.repo)

    def test_a_failing_check_warns_and_lets_the_session_end(self) -> None:
        out = B.hook_output("stop", B.hook_stop(self.repo, {"session_id": "s"},
                                                lambda: [B.CloseStep("trailers", True, ("one attribution line",))]))
        data = json.loads(out)
        self.assertNotIn("decision", data)
        self.assertIn("trailers", data["systemMessage"])

    def test_a_real_leak_warns_too(self) -> None:  # the owner, 2026-12-09: the stop never blocks
        out = B.hook_output("stop", B.hook_stop(self.repo, {"session_id": "s"},
                                                lambda: [B.CloseStep("verify", True, ("privacy: a.md email: x",))]))
        data = json.loads(out)
        self.assertNotIn("decision", data)
        self.assertIn("privacy", data["systemMessage"])


class TheAfterEditPrivacyScope(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")
        self.leak = "Write to " + "jdoe" + "@" + "corp-mail.io" + " for access.\n"

    def edit(self, rel: str) -> str:
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# A note\n\n" + self.leak)
        return B.hook_after_edit(self.repo, {"tool_name": "Write", "tool_input": {"file_path": str(path)}})

    def test_a_private_carrier_checks_only_what_leaves(self) -> None:
        carrier(self.repo, 'visibility = "private"\n')
        self.assertNotIn("privacy", self.edit("docs/roadmap.md"))
        self.assertIn("privacy", self.edit(".agents/proposals/p-0123456789.md"))

    def test_a_public_or_undeclared_carrier_checks_every_file(self) -> None:
        carrier(self.repo, 'visibility = "public"\n')
        self.assertIn("privacy", self.edit("docs/roadmap.md"))
        carrier(self.repo)
        self.assertIn("privacy", self.edit("docs/other.md"))


class TheAfterEditNamesTheLine(Base):
    """`i-5ed7e8-15c154`: a figure the agent has just written is reported with its line and what to do, so the
    agent rewords it in the next edit rather than meeting it at the commit."""

    def test_a_count_is_reported_with_its_line_and_to_reword(self) -> None:
        repo = init_repo(self.root / "repo")
        carrier(repo, 'visibility = "public"\n')
        path = repo / "docs" / "plan.md"
        path.parent.mkdir(parents=True)
        path.write_text("# A plan\n\nSome text.\n\nThe suite holds " + "12" + "34 tests.\n")  # built, so this file holds no figure
        out = B.hook_after_edit(repo, {"tool_name": "Edit", "tool_input": {"file_path": str(path)}})
        self.assertIn("exact-count", out)
        self.assertIn("line 5", out)
        self.assertIn("reword", out)
