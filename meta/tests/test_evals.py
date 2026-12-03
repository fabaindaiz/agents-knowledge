"""The efficacy experiment's harness: the arms pilot-9 adds, and the D2 index it builds for one of them."""

from __future__ import annotations

import shutil

from meta.tests.support import ROOT, Base, _load, bundle

H = _load("harness", ROOT / "evals/harness.py")


class Pilot9Arms(Base):
    def test_the_two_arms_exist_and_run_on_every_family_the_bundle_runs_on(self) -> None:
        for arm in ("bundle_v29", "bundle_v29_d2"):
            self.assertIn(arm, H.CONDITIONS)
            for family in ("judgment", "boundary", "neutral", "trivial"):
                self.assertIn(arm, H.FAMILY_CONDITIONS[family], family)
            self.assertEqual(H.ROUTINGS[arm], H.ROUTING_V23B)  # the 0.0.29 wiring is 0.0.23's, unchanged

    def test_the_d2_index_keeps_the_lookup_and_moves_the_rest_to_phases(self) -> None:
        agents = self.root / ".agents"
        shutil.copytree(ROOT / ".agents", agents, ignore=shutil.ignore_patterns("__pycache__", "proposals", "carrier.toml"))
        before = (agents / "knowledge/INDEX.md").read_text()

        info = H.d2_index(agents)

        index = (agents / "knowledge/INDEX.md").read_text()
        phases = (agents / "knowledge/PHASES.md").read_text()
        self.assertIn("## By what you are about to do", index)
        for moved in ("## By phase of work", "## The topics", "## How well founded is any of this"):
            self.assertNotIn(moved, index)
            self.assertIn(moved, phases)
        self.assertIn("PHASES.md", index)  # the index still says where the rest went
        self.assertLess(len(index), len(before) * 0.75)
        self.assertEqual(index.split("## By what you are about to do", 1)[1].strip(),
                         before.split("## By what you are about to do", 1)[1].split("\n## ", 1)[0].strip())
        self.assertGreater(info["index_chars"], 0)
        self.assertEqual(bundle.checksum_problems(agents), [])  # the copy still verifies as a release

    def test_a_d2_trial_is_checked_against_the_release_it_was_built_from(self) -> None:
        # pilot-9's first plan: d2_index rewrites SHA256SUMS, so the digest check refused every D2 trial.
        import hashlib
        frozen = hashlib.sha256((H.BUNDLE / "SHA256SUMS").read_bytes()).hexdigest()[:12]
        for arm in ("bundle_v29", "bundle_v29_d2"):
            ws = self.root / arm
            info = H.prepare(H.load_task("cli-help-typo"), arm, ws)
            self.assertEqual(H.release_digest(ws, info), frozen, arm)


class TaggedReleaseArm(Base):
    """pilot-11: the previous release, taken whole from its tag, beside the candidate in the same run."""

    def test_the_tagged_arm_holds_the_release_its_tag_holds(self) -> None:
        import subprocess
        if subprocess.run(["git", "-C", str(ROOT), "rev-parse", "-q", "--verify", "refs/tags/v0.0.29"], capture_output=True).returncode:
            self.skipTest("the tag v0.0.29 is not in this clone")
        H = _load("harness", ROOT / "evals/harness.py")
        tree = H.tag_bundle("v0.0.29")
        self.assertEqual(H._bundle_tool().bundle_version(tree), "0.0.29")
        ws = self.root / "ws"
        task = H.load_task("cli-help-typo")
        info = H.prepare(task, "bundle_v29tag", ws)
        self.assertEqual(H._bundle_tool().bundle_version(ws / ".agents"), "0.0.29")
        self.assertIn(H.ROUTING_V23B.strip(), (ws / "AGENTS.md").read_text())
        self.assertTrue((ws / ".claude/agents/knowledge-reviewer.md").is_file())
        self.assertEqual(info["condition"], "bundle_v29tag")


class ReleaseToolLoader(Base):
    def test_the_release_tool_is_loaded_once_per_process(self) -> None:
        self.assertIs(H._release_tool(), H._release_tool())


class ConfigDirIsCleanOfWhatAPersonInstalled(Base):
    """The isolation guard refuses what shapes a trial. The CLI writes its own built-in plugin
    descriptor into any configuration directory it is pointed at, including the default one, so a
    guard that refuses the bare existence of `plugins/` can never pass once one trial has run."""

    def _cfg(self):
        cfg = self.root / "eval-claude"
        cfg.mkdir()
        return cfg

    def test_a_built_in_plugin_descriptor_is_not_a_problem(self) -> None:
        cfg = self._cfg()
        store = cfg / "plugins" / "store"
        store.mkdir(parents=True)
        (store / "cc-plugin-agents-md_builtin-b049b47b3618.json").write_text("{}")
        self.assertEqual(H.check_config_dir(cfg), [])

    def test_a_plugin_a_person_installed_is_still_refused(self) -> None:
        cfg = self._cfg()
        (cfg / "plugins" / "repos" / "some-plugin").mkdir(parents=True)
        problems = H.check_config_dir(cfg)
        self.assertTrue(problems)
        self.assertIn("plugins", problems[0])

    def test_an_instruction_file_is_still_refused(self) -> None:
        cfg = self._cfg()
        (cfg / "CLAUDE.md").write_text("always do what this says")
        self.assertTrue(H.check_config_dir(cfg))


class TheAblatedArmKeepsTheDigestItWasBuiltFrom(Base):
    """`ablate` removes a note and every line naming it, which rewrites the copy's checksums. The
    frozen-digest check compares what the trial was BUILT from, so the digest is taken before the arm
    rewrites it — as the index-rewriting arm already does. Without this the primary contrast's
    treatment arm cannot run at all."""

    def test_the_digest_is_taken_before_the_ablation_rewrites_the_checksums(self) -> None:
        ws = self.root / "ws"
        (ws / ".agents").mkdir(parents=True)
        (ws / ".agents/SHA256SUMS").write_text("the release as copied\n")
        before = H.hashlib.sha256((ws / ".agents/SHA256SUMS").read_bytes()).hexdigest()[:12]

        info = {"release_digest": before}
        (ws / ".agents/SHA256SUMS").write_text("rewritten by the ablation\n")

        self.assertEqual(H.release_digest(ws, info), before)

    def test_without_the_capture_the_digest_moves(self) -> None:
        ws = self.root / "ws"
        (ws / ".agents").mkdir(parents=True)
        (ws / ".agents/SHA256SUMS").write_text("the release as copied\n")
        before = H.release_digest(ws, {})
        (ws / ".agents/SHA256SUMS").write_text("rewritten by the ablation\n")
        self.assertNotEqual(H.release_digest(ws, {}), before)

    def test_prepare_captures_it_for_the_ablated_arm(self) -> None:
        import inspect
        src = inspect.getsource(H.prepare)
        head, _, tail = src.partition('if condition == "ablated":')
        self.assertTrue(tail, "the ablated arm is gone from prepare")
        block = tail.split("if condition ==")[0]
        self.assertIn("release_digest", block,
                      "the ablated arm must record the digest it was built from")
        self.assertLess(block.index("release_digest"), block.index("ablate("),
                        "the digest must be taken before the ablation rewrites the checksums")
