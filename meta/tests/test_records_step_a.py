"""Records leave the repositories one step at a time; 0.0.45 takes step a (`meta/reviews/2026-12-09-records-per-kind.md`):
the release changelog as one fragment per change, compiled at the cut, and `merge=union` on the append-only ledgers."""

from __future__ import annotations

import datetime
from pathlib import Path

from meta.tests.support import ROOT, Base, bundle, commit, git, init_repo, release
from meta.tests.test_release import make_home

B = bundle


class ChangelogFragments(Base):
    """Every branch that added a line under `[Unreleased]` touched the same lines of one file, and parallel branches
    met there. A change is now one file of its own in `sources/changes/`; the cut compiles them."""

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.home = make_home(self.root)
        self.changes = self.home / "sources/changes"
        self.changes.mkdir(parents=True, exist_ok=True)
        self.changelog = self.home / "sources/bundle/CHANGELOG.md"

    def fragment(self, name: str, text: str) -> Path:
        path = self.changes / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_build_shows_the_fragments_under_unreleased_beside_the_hand_written_entries(self) -> None:
        self.changelog.write_text(self.changelog.read_text().replace(
            "## [Unreleased]\n", "## [Unreleased]\n\n### Fixed\n\n- A hand-written fix.\n"))
        self.fragment("a-new-thing.md", "Added\n\nA new thing,\nwritten over two lines.\n")
        self.fragment("d-aaaaaa-111111.md", "Fixed\n\nAnother fix.\n")
        (self.changes / "README.md").write_text("# Changes\n\nHow a fragment is written.\n")

        self.R.build(self.home)

        shipped = (self.home / ".agents/CHANGELOG.md").read_text()
        unreleased = shipped[shipped.index("## [Unreleased]"):shipped.index("## [0.0.1]")]
        self.assertIn("### Added\n\n- A new thing, written over two lines.\n", unreleased)
        self.assertIn("### Fixed\n\n- A hand-written fix.\n- Another fix.\n", unreleased)
        self.assertLess(unreleased.index("### Added"), unreleased.index("### Fixed"))  # Keep a Changelog's order
        self.assertNotIn("How a fragment", shipped)
        self.assertFalse((self.home / ".agents/changes").exists())
        self.assertIn("### Fixed\n\n- A hand-written fix.\n\n## [0.0.1]", self.changelog.read_text())  # the original is untouched

    def test_the_cut_compiles_the_fragments_into_a_dated_section_and_removes_them(self) -> None:
        self.changelog.write_text(self.changelog.read_text().replace(
            "## [Unreleased]\n", "## [Unreleased]\n\n### Changed\n\n- A hand-written change.\n"))
        one = self.fragment("one.md", "Added\n\nThe first.\n")
        two = self.fragment("two.md", "### Added\n\n- The second.\n")
        readme = self.fragment("README.md", "# Changes\n")

        self.assertIn("git tag -a v0.0.2", self.R.release("0.0.2", self.home))

        text = self.changelog.read_text()
        today = datetime.date.today().isoformat()
        self.assertIn(f"## [Unreleased]\n\n## [0.0.2] - {today}\n\n### Added\n\n- The first.\n- The second.\n\n"
                      "### Changed\n\n- A hand-written change.\n\n## [0.0.1]", text)
        self.assertFalse(one.exists() or two.exists())
        self.assertTrue(readme.exists())
        self.assertEqual(B.bundle_version(self.home / ".agents"), "0.0.2")
        self.assertIn(f"## [0.0.2] - {today}", (self.home / ".agents/CHANGELOG.md").read_text())

    def test_fragments_join_a_section_written_by_hand(self) -> None:
        self.changelog.write_text(self.changelog.read_text().replace(
            "## [Unreleased]\n", "## [Unreleased]\n\n## [0.0.2] - 2026-02-01\n\n### Added\n\n- By hand.\n"))
        self.fragment("more.md", "Added\n\nFrom a fragment.\n")

        self.R.release("0.0.2", self.home)

        self.assertIn("## [0.0.2] - 2026-02-01\n\n### Added\n\n- By hand.\n- From a fragment.\n", self.changelog.read_text())

    def test_a_malformed_fragment_fails_the_build_and_the_cut_and_nothing_is_written(self) -> None:
        for name, text in (("bad-section.md", "Improved\n\nSomething.\n"), ("empty.md", "Added\n\n"),
                           ("Bad Name.md", "Added\n\nx\n"), ("not-markdown.txt", "Added\n\nx\n")):
            with self.subTest(name=name):
                path = self.fragment(name, text)
                before = self.changelog.read_text()
                with self.assertRaisesRegex(self.R.BuildError, name):
                    self.R.build(self.home)
                with self.assertRaisesRegex(self.R.RefusedError, name):
                    self.R.release("0.0.2", self.home)
                self.assertEqual(self.changelog.read_text(), before)
                self.assertTrue(path.exists())
                self.assertEqual(B.bundle_version(self.home / ".agents"), "0.0.1")
                path.unlink()

    def test_with_no_fragment_and_no_section_the_cut_is_still_refused(self) -> None:
        with self.assertRaisesRegex(self.R.RefusedError, r"no `## \[0.0.2\]"):
            self.R.release("0.0.2", self.home)


