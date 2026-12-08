"""Three tool changes a carrier offered at 0.0.44: the delegate ceiling read as a plain TOML integer
(`p-f7ea35d0ad`), a carry branch seen on the carrier's remote as well as locally (`p-664cad3633`), and
`check-local` comparing the marketplace ref the machine pinned with the release the carrier holds (`p-cece228498`)."""

from __future__ import annotations

import json
import os
from unittest import mock

from meta.tests.support import Base, bundle, git, init_repo, make_bundle

B = bundle


def carrier_file(repo, body: str) -> None:
    (repo / ".agents").mkdir(exist_ok=True)
    (repo / ".agents/carrier.toml").write_text('carrier = "r-abcdef"\n' + body)


class TheDelegateCeilingAsAnInteger(Base):
    def setUp(self) -> None:
        super().setUp()
        self.repo = init_repo(self.root / "repo")

    def test_a_plain_integer_reads_and_is_the_ceiling(self) -> None:
        carrier_file(self.repo, "\n[delegates]\nat_once = 3\n")
        self.assertEqual(B.read_carrier(self.repo / ".agents")["delegates"]["at_once"], 3)
        self.assertEqual(B.delegate_ceiling(self.repo), 3)

    def test_the_quoted_spelling_still_reads(self) -> None:
        carrier_file(self.repo, '\n[delegates]\nat_once = "2"\n')
        self.assertEqual(B.delegate_ceiling(self.repo), 2)

    def test_a_non_number_is_still_refused(self) -> None:
        for value in ("true", "2.5", "[3]", "-1"):
            with self.subTest(value=value):
                carrier_file(self.repo, f"\n[delegates]\nat_once = {value}\n")
                with self.assertRaises(B.RefusedError):
                    B.read_carrier(self.repo / ".agents")
                self.assertEqual(B.delegate_ceiling(self.repo), 0)

    def test_an_integer_elsewhere_is_still_refused(self) -> None:
        for body in ("thin = 1\n", '\n[red_check]\ncode = 3\n', "\n[delegates]\nother = 3\n"):
            with self.subTest(body=body):
                carrier_file(self.repo, body)
                with self.assertRaises(B.RefusedError):
                    B.read_carrier(self.repo / ".agents")

    def test_the_integer_survives_a_rewrite_of_the_file(self) -> None:
        carrier_file(self.repo, "\n[delegates]\nat_once = 3\n")
        tree = self.repo / ".agents"
        B.write_carrier(tree, B.read_carrier(tree))
        self.assertIn("at_once = 3\n", (tree / "carrier.toml").read_text())
        self.assertEqual(B.delegate_ceiling(self.repo), 3)


class ACarryBranchOnTheRemote(Base):
    def setUp(self) -> None:
        super().setUp()
        config = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.root / "claude")})
        config.start()
        self.addCleanup(config.stop)
        self.remote = self.root / "remote.git"
        git(self.root, "init", "-q", "--bare", str(self.remote))
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.5")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "the bundle at 0.0.5")
        git(self.repo, "remote", "add", "origin", str(self.remote))

    def push_only(self, version: str) -> None:
        """A carry branch the home pushed to the carrier's remote, never checked out here."""
        git(self.repo, "branch", f"chore/agent-guides-{version}")
        git(self.repo, "push", "-q", "origin", f"chore/agent-guides-{version}")
        git(self.repo, "branch", "-D", f"chore/agent-guides-{version}")
        git(self.repo, "fetch", "-q", "origin")

    def test_a_branch_only_on_the_remote_is_seen(self) -> None:
        self.push_only("0.0.9")
        self.assertEqual(B._carry_branches(self.repo), ["origin/chore/agent-guides-0.0.9"])

    def test_one_on_both_sides_is_listed_once_by_its_local_name(self) -> None:
        self.push_only("0.0.9")
        git(self.repo, "branch", "chore/agent-guides-0.0.9", "origin/chore/agent-guides-0.0.9")
        self.push_only("0.0.8")
        self.assertEqual(B._carry_branches(self.repo),
                         ["chore/agent-guides-0.0.9", "origin/chore/agent-guides-0.0.8"])

    def test_the_session_start_names_the_remote_carry(self) -> None:
        self.push_only("0.0.9")
        with mock.patch.object(B, "_tool_version", return_value="0.0.9"):
            said = B.activation_line(self.repo)
        self.assertIn("origin/chore/agent-guides-0.0.9", said)

    def test_a_stale_carry_older_than_the_held_release_is_not_offered(self) -> None:
        self.push_only("0.0.3")
        with mock.patch.object(B, "_tool_version", return_value="0.0.9"):
            said = B.activation_line(self.repo)
        self.assertNotIn("chore/agent-guides-0.0.3", said)
        self.assertIn("older than the 0.0.9", said)


class ThePinnedMarketplaceRef(Base):
    def setUp(self) -> None:
        super().setUp()
        self.config = self.root / "claude"
        (self.config / "plugins").mkdir(parents=True)
        patch = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.config), "HOME": str(self.root / "home")})
        patch.start()
        self.addCleanup(patch.stop)
        self.repo = init_repo(self.root / "carrier")
        make_bundle(self.repo, "0.0.5")

    def install(self, version: str = "0.0.5") -> None:
        (self.config / "plugins/installed_plugins.json").write_text(json.dumps(
            {"version": 2, "plugins": {B.PLUGIN_ID: [{"scope": "user", "version": version,
                                                      "installPath": str(self.root / "cache")}]}}))

    def pin(self, ref: str | None) -> None:
        source = {"source": "github", "repo": "someone/somewhere"} | ({"ref": ref} if ref else {})
        (self.config / "plugins/known_marketplaces.json").write_text(json.dumps(
            {"agent-guides": {"source": source, "installLocation": str(self.root / "m"), "lastUpdated": "x"}}))

    def test_no_plugin_installed_says_nothing(self) -> None:
        self.pin("v0.0.3")
        self.assertEqual(B.plugin_ref_warnings(self.repo), [])

    def test_a_pin_on_another_release_warns(self) -> None:
        self.install()
        self.pin("v0.0.3")
        warnings = B.plugin_ref_warnings(self.repo)
        self.assertEqual(len(warnings), 1)
        self.assertIn("v0.0.3", warnings[0])
        self.assertIn("0.0.5", warnings[0])

    def test_a_pin_on_the_held_release_passes(self) -> None:
        self.install()
        self.pin("v0.0.5")
        self.assertEqual(B.plugin_ref_warnings(self.repo), [])

    def test_no_pin_or_a_branch_ref_passes(self) -> None:
        self.install()
        for ref in (None, "main"):
            with self.subTest(ref=ref):
                self.pin(ref)
                self.assertEqual(B.plugin_ref_warnings(self.repo), [])

    def test_a_pin_in_the_project_settings_is_read_too(self) -> None:
        self.install()
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude/settings.json").write_text(json.dumps({"extraKnownMarketplaces": {"agent-guides": {
            "source": {"source": "github", "repo": "someone/somewhere", "ref": "v0.0.4"}}}}))
        warnings = B.plugin_ref_warnings(self.repo)
        self.assertEqual(len(warnings), 1)
        self.assertIn(".claude/settings.json", warnings[0])

    def test_unreadable_registries_say_nothing(self) -> None:
        (self.config / "plugins/installed_plugins.json").write_text("{not json")
        (self.config / "plugins/known_marketplaces.json").write_text("[]")
        self.assertEqual(B.plugin_ref_warnings(self.repo), [])
