"""Two homes on one machine: nothing here guesses which one a thing belongs to."""
from __future__ import annotations

from pathlib import Path

from meta.tests.support import Base, bundle, init_repo, make_bundle
from meta.tools import release as R

B = bundle


class TwoHomesOnOneMachine(Base):
    """The owner, 2026-12-29, having forked a line into a second, private home on the same machine. Homes do
    not know each other, so nothing in a repository says which one a carrier means; the tools used to take
    the first of the manifest, and to write into whatever path they were handed."""

    def a_home(self, name: str, carrier: str = "r-aaaaaa") -> Path:
        repo = init_repo(self.root / name)
        agents = make_bundle(repo)
        (agents / "carrier.toml").write_text(f'carrier = "{carrier}"\nupstream = ""\n')
        for rel in ("sources/bundle/tools/bundle.py", "meta/tools/release.py"):
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_text("")
        return repo

    def a_carrier(self, name: str, upstream: str) -> Path:
        repo = init_repo(self.root / name)
        (make_bundle(repo) / "carrier.toml").write_text(f'carrier = "r-cccccc"\nupstream = "{upstream}"\n')
        return repo

    def manifest(self, *repos: Path) -> Path:
        path = self.root / "carriers.toml"
        path.write_text("carriers = [" + ", ".join(f'"{r}"' for r in repos) + "]\n")
        return path

    def test_one_home_is_still_found(self) -> None:
        home = self.a_home("only")
        self.assertEqual(B.bundle_home(self.manifest(home)), home)

    def test_two_homes_are_both_named_and_neither_is_chosen(self) -> None:
        first, second = self.a_home("first", "r-aaaaaa"), self.a_home("second", "r-bbbbbb")
        manifest = self.manifest(first, second)
        self.assertEqual(B.bundle_homes(manifest), [first, second])
        self.assertIsNone(B.bundle_home(manifest), "choosing the first of the manifest is the worst answer")

    def test_a_release_is_not_spliced_into_another_line(self) -> None:
        mine, theirs = self.a_home("mine", "r-aaaaaa"), self.a_home("theirs", "r-bbbbbb")
        self.assertIn("home", R.another_home(theirs, root=mine))
        with self.assertRaises(R.RefusedError):
            R.splice(theirs, write=False, backup=None, root=mine)

    def test_a_carrier_of_another_home_is_refused_too(self) -> None:
        mine = self.a_home("mine", "r-aaaaaa")
        self.assertIn("r-bbbbbb", R.another_home(self.a_carrier("notmine", "r-bbbbbb"), root=mine))

    def test_this_homes_own_carrier_is_not_refused(self) -> None:
        mine = self.a_home("mine", "r-aaaaaa")
        self.assertEqual(R.another_home(self.a_carrier("ours", "r-aaaaaa"), root=mine), "")