class UnionOnAppendOnlyLedgers(Base):
    """`merge=union` keeps both sides' added lines with no conflict: right for a ledger rows are only appended to,
    wrong for one whose rows are edited in place (the cut ledger's verdicts are), where it would keep both versions."""

    UNION = ("meta/tracking/received.md",)

    def test_the_committed_attributes_mark_only_the_append_only_ledgers(self) -> None:
        # history.md is left out: its writers open a new section at the top, and union joined two branches' new
        # sections with no blank line between them (probed), and would double a heading both branches wrote.
        for path in (*self.UNION, "meta/tracking/history.md", "meta/tracking/cut-ledger.md", "meta/roadmap.md", "sources/bundle/CHANGELOG.md"):
            with self.subTest(path=path):
                shown = git(ROOT, "check-attr", "merge", "--", path).strip()
                self.assertTrue(shown.endswith(": union" if path in self.UNION else ": unspecified"), shown)

    def test_two_branches_appending_to_a_union_ledger_merge_without_a_conflict(self) -> None:
        repo = init_repo(self.root / "r")
        (repo / ".gitattributes").write_text((ROOT / ".gitattributes").read_text())
        ledger = repo / "meta/tracking/received.md"
        ledger.parent.mkdir(parents=True)
        ledger.write_text("# Received\n\n| Proposal | Received at | Verdict |\n|---|---|---|\n| `p-0000000000` | 0.0.1 | a |\n")
        commit(repo, "start")
        base = git(repo, "branch", "--show-current").strip()
        git(repo, "switch", "-q", "-c", "other")
        ledger.write_text(ledger.read_text() + "| `p-1111111111` | 0.0.2 | b |\n")
        commit(repo, "other")
        git(repo, "switch", "-q", base)
        ledger.write_text(ledger.read_text() + "| `p-2222222222` | 0.0.2 | c |\n")
        commit(repo, "mine")

        git(repo, "merge", "-q", "--no-edit", "other")

        text = ledger.read_text()
        self.assertIn("p-1111111111", text)
        self.assertIn("p-2222222222", text)
        self.assertNotIn("<<<<<<<", text)


class TheMachineManifestIsReadAtEachCall(Base):
    """`B.MANIFEST` is fixed when the tool is imported, before a test points the configuration folder at its own
    temporary one; a test calling `release.py carriers` or `register` without patching it wrote this machine's real
    manifest. The home tool now finds the manifest at each call, in the configuration folder of that moment."""

    def test_the_carriers_command_writes_the_configuration_folder_of_the_moment_never_the_import_time_path(self) -> None:
        import contextlib
        import io
        from unittest import mock

        R = release()
        home = make_home(self.root)
        repo = init_repo(self.root / "one")
        (repo / ".agents").mkdir()
        commit(repo, "empty")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        R.splice(repo, True, self.root / "backup", root=home)
        commit(repo, "bundle")
        manifest = self.root / "config/agent-guides/carriers.toml"  # Base points XDG_CONFIG_HOME at self.root/config
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text(f'carriers = ["{repo}"]\n')
        imported = self.root / "the-real-one/agent-guides/carriers.toml"  # stands for the path fixed at import

        with mock.patch.object(B, "MANIFEST", imported), contextlib.redirect_stdout(io.StringIO()) as out:
            code = R.main(["carriers"])
            with mock.patch.object(R, "register", return_value=[]) as registered:
                R.main(["register", str(repo)])

        self.assertEqual(code, 0, out.getvalue())
        self.assertFalse(imported.exists())
        self.assertIn("[[carrier]]", manifest.read_text())
        self.assertEqual(registered.call_args.kwargs["manifest"], manifest)
