"""The home tool: the build, a release, and carrying it to carriers on the current and the old layout."""

from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from unittest import mock

from meta.tests.support import BOOTSTRAP, CONTEXT, README, ROOT, Base, a_proposal, bundle, commit, git, init_repo, old_outbox, release

B = bundle

AREA = """# One area

## By topic

### `t`
A topic.

<!-- generated: cards t -->

## By what you are about to do

<!-- generated: about -->

## How well founded is each note

<!-- generated: founded -->

## Notes that share a principle

<!-- generated: principles -->
"""
INDEX = """# Index

| Phase | The question to ask | Notes |
|---|---|---|
| **Plan and design** | What will this touch? | {{notes:plan}} |
| **Review** | What could this remove? | {{notes:review}} |

<!-- generated: about -->

The checks are in the cards.
"""
FULL = """---
slug: "{slug}"
topic: "t"
claim: "The claim of {slug}."
confidence: "reasoned"
phases: [{phases}]
check: "a check for {slug}"
about:
  - {{do: "Do {slug}", wrong_when: "the obvious fails"}}
rests_on: "A paper"
strength: "well established"
our_evidence: "reasoned"
seen_in: ["web-service"]
{extra}---

# {slug}

## Why it works

The mechanism.

## When it does NOT apply

{boundary}

## What it costs

Something.

## Where it came from

A repository.

## Literature

A paper, 1970.

## Evidence

Measured once.
"""
BOLD = "- **When the first case holds.** Then no.\n- **When the second case holds**: then no either."
CANDIDATES = """# Candidates

| Candidate | Kind | Lacks | Evidence | First seen | Since |
|---|---|---|---|---|---|
| old-idea — an idea that waited | K | a second occurrence | somewhere | 2026-01-01 | 0.0.1 |
"""
EXPERIMENTS = """# Experiments

## Queued

| Note | Experiment | Cost | Would change |
|---|---|---|---|
| alpha | run it | minutes | the confidence |

## Run

| Date | Note | Where | What was run | Result | Verdict |
|---|---|---|---|---|---|
"""
CARRIERS = "# Carriers\n\n| Carrier | Version | Aligned on |\n|---|---|---|\n"


def full_note(slug: str, phases: str = '"plan"', boundary: str = BOLD, extra: str = "") -> str:
    return FULL.format(slug=slug, phases=phases, boundary=boundary, extra=extra)


def make_home(root: Path) -> Path:
    """A home repository: full notes, templates, records, a bundle built from them, released as 0.0.1."""
    home = init_repo(root / "home")
    agents = home / ".agents"
    agents.mkdir(parents=True)
    # The hand-written files of the bundle are originals; the build writes their release copies.
    original = home / "sources/bundle"
    for folder in ("method", "knowledge", "tools", "incoming", "proposals"):
        (original / folder).mkdir(parents=True, exist_ok=True)
    (original / "README.md").write_text(B.dump_frontmatter({"bundle": "agent-guides", "home": "r-aaaaaa", "version": "0.0.0", "released": "2026-01-01"})
                                      + "\n# Guides\n\n## The fields that are this repository's\n\nThey are in carrier.toml.\n\n"
                                        "Reads:\n- knowledge/INDEX.md\n")
    (original / "CHANGELOG.md").write_text("# Changelog\n\n## [Unreleased]\n\n## [0.0.1] - 2026-01-02\n\n### Added\n\n- The start.\n")
    (original / "method/prompt-context.md").write_text(CONTEXT)
    (original / "method/prompt-bootstrap.md").write_text(BOOTSTRAP)
    for session in ("evaluate", "update", "harvest"):
        (original / f"method/prompt-{session}.md").write_text(f"# {session}\n\nReads:\n- method/prompt-{session}.md\n")
    (original / "knowledge/README.md").write_text("# Knowledge\n")
    (original / "incoming/README.md").write_text("# Incoming\n")
    (original / "proposals/README.md").write_text("# Proposals\n")
    (original / "tools/bundle.py").write_text("print('the tool')\n")
    B.write_carrier(agents, {"carrier": "r-aaaaaa", "adopted": "2026-01-01", "upstream": "", "adapted": [], "declined": []})
    sources = home / "sources"
    (sources / "templates/areas").mkdir(parents=True)
    (sources / "templates/areas/one.md").write_text(AREA)
    (sources / "templates/INDEX.md").write_text(INDEX)
    (sources / "templates/knowledge-reviewer.md").write_text(
        '---\nname: "knowledge-reviewer"\ndescription: "Reviews against {{topics}}."\ntools: "Read"\n---\n\nReview.\n\n2. Find the cards: `bundle.py lookup`. Where it declines, read knowledge/INDEX.md whole.\n\nReads:\n- method/prompt-context.md\n')
    for state in ("active", "review", "retired"):
        (sources / "notes" / state).mkdir(parents=True)
    (sources / "notes/active/alpha.md").write_text(full_note("alpha", '"plan", "review"'))
    (sources / "notes/active/beta.md").write_text(full_note("beta", boundary="In prose, when it does not hold.",
                                                            extra='boundary: "When it does not hold"\n'))
    (sources / "notes/retired/gone.md").write_text('---\nslug: "gone"\nclaim: "An old claim."\nretired_because: "superseded"\n---\n\n# gone\n')
    (home / "meta/tracking").mkdir(parents=True)
    (home / "meta/tracking/candidates.md").write_text(CANDIDATES)
    (home / "meta/tracking/experiments.md").write_text(EXPERIMENTS)
    (home / "meta/tracking/carriers.md").write_text(CARRIERS)
    (home / "meta/tracking/history.md").write_text("# History\n\n## First\n\nnothing\n")
    (home / "meta/roadmap.md").write_text("# Roadmap\n\nSee [alpha](../sources/notes/active/alpha.md).\n")
    R = release()
    R.release("0.0.1", home)
    commit(home, "release 0.0.1")
    git(home, "tag", "-a", "v0.0.1", "-m", "0.0.1")
    return home


def make_carrier(root: Path, name: str) -> Path:
    repo = init_repo(root / name)
    (repo / ".agents").mkdir()
    commit(repo, "empty")
    return repo


LEGACY_README = """---
bundle:    agent-guides
lineage:   g-aaaaaa/main
ancestry:  [g-aaaaaa]
version:   1
forked_at: null
digest:    "000000000000"
released:  2026-01-01
upstream:  "r-aaaaaa"
contains:
  method:    m-aaaaaa v1
  knowledge: k-aaaaaa v1
adopted:   "2025-12-01"
carrier:   r-bbbbbb
adapted:                        # local
  - "Spanish in the conversation, English in the repository; technical terms
    stay untranslated"
  - "the gate is one command"
declined:  []
---

# Old guides
"""
LEGACY_METHOD = """---
method:    test
set:       [context]
lineage:   m-aaaaaa/main
version:   1
upstream:  "r-aaaaaa"
adopted:   "2025-12-01"
adapted:                        # local
  - "Spanish in the conversation, English in the repository; technical terms
    stay untranslated"
  - "the gate is one command"
declined:  []
---

# Old context
"""


def make_legacy(root: Path, name: str) -> Path:
    repo = init_repo(root / name)
    agents = repo / ".agents"
    for folder in ("method", "tracking", "knowledge/notes/active"):
        (agents / folder).mkdir(parents=True)
    (agents / "README.md").write_text(LEGACY_README)
    (agents / "method/prompt-context.md").write_text(LEGACY_METHOD)
    (agents / "method/prompt-sync.md").write_text("# sync\n")
    (agents / "roadmap.md").write_text("# Roadmap\n")
    (agents / "tracking/candidates.md").write_text("| Candidate | Kind | Lacks | Evidence | First seen |\n|---|---|---|---|---|\n"
                                                   "| mine — learned here | K | a second occurrence | here | 2026-01-03 |\n")
    commit(repo, "legacy bundle")
    return repo


class Build(Base):
    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.home = make_home(self.root)
        self.agents = self.home / ".agents"

    def test_a_released_home_is_built_verified_and_checked(self) -> None:
        self.assertEqual(self.R.build(self.home, check=True), [])
        self.assertEqual(B.verify_problems(self.agents), [])
        self.assertEqual(B.bundle_version(self.agents), "0.0.1")

    def test_a_shipped_note_is_short_and_carries_its_card(self) -> None:
        text = (self.agents / "knowledge/notes/active/alpha.md").read_text()
        meta, body = B.read_frontmatter(text)

        self.assertEqual(meta["boundary"], "When the first case holds · When the second case holds")
        self.assertEqual(set(meta), {"slug", "topic", "claim", "confidence", "check", "boundary"})
        self.assertIn("## What it costs", body)
        for gone in ("## Where it came from", "## Literature", "## Evidence"):
            self.assertNotIn(gone, body)
        self.assertFalse((self.agents / "knowledge/notes/retired").exists())

    def test_the_tables_come_from_the_notes(self) -> None:
        index = (self.agents / "knowledge/INDEX.md").read_text()

        # The area pages are not shipped since 0.0.30; the index routes to the cards, which carry each note.
        self.assertFalse((self.agents / "knowledge/areas").exists())
        self.assertEqual(B.verify_problems(self.agents), [])
        # The phase table names each note by slug; its one link to the card is in the *about to do* table,
        # so the index the reviewer loads whole does not repeat a link per phase.
        self.assertIn("| **Plan and design** | What will this touch? | `alpha` · `beta` |", index)
        self.assertIn("| **Review** | What could this remove? | `alpha` |", index)
        self.assertIn("| Do alpha | [alpha](cards/alpha.md) | the obvious fails |", index)
        self.assertEqual(index.count("](cards/alpha.md)"), 1)
        card = (self.agents / "knowledge/cards/alpha.md").read_text()
        self.assertIn("**Not when.** When the first case holds · When the second case holds", card)
        self.assertIn("(../notes/active/alpha.md)", card)
        self.assertLess(len(card), 1200)
        self.assertIn("| alpha | run it | minutes |", (self.agents / "knowledge/OPEN.md").read_text())

    def test_a_hand_edit_and_a_stale_source_are_both_caught(self) -> None:
        generated = self.agents / "knowledge/notes/active/alpha.md"
        generated.write_text(generated.read_text() + "\nhand edit\n")
        self.assertIn("knowledge/notes/active/alpha.md", "\n".join(self.R.build(self.home, check=True)))

        self.R.build(self.home)
        source = self.home / "sources/notes/active/beta.md"
        source.write_text(source.read_text().replace("The claim of beta.", "A new claim."))
        problems = "\n".join(self.R.build(self.home, check=True))
        self.assertIn("knowledge/cards/beta.md", problems)
        self.assertIn("knowledge/notes/active/beta.md", problems)

    def test_an_unknown_marker_or_token_is_refused(self) -> None:
        area = self.home / "sources/templates/areas/one.md"
        area.write_text(area.read_text() + "\n<!-- generated: abuot -->\n")
        with self.assertRaisesRegex(self.R.BuildError, "not a marker the build knows"):
            self.R.build(self.home)
        for bad in ("\n<!-- GENERATED: cards x -->\n", "\n{{notes:plan}}\n", "\n  <!-- generated: about -->\n"):
            area.write_text(AREA + bad)
            with self.assertRaisesRegex(self.R.BuildError, "not a marker the build knows"):
                self.R.build(self.home)
        area.write_text(AREA + "\n{{notes: plan}}\n")
        with self.assertRaisesRegex(self.R.BuildError, "not a marker the build knows"):
            self.R.build(self.home)

    def test_every_release_file_is_marked_and_no_original_is(self) -> None:
        self.assertIn(self.R.RELEASE_MARK, (self.agents / "method/prompt-context.md").read_text())
        self.assertNotIn(self.R.RELEASE_MARK, (self.home / "sources/bundle/method/prompt-context.md").read_text())
        for rel in ("README.md", "method/prompt-context.md", "tools/bundle.py"):
            original = (self.home / "sources/bundle" / rel).read_text()
            self.assertEqual(self.R.without_banner(rel, (self.agents / rel).read_text()), original)

        (self.agents / "method/prompt-context.md").write_text(CONTEXT)
        self.assertIn("method/prompt-context.md", "\n".join(self.R.build(self.home, check=True)))
        self.R.build(self.home)
        marked = self.home / "sources/notes/active/alpha.md"
        marked.write_text("<!-- " + self.R.RELEASE_MARK + " by mistake -->\n" + marked.read_text())
        self.assertIn("an original that carries the release banner", "\n".join(self.R.form_problems(self.home)))

    def test_a_hand_written_file_in_the_release_is_stale(self) -> None:
        (self.agents / "method/prompt-extra.md").write_text("# written in the release by hand\n")

        self.assertIn("method/prompt-extra.md: generated by nothing", "\n".join(self.R.build(self.home, check=True)))

    def test_a_principle_names_its_notes_and_needs_two(self) -> None:
        for slug in ("alpha", "beta"):
            path = self.home / f"sources/notes/active/{slug}.md"
            path.write_text(path.read_text().replace('confidence: "reasoned"', 'confidence: "reasoned"\nprinciple: "one-idea"', 1))
        self.R.build(self.home)

        self.assertIn("with [beta](beta.md)", (self.agents / "knowledge/cards/alpha.md").read_text())
        path = self.home / "sources/notes/active/beta.md"
        path.write_text(path.read_text().replace('principle: "one-idea"\n', ""))
        with self.assertRaisesRegex(self.R.BuildError, "carried by one note only"):
            self.R.build(self.home)

    def test_a_principle_that_is_not_a_name_is_refused_not_a_crash(self) -> None:
        path = self.home / "sources/notes/active/alpha.md"
        path.write_text(path.read_text().replace('confidence: "reasoned"', 'confidence: "reasoned"\nprinciple: ["a", "b"]', 1))

        with self.assertRaisesRegex(self.R.BuildError, "kebab-case"):
            self.R.build(self.home)

    def test_a_principle_shared_across_areas_is_listed_whole_in_each(self) -> None:
        (self.home / "sources/templates/areas/two.md").write_text(AREA.replace("One area", "Two area").replace("`t`", "`u`")
                                                                  .replace("cards t", "cards u"))
        for slug, topic in (("alpha", "t"), ("gamma", "u")):
            path = self.home / f"sources/notes/active/{slug}.md"
            if not path.exists():
                path.write_text(full_note(slug).replace('topic: "t"', f'topic: "{topic}"'))
            path.write_text(path.read_text().replace('confidence: "reasoned"', 'confidence: "reasoned"\nprinciple: "cross"', 1))
        self.R.build(self.home)

        self.assertIn("[gamma](gamma.md)", (self.agents / "knowledge/cards/alpha.md").read_text())
        self.assertIn("[alpha](alpha.md)", (self.agents / "knowledge/cards/gamma.md").read_text())

    def test_a_release_file_with_other_line_endings_is_not_up_to_date(self) -> None:
        path = self.agents / "method/prompt-update.md"
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        release().write_checksums(self.agents)

        self.assertIn("method/prompt-update.md", "\n".join(self.R.build(self.home, check=True)))
        self.R.build(self.home)
        self.assertNotIn(b"\r\n", path.read_bytes())

    def test_a_method_skill_that_names_a_model_is_refused(self) -> None:
        # switching the model for a turn misses the whole prompt cache (the cache-safety rule, 0.0.30)
        skill = self.home / "sources/bundle/method/skills/fast/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text('---\nname: "fast"\ndescription: "A skill."\nmodel: "haiku"\n---\n\nBody.\n')
        with self.assertRaisesRegex(self.R.BuildError, "names a model"):
            self.R.build(self.home)

    def test_the_reviewer_definition_needs_its_frontmatter(self) -> None:
        template = self.home / "sources/templates/knowledge-reviewer.md"
        good = template.read_text()
        for bad, error in ((good.split("---\n", 2)[2], "opens with its frontmatter"),
                           (good.replace("tools: \"Read\"\n", ""), "lacks tools"),
                           (good.replace('"Reviews against', '"Reviews "only" against'), "after a value")):
            template.write_text(bad)
            with self.assertRaisesRegex(self.R.BuildError, error):
                self.R.build(self.home)

    def test_a_card_needs_exactly_one_boundary(self) -> None:
        both = self.home / "sources/notes/active/gamma.md"
        both.write_text(full_note("gamma", extra='boundary: "twice"\n'))
        with self.assertRaisesRegex(self.R.BuildError, "both bold lead-ins"):
            self.R.build(self.home)
        both.write_text(full_note("gamma", boundary="Only prose here."))
        with self.assertRaisesRegex(self.R.BuildError, "needs a `boundary:`"):
            self.R.build(self.home)

    def test_a_note_that_records_occurrences_names_the_domains_it_was_seen_in(self) -> None:
        path = self.home / "sources/notes/active/alpha.md"
        without = path.read_text().replace('seen_in: ["web-service"]\n', "")
        path.write_text(without)
        with self.assertRaisesRegex(self.R.BuildError, "records occurrences and has no `seen_in`"):
            self.R.build(self.home)

        # An empty list is a present field: the honest answer when the evidence names no domain.
        path.write_text(without.replace('our_evidence: "reasoned"', 'our_evidence: "reasoned"\nseen_in: []'))
        self.R.build(self.home)
        path.write_text(without.replace('our_evidence: "reasoned"', 'our_evidence: "reasoned"\nseen_in: ["banking"]'))
        with self.assertRaisesRegex(self.R.BuildError, "banking"):
            self.R.build(self.home)
        path.write_text(without.replace('our_evidence: "reasoned"', 'our_evidence: "reasoned"\nseen_in: "web-service"'))
        with self.assertRaisesRegex(self.R.BuildError, "list of domain kinds"):
            self.R.build(self.home)

    def test_a_note_in_review_is_marked_where_it_is_routed(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            changes = self.R.note_state("beta", "review", self.home)

        self.assertIn("rewrote", " ".join(changes)) if "beta" in (self.home / "meta/roadmap.md").read_text() else None
        self.assertIn("(../notes/review/beta.md)", (self.agents / "knowledge/cards/beta.md").read_text())
        self.assertEqual(B.verify_problems(self.agents), [])

    def test_a_refused_note_state_leaves_nothing_half_done(self) -> None:
        roadmap = (self.home / "meta/roadmap.md").read_text()
        with mock.patch.object(self.R, "build", side_effect=self.R.BuildError("a principle refuses it")), \
                self.assertRaises(self.R.BuildError):
            self.R.note_state("alpha", "retired", self.home)
        self.assertTrue((self.home / "sources/notes/active/alpha.md").is_file())
        self.assertFalse((self.home / "sources/notes/retired/alpha.md").exists())
        self.assertEqual((self.home / "meta/roadmap.md").read_text(), roadmap)

    def test_note_state_rewrites_the_homes_links(self) -> None:
        self.R.note_state("alpha", "retired", self.home)

        self.assertIn("../sources/notes/retired/alpha.md", (self.home / "meta/roadmap.md").read_text())
        self.assertFalse((self.agents / "knowledge/notes/active/alpha.md").exists())


class Release(Base):
    def test_the_cut_refuses_over_the_export_cap_and_writes_nothing(self) -> None:
        R = release()
        home = make_home(self.root)
        changelog = home / "sources/bundle/CHANGELOG.md"
        changelog.write_text(changelog.read_text().replace("## [Unreleased]\n", "## [Unreleased]\n\n## [0.0.2] - 2026-02-01\n\n- More.\n"))
        before = git(home, "status", "--porcelain")
        with mock.patch.object(R, "EXPORT_CAP", 10):
            with self.assertRaisesRegex(R.RefusedError, r"the export ships \d+ bytes, over the manifest's cap of 10"):
                R.release("0.0.2", home)
        self.assertEqual(git(home, "status", "--porcelain"), before)
        self.assertEqual(B.bundle_version(home / ".agents"), "0.0.1")
        self.assertIsNone(R.export_over_cap(home, export_cap=10_000_000))
        self.assertIn("git tag -a v0.0.2", R.release("0.0.2", home))
    def test_a_release_names_its_home_and_parent_and_the_home_keeps_its_lineage(self) -> None:
        R = release()
        home = make_home(self.root)
        changelog = home / "sources/bundle/CHANGELOG.md"
        changelog.write_text(changelog.read_text().replace("## [Unreleased]\n", "## [Unreleased]\n\n## [0.0.2] - 2026-02-01\n\n- More.\n"))
        R.release("0.0.2", home)
        for readme in (home / "sources/bundle/README.md", home / ".agents/README.md"):
            front = B.read_frontmatter(readme.read_text())[0]
            self.assertEqual((front["home"], front["parent"], front["version"]), ("r-aaaaaa", "v0.0.1", "0.0.2"))
        self.assertEqual(B.read_carrier(home / ".agents")["lineage"], ["0.0.1 r-aaaaaa 2026-01-02", "0.0.2 r-aaaaaa 2026-02-01"])
        self.assertEqual(R.build(home, check=True), [])
        R.build(home)
        self.assertEqual(B.read_carrier(home / ".agents")["lineage"], ["0.0.1 r-aaaaaa 2026-01-02", "0.0.2 r-aaaaaa 2026-02-01"])

    def test_a_release_must_be_newer_and_described(self) -> None:
        R = release()
        home = make_home(self.root)

        with self.assertRaisesRegex(R.RefusedError, "not newer"):
            R.release("0.0.1", home)
        with self.assertRaisesRegex(R.RefusedError, "no `## \\[0.0.2\\]"):
            R.release("0.0.2", home)
        changelog = home / "sources/bundle/CHANGELOG.md"
        changelog.write_text(changelog.read_text().replace("## [Unreleased]\n", "## [Unreleased]\n\n## [0.0.2] - 2026-02-01\n\n- More.\n"))
        self.assertIn("git tag -a v0.0.2", R.release("0.0.2", home))
        self.assertEqual(B.bundle_version(home / ".agents"), "0.0.2")


class Carry(Base):
    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.home = make_home(self.root)

    def splice(self, repo: Path, **kwargs) -> list[str]:  # noqa: ANN003
        return self.R.splice(repo, True, self.root / "backup", root=self.home, **kwargs)

    def test_a_new_carrier_receives_the_release_and_keeps_its_own_files(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        (repo / ".agents/evaluation-2026-01-05-abcdef.md").write_text("mine\n")

        self.splice(repo)

        agents = repo / ".agents"
        self.assertEqual(B.checksum_problems(agents), [])
        self.assertEqual(B.read_carrier(agents)["adopted"], "2026-01-05")
        self.assertTrue((agents / "evaluation-2026-01-05-abcdef.md").exists())
        self.assertEqual(B.verify_problems(agents), [])

    def test_a_thin_carrier_keeps_only_its_own_files_and_the_tool_and_still_verifies(self) -> None:
        """D2 of the 0.0.41 plan (`d-5ed7e8-6a42f6`): a carrier that declares `thin = "yes"` receives the tool, the
        version and the proposal ledger, and the knowledge, method and skills come from the plugin. Its full copy is
        migrated away by the same splice, and its gate still verifies it without the plugin."""
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        self.splice(repo)
        agents = repo / ".agents"
        mine = a_proposal(agents)
        B.write_carrier(agents, {**B.read_carrier(agents), "thin": "yes"})
        commit(repo, "thin")

        self.splice(repo)

        held = set(B.all_files(agents))
        own = {r for r in held if B.is_carrier_owned(r)}
        self.assertEqual(held - own, {r for r in B.THIN_FILES if (self.home / ".agents" / r).is_file()})
        self.assertTrue(mine.is_file())
        self.assertEqual(B.verify_problems(agents), [])
        (agents / "tools/bundle.py").write_text("# edited by hand\n")
        self.assertTrue(any("tools/bundle.py: changed" in p for p in B.verify_problems(agents)))

    def test_gather_reads_a_thin_carrier_as_holding_its_release(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        self.splice(repo)
        B.write_carrier(repo / ".agents", {**B.read_carrier(repo / ".agents"), "thin": "yes"})
        commit(repo, "thin")
        self.splice(repo)
        commit(repo, "spliced thin")

        gathered = self.R.gather([repo], self.root / "out", self.home)

        self.assertEqual(gathered["carriers"]["one"]["forked"], [])

    def test_a_carrier_not_declared_thin_still_fails_on_a_missing_release_file(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        self.splice(repo)
        index = repo / ".agents/knowledge/INDEX.md"
        index.unlink()
        self.assertTrue(any("knowledge/INDEX.md: listed" in p for p in B.verify_problems(repo / ".agents")))

    def test_a_backup_on_or_above_the_carrier_is_refused_and_nothing_is_lost(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        proposal = a_proposal(repo / ".agents")
        for backup in (repo.parent, repo / ".agents", repo):
            with self.assertRaisesRegex(self.R.RefusedError, "backup"):
                self.R.splice(repo, True, backup, root=self.home)
            self.assertTrue(proposal.is_file(), backup)

    def test_an_existing_backup_is_never_overwritten(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        kept = self.root / "backup/one/.agents/kept.md"
        kept.parent.mkdir(parents=True)
        kept.write_text("the only clean copy\n")
        actions = self.splice(repo)
        self.assertIn(f"back up into {(self.root / 'backup/one.2/.agents').resolve()}", actions)
        self.assertIn("one.2", " ".join(self.R.splice_report("one", actions, True, self.root / "backup")))
        self.assertEqual(kept.read_text(), "the only clean copy\n")
        self.assertTrue((self.root / "backup/one.2/.agents/carrier.toml").is_file())

    def test_a_hidden_file_inside_the_bundle_is_named_removed_and_kept_in_the_backup(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, today="2026-01-05", upstream="r-aaaaaa")
        (repo / ".agents/.notes").write_text("mine\n")
        commit(repo, "a hidden note")
        self.assertIn("remove .notes", self.R.splice(repo, False, None, root=self.home))
        self.splice(repo)
        self.assertEqual((self.root / "backup/one/.agents/.notes").read_text(), "mine\n")
        self.assertEqual(B.verify_problems(repo / ".agents"), [])

    def test_an_untagged_home_is_not_carried(self) -> None:
        repo = make_carrier(self.root, "one")
        (self.home / "sources/bundle/method/prompt-context.md").write_text(CONTEXT + "\nunreleased\n")
        self.R.build(self.home)

        with self.assertRaisesRegex(self.R.RefusedError, "not the tagged release"):
            self.splice(repo)

    def release_again(self, version: str) -> None:
        changelog = self.home / "sources/bundle/CHANGELOG.md"
        changelog.write_text(changelog.read_text().replace("## [Unreleased]\n", f"## [Unreleased]\n\n## [{version}] - 2026-01-09\n\n### Added\n\n- More.\n"))
        self.R.release(version, self.home)
        commit(self.home, f"release {version}")
        git(self.home, "tag", "-a", f"v{version}", "-m", version)

    def test_gather_intake_splice_register_align_round_trip(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        agents = repo / ".agents"
        new = a_proposal(agents, "Seen in a repository of this kind.", target="new-idea")
        weak = a_proposal(agents, "Seen once.", target="weak-idea", lacks="refused: already the default behaviour")
        commit(repo, "harvest")

        gathered = self.R.gather([repo], self.root / "out", self.home)
        result = self.R.intake(self.root / "out", "0.0.2", self.home)

        self.assertEqual(gathered["carriers"]["one"]["forked"], [])
        self.assertEqual(result["queued"], ["new-idea"])
        self.assertEqual(sorted(result["received"]), sorted([new.stem, weak.stem]))
        self.assertIn("new-idea — A claim with no project noun.", (self.home / "meta/tracking/candidates.md").read_text())
        self.assertEqual(result["refused"], ["weak-idea"])
        self.assertNotIn("weak-idea", (self.home / "meta/tracking/candidates.md").read_text())
        self.assertIn("`weak-idea` | refused: already the default behaviour", (self.home / "meta/tracking/history.md").read_text())
        ledger = (self.home / "meta/tracking/received.md").read_text()
        self.assertIn(f"| `{new.stem}` | 0.0.2 | queued as `new-idea` |", ledger)
        self.assertNotIn(B.stored_carrier_id(repo), ledger)
        self.assertEqual(self.R.intake(self.root / "out", "0.0.2", self.home)["skipped"], 2)
        self.release_again("0.0.2")
        self.splice(repo)
        self.assertTrue(new.exists() and weak.exists())
        self.assertEqual({pid for pid, _ in B.prune_proposals(agents)}, {new.stem, weak.stem})
        self.assertEqual(list((agents / "proposals").glob("p-*.md")), [])
        commit(repo, "prune")
        self.R.register([repo], "2026-01-10", self.home)
        self.assertEqual(self.R.align([repo], self.home), [])
        # work built in the home after the release does not unalign a carrier that equals its tag
        (self.home / ".agents/method/prompt-update.md").write_text("built after the release\n")
        release().write_checksums(self.home / ".agents")
        self.assertEqual(self.R.align([repo], self.home), [])

    def test_a_worktree_is_remembered_as_its_repository(self) -> None:
        import tomllib

        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        commit(repo, "bundle")
        tree = self.root / "scratch-worktree"
        git(repo, "worktree", "add", "-q", str(tree), "-b", "elsewhere")
        manifest = self.root / "config/agent-guides/carriers.toml"
        manifest.parent.mkdir(parents=True)

        self.R.register([tree], "2026-01-07", self.home, manifest=manifest)

        data = tomllib.loads(manifest.read_text())
        self.assertEqual(data["carriers"], [str(repo.resolve())])
        self.assertEqual([r["path"] for r in data["carrier"]], [str(repo.resolve())])
        self.assertEqual(data["carrier"][0]["name"], "one")

    def test_register_remembers_names_and_paths_only_in_the_local_manifest(self) -> None:
        import tomllib

        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        manifest = self.root / "config/agent-guides/carriers.toml"
        manifest.parent.mkdir(parents=True)
        other = str(self.root / "elsewhere")
        manifest.write_text(f'carriers = ["{other}"]\n')
        registry = (self.home / "meta/tracking/carriers.md")

        self.R.register([repo], "2026-01-07", self.home, manifest=manifest)

        data = tomllib.loads(manifest.read_text())
        self.assertEqual(data["carriers"], [other, str(repo)])
        self.assertEqual([(r["name"], r["version"], r["seen"]) for r in data["carrier"]], [("one", "0.0.1", "2026-01-07")])
        self.assertEqual(data["carrier"][0]["carrier"], B.stored_carrier_id(repo))
        self.assertNotIn(str(repo), registry.read_text())
        self.assertNotIn("| one |", registry.read_text())

    def test_carriers_names_a_bootstrap_with_no_carrier_file_and_records_no_empty_id(self) -> None:
        import tomllib

        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        paused = make_carrier(self.root, "paused")  # started from the template: a release, no carrier.toml yet
        (paused / ".agents/README.md").write_text(README.format(version="0.0.1"))
        manifest = self.root / "config/agent-guides/carriers.toml"
        manifest.parent.mkdir(parents=True)
        manifest.write_text(f'carriers = ["{repo}", "{paused}"]\n')
        out = io.StringIO()

        with mock.patch.object(B, "MANIFEST", manifest), contextlib.redirect_stdout(out):
            code = self.R.main(["carriers"])

        self.assertEqual(code, 0, out.getvalue())
        self.assertIn("paused: not a carrier yet (no carrier.toml)", out.getvalue())
        data = tomllib.loads(manifest.read_text())
        self.assertEqual([r["name"] for r in data["carrier"]], ["one"])
        self.assertEqual(data["carriers"], [str(repo), str(paused)])

    def test_the_local_manifest_is_never_written_inside_a_repository(self) -> None:
        with self.assertRaisesRegex(self.R.RefusedError, "outside every one"):
            self.R.remember([], self.home / "meta/carriers.toml")

    def test_gather_says_how_many_offered_proposals_were_already_received(self) -> None:
        """A carrier behind the release that took its proposals in keeps offering them: it never saw the
        RECEIVED list that tells it what to prune. On 2026-12-01 a gather reported 129 proposals of which
        128 had been taken in six releases earlier, and two agents were spent finding that out. The
        gather already loads the received set for another purpose; it just never said so."""
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        agents = repo / ".agents"
        old = a_proposal(agents, "Seen in a repository of this kind.", target="old-idea")
        a_proposal(agents, "Seen in a repository of this kind.", target="fresh-idea")
        commit(repo, "harvest")
        received = self.home / "meta/tracking/received.md"
        received.parent.mkdir(parents=True, exist_ok=True)
        received.write_text("# Proposals received\n\n| Proposal | Received at | Verdict |\n|---|---|---|\n"
                            f"| `{old.stem}` | 0.0.2 | admitted |\n")

        report = self.R.gather([repo], self.root / "out", self.home)

        entry = report["carriers"]["one"]
        self.assertEqual(entry["already_received"], [old.stem])
        self.assertIn("1 already received", (self.root / "out" / "gather.md").read_text())

    def test_a_fork_with_rewritten_checksums_is_still_named_by_gather(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        note = repo / ".agents/knowledge/notes/active/alpha.md"
        note.write_text(note.read_text() + "\na local edit\n")
        release().write_checksums(repo / ".agents")
        commit(repo, "fork, hidden")

        gathered = self.R.gather([repo], self.root / "out", self.home)

        self.assertIn("knowledge/notes/active/alpha.md: differs from the tagged release", " ".join(gathered["carriers"]["one"]["forked"]))

    def test_a_nearby_privacy_warning_is_listed_but_holds_no_proposal_back(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        rid, noun = "r-" + "4c1d2e", "pay" + "roll service"
        a_proposal(repo / ".agents", f"The findings of {rid} came from\nthe {noun}, generalised.", target="nearby-one")
        commit(repo, "harvest")
        self.R.gather([repo], self.root / "out", self.home)
        result = self.R.intake(self.root / "out", "0.0.2", self.home)
        self.assertEqual(result["queued"], ["nearby-one"])
        self.assertEqual(result["privacy"], [])
        self.assertIn("id-beside-domain-nearby", " ".join(result["privacy_listed"]))
        ran = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[2] / "sources/bundle/tools/bundle.py"), "privacy", "--paths",
                              *map(str, (repo / ".agents/proposals").glob("p-*.md"))], cwd=repo, capture_output=True, text=True)
        code, out = ran.returncode, ran.stdout + ran.stderr
        self.assertEqual(code, 0, out)
        self.assertIn("id-beside-domain-nearby", out)

    def test_a_proposal_quoting_the_release_is_not_held_for_the_quote(self) -> None:
        """Found 2026-12-04 on a carrier's pack: a proposal quoted a sentence of a shipped card, and the intake
        held it, because it read the quotes against the originals' tools and method, where the generated cards
        are not. The release is what carriers read, so a quote of it is the bundle's own words."""
        own = self.root / "release"
        (own / "knowledge/cards").mkdir(parents=True)
        (own / "knowledge/cards/a.md").write_text("A note says that an odd value is read as nothing at all, quietly.\n")
        item = {"kind": "knowledge", "target": "a-note", "claim": "Another occurrence.", "seen": "2026-12-01",
                "evidence": 'Extends the card\'s "an odd value is read as nothing at all" with a tool that did it.',
                "carrier": "r-aaaaaa", "action": "extends"}
        item["id"] = B.proposal_id(B.Proposal(**item))

        self.assertEqual({}, self.R.proposal_privacy([item], own=own))
        self.assertIn(item["id"], self.R.proposal_privacy([item], own=self.root / "elsewhere"))

    def test_a_topic_on_a_note_is_another_occurrence_of_that_note(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        note = next(p.stem for p in (self.home / "sources/notes").rglob("*.md"))
        a_proposal(repo / ".agents", "Seen again here.", target=note, topic="a-corner", action="extends")
        commit(repo, "harvest")
        self.R.gather([repo], self.root / "out", self.home)
        result = self.R.intake(self.root / "out", "0.0.2", self.home)
        self.assertEqual(result["queued"], [])
        self.assertIn(note, " ".join(result["duplicates"]))

    def test_an_intake_that_fails_before_writing_leaves_no_marker(self) -> None:
        (self.root / "out").mkdir()
        (self.root / "out/gather.json").write_text('{"packs": {}}')
        with self.assertRaises(Exception):
            self.R.intake(self.root / "out", "0.0.2", self.home)
        self.assertFalse((self.home / self.R.INTAKE_MARKER).exists())

    def test_a_frontier_reads_as_toml_whatever_its_quotes(self) -> None:
        for text in ('harvested_through = "2026-11-24"\n', "harvested_through = '2026-11-24'\n", 'harvested_through="2026-11-24" # c\n'):
            self.assertEqual(self.R._frontier(text), "2026-11-24", text)
        self.assertEqual(self.R._frontier("not toml = = \n"), "")

    def test_an_interrupted_intake_is_never_run_again_over_its_half_written_records(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        a_proposal(repo / ".agents", "Seen once.", target="new-idea")
        commit(repo, "harvest")
        self.R.gather([repo], self.root / "out", self.home)
        real = self.R._insert_rows
        calls = []

        def interrupted(path, *args, **kwargs):  # noqa: ANN001, ANN002, ANN003
            calls.append(path)
            if path.name == "experiments.md":
                raise KeyboardInterrupt
            return real(path, *args, **kwargs)
        with mock.patch.object(self.R, "_insert_rows", interrupted), self.assertRaises(KeyboardInterrupt):
            self.R.intake(self.root / "out", "0.0.2", self.home)
        with self.assertRaisesRegex(self.R.RefusedError, "interrupted"):
            self.R.intake(self.root / "out", "0.0.2", self.home)
        self.assertEqual((self.home / "meta/tracking/candidates.md").read_text().count("new-idea —"), 1)

    def test_intake_keeps_another_occurrence_and_refuses_what_does_not_read_whole(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        agents = repo / ".agents"
        a_proposal(agents, "A second repository.", target="old-idea", action="extends", claim="Seen again here.", lacks="nothing")
        edited = a_proposal(agents, "Seen once.", target="edited-idea")
        edited.write_text(edited.read_text().replace("Seen once.", "Seen twice."))
        old_outbox(agents, ["| short | K |"])
        commit(repo, "harvest")
        gathered = self.R.gather([repo], self.root / "out", self.home)

        result = self.R.intake(self.root / "out", "0.0.1", self.home)

        queue = (self.home / "meta/tracking/candidates.md").read_text()
        self.assertIn("edited after it was written", " ".join(gathered["carriers"]["one"]["problems"]))
        self.assertIn("edited after it was written", " ".join(result["malformed"]))
        self.assertEqual(result["queued"], ["short"])
        self.assertIn("| short — short | K | not given in the row | (the row gives no evidence) (First seen: not given)", queue)
        self.assertEqual(len(result["received"]), 2)
        self.assertIn("## Offered again, to merge", queue)
        self.assertIn("extends old-idea — Seen again here.", queue.split("## Offered again")[1])

    def test_intake_groups_by_target_and_topic_and_a_pack_carries_the_topic(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        agents = repo / ".agents"
        a_proposal(agents, "A second repository.", target="old-idea", action="extends", claim="Seen again here.", lacks="nothing")
        a_proposal(agents, "Seen once.", target="a-method-file", topic="first-gate", action="extends", claim="A first topic.")
        commit(repo, "harvest")
        other = make_carrier(self.root, "two")
        B.mint_carrier_id(other, upstream="r-aaaaaa")
        self.splice(other)
        a_proposal(other / ".agents", "Seen once.", target="a-method-file", topic="second-gate", action="extends", claim="A second topic.")
        pack = self.root / "pack.tar"
        B.pack_proposals(other / ".agents", pack)

        self.R.gather([repo], self.root / "out", self.home, packs=[pack])
        result = self.R.intake(self.root / "out", "0.0.1", self.home)

        queue = (self.home / "meta/tracking/candidates.md").read_text()
        self.assertEqual(result["queued"], ["a-method-file/first-gate", "a-method-file/second-gate"])
        self.assertEqual(len(result["received"]), 3)
        self.assertIn("extends old-idea — Seen again here.", queue.split("## Offered again")[1])
        self.assertIn("extends a-method-file/first-gate — A first topic.", queue.split("## Offered again")[0])
        self.assertIn("extends a-method-file/second-gate — A second topic.", queue.split("## Offered again")[0])
        self.assertEqual(self.R.slug_of("extends a-method-file/first-gate — A first topic."), "a-method-file/first-gate")

    def test_gather_names_and_intake_refuses_a_proposal_that_fails_privacy_or_warns_unanswered(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        agents = repo / ".agents"
        count = "about " + "4," + "812" + " rows a day"
        a_proposal(agents, "In one repository of this kind, once.", target="clean-idea")
        a_proposal(agents, "Write to " + "jdoe" + "@" + "corp-mail.io" + " for it.", target="leaky-idea")
        a_proposal(agents, f"It handled {count}.", target="unanswered-idea")
        a_proposal(agents, f"It handled {count}. " + "privacy" + "-allow: a generic order of magnitude, the owner said so",
                   target="answered-idea")
        commit(repo, "harvest")

        gathered = self.R.gather([repo], self.root / "out", self.home)
        result = self.R.intake(self.root / "out", "0.0.1", self.home)

        named = " ".join(gathered["carriers"]["one"]["privacy"])
        self.assertIn("FAIL email", named)
        self.assertIn("WARN exact-count", named)
        self.assertIn("privacy", (self.root / "out/gather.md").read_text())
        queue = (self.home / "meta/tracking/candidates.md").read_text()
        self.assertIn("clean-idea", queue)
        self.assertIn("answered-idea", queue)
        self.assertNotIn("leaky-idea", queue)
        self.assertNotIn("unanswered-idea", queue)
        self.assertEqual(len(result["received"]), 2)
        self.assertEqual(len(result["privacy"]), 2, result["privacy"])

    def test_the_home_gathered_as_a_carrier_is_read_for_its_proposals_only(self) -> None:
        a_proposal(self.home / ".agents", "Seen in the home.", target="home-idea")
        (self.home / "sources/bundle/method/prompt-context.md").write_text(CONTEXT + "\nbeing written\n")
        self.R.build(self.home)

        gathered = self.R.gather([self.home], self.root / "out", self.home)

        self.assertEqual(gathered["carriers"]["home"]["forked"], [])
        self.assertEqual([p["target"] for p in gathered["carriers"]["home"]["proposals"]], ["home-idea"])

    def test_a_forked_carrier_is_named_by_gather(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        note = repo / ".agents/knowledge/notes/active/alpha.md"
        note.write_text(note.read_text() + "\na local edit\n")
        commit(repo, "fork")

        gathered = self.R.gather([repo], self.root / "out", self.home)

        self.assertIn("knowledge/notes/active/alpha.md", " ".join(gathered["carriers"]["one"]["forked"]))

    def test_an_old_outbox_becomes_proposals_with_the_ids_gather_gave_them(self) -> None:
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        old_outbox(repo / ".agents", ["| kept-idea — never gathered | K | nothing | a repository | 2026-01-06 |"])
        commit(repo, "harvest on 0.0.23")
        gathered = self.R.gather([repo], self.root / "out", self.home)
        offered = [p["id"] for p in gathered["carriers"]["one"]["proposals"]]

        actions = self.splice(repo)

        agents = repo / ".agents"
        self.assertIn("convert 1 outbox rows into proposals/", actions)
        self.assertFalse((agents / "tracking").exists())
        self.assertEqual([p.stem for p in (agents / "proposals").glob("p-*.md")], offered)
        self.assertEqual(B.verify_problems(agents), [])

    def test_a_bundle_on_a_branch_not_checked_out_is_found(self) -> None:
        repo = init_repo(self.root / "two")
        commit(repo, "start")
        start = git(repo, "branch", "--show-current").strip()
        git(repo, "switch", "-q", "-c", "agents")
        (repo / ".agents").mkdir()
        (repo / ".agents/README.md").write_text(B.dump_frontmatter({"bundle": "agent-guides", "version": "0.0.3"}) + "\n# Guides\n")
        commit(repo, "the bundle")
        git(repo, "switch", "-q", start)

        self.assertFalse((repo / ".agents").exists())
        self.assertEqual(self.R.bundle_branches(repo), [("agents", "0.0.3")])

    def a_carrier_whose_bundle_is_on_a_branch(self, name: str) -> Path:
        repo = init_repo(self.root / name)
        commit(repo, "start")
        start = git(repo, "branch", "--show-current").strip()
        git(repo, "switch", "-q", "-c", "agents")
        (repo / ".agents").mkdir()
        (repo / ".agents/README.md").write_text(B.dump_frontmatter({"bundle": "agent-guides", "version": "0.0.3"}) + "\n# Guides\n")
        commit(repo, "the bundle")
        git(repo, "switch", "-q", start)
        return repo

    def test_align_reports_it_not_aligned_with_its_branches(self) -> None:
        one = make_carrier(self.root, "one")
        B.mint_carrier_id(one, upstream="r-aaaaaa")
        self.splice(one)
        commit(one, "bundle")
        two = self.a_carrier_whose_bundle_is_on_a_branch("two")

        problems = self.R.align([one], self.home, missing=(two,))

        self.assertIn("two: no bundle on disk; a bundle on agents (0.0.3)", problems)
        self.assertTrue(any(p.startswith("one: ") for p in problems))

    def test_gather_says_not_read(self) -> None:
        one = make_carrier(self.root, "one")
        B.mint_carrier_id(one, upstream="r-aaaaaa")
        self.splice(one)
        commit(one, "bundle")
        two = self.a_carrier_whose_bundle_is_on_a_branch("two")

        self.R.gather([one], self.root / "out", self.home, missing=(two,))

        text = (self.root / "out/gather.md").read_text()
        self.assertIn("two — not read: no bundle on disk", text)
        self.assertIn("# Gather — 1 carrier, 1 not read", text)

    def test_gather_names_a_later_harvest_left_on_a_branch(self) -> None:
        # 0.0.34: fifteen carriers' harvests sat on unmerged branches, so gather read the checkout's old frontier
        # and none of the branch's proposals, and nothing said so.
        one = make_carrier(self.root, "one")
        B.mint_carrier_id(one, upstream="r-aaaaaa")
        self.splice(one)
        commit(one, "bundle")
        start = git(one, "branch", "--show-current").strip()
        git(one, "switch", "-q", "-c", "chore/harvest")
        toml = one / ".agents/carrier.toml"
        toml.write_text(toml.read_text() + 'harvested_through = "2026-11-24"\n')
        (one / ".agents/proposals/p-0123456789.md").write_text("---\nproposal: p-0123456789\n---\n# Proposal: x\n")
        commit(one, "harvest")
        git(one, "switch", "-q", start)

        self.assertEqual(self.R.later_harvests(one), ["chore/harvest: frontier 2026-11-24 (the checkout: none), 1 proposal the checkout lacks"])
        self.R.gather([one], self.root / "out", self.home)
        self.assertIn("a later harvest on chore/harvest", (self.root / "out/gather.md").read_text())

    def test_a_path_that_is_not_a_repository_is_not_read_instead_of_a_traceback(self) -> None:
        one = make_carrier(self.root, "one")
        B.mint_carrier_id(one, upstream="r-aaaaaa")
        self.splice(one)
        commit(one, "bundle")
        plain = self.root / "plain"
        plain.mkdir()

        self.assertEqual(self.R.bundle_branches(plain), [])
        self.R.gather([one], self.root / "out", self.home, missing=(plain,))
        problems = self.R.align([one], self.home, missing=(plain,))

        self.assertIn("plain — not read: no bundle on disk", (self.root / "out/gather.md").read_text())
        self.assertIn("plain: no bundle on disk", problems)

    def test_align_reports_a_carrier_with_no_id_and_checks_the_others(self) -> None:
        one = make_carrier(self.root, "one")
        B.mint_carrier_id(one, upstream="r-aaaaaa")
        self.splice(one)
        commit(one, "bundle")
        bare = make_carrier(self.root, "bare")
        (bare / ".agents/README.md").write_text(README.format(version="0.0.1"))

        problems = self.R.align([one, bare], self.home)

        self.assertIn("bare: no carrier id in carrier.toml", problems)
        self.assertTrue(any(p.startswith("one: ") for p in problems))

    def test_the_commands_hand_the_missing_paths_on(self) -> None:
        one = make_carrier(self.root, "one")
        plain = self.root / "plain"
        plain.mkdir()
        for command in ("align", "gather"):
            argv = [command, str(one), str(plain)] + (["--out", str(self.root / "o")] if command == "gather" else [])
            with mock.patch.object(self.R, command, return_value=[] if command == "align" else {}) as called, \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                code = self.R.main(argv)
            self.assertEqual(code, 0)
            self.assertEqual(called.call_args.kwargs["missing"], (plain.resolve(),))
            self.assertIn("not read: no bundle on disk: plain", out.getvalue())

    def test_a_splice_leaves_the_carriers_installed_skills_current(self) -> None:
        """Counted 2026-12-23: thirteen of fourteen carriers failed `verify` straight after a splice, for this and
        nothing else, and every splice paid the command once per carrier, by hand (`i-5ed7e8-0da804`)."""
        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        B.install_skills(repo, repo / ".agents")
        commit(repo, "the first carry")
        skill = self.home / "sources/bundle/method/skills/close/SKILL.md"
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text('---\nname: "close"\ndescription: "Closes a session."\n---\n\nA line the next release adds.\n')
        self.release_again("0.0.2")

        self.splice(repo)

        installed = repo / ".claude/skills/close/SKILL.md"
        self.assertTrue(installed.is_file(), "the carrier holds the skill, or this test checks nothing")
        self.assertIn("A line the next release adds.", installed.read_text(),
                      "the splice changed the base, so what is installed from it carries the change")
        self.assertEqual([], B.installed_skill_problems(repo, repo / ".agents"),
                         "and `verify` has nothing to say about it straight after the splice")

    def test_a_splice_report_names_every_path_it_removes(self) -> None:
        actions = ["write README.md", "remove method/old.md", "remove tools/gone.py", "write SHA256SUMS"]

        lines = self.R.splice_report("one", actions, write=False, backup=None)

        self.assertEqual(lines[0], "one: would splice 2 files, remove 2")
        self.assertEqual(lines[1:], ["  - method/old.md", "  - tools/gone.py"])

    def test_splice_takes_no_list_of_rows_to_remove(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.R.main(["splice", "--taken", str(self.root)])

    def test_a_legacy_splice_keeps_the_carrier_file_it_already_has(self) -> None:
        repo = make_legacy(self.root, "old")
        own = {"log": "docs/log.md", "harvested_through": "2026-03-01", "harvested_gaps": ["2026-02-01..2026-02-03 unread"]}
        (repo / ".agents" / B.CARRIER_FILE).write_text(B.dump_carrier(own))
        commit(repo, "a carrier file")
        self.splice(repo, allow_dirty=True)
        data = B.read_carrier(repo / ".agents")
        self.assertEqual((data.get("log"), data.get("harvested_through"), data.get("harvested_gaps")),
                         (own["log"], own["harvested_through"], own["harvested_gaps"]))

    def test_a_carrier_on_the_old_layout_is_converted_and_keeps_its_own_fields(self) -> None:
        repo = make_legacy(self.root, "old")

        actions = self.splice(repo)

        agents = repo / ".agents"
        own = B.read_carrier(agents)
        self.assertEqual(own["carrier"], "r-bbbbbb")
        self.assertEqual(own["adopted"], "2025-12-01")
        self.assertEqual(own["adapted"], ["Spanish in the conversation, English in the repository; technical terms stay untranslated",
                                          "the gate is one command"])
        self.assertEqual(own["harvested_through"], "2026-01-03")
        self.assertFalse((agents / "roadmap.md").exists())
        self.assertFalse((agents / "method/prompt-sync.md").exists())
        self.assertIn("remove roadmap.md", actions)
        self.assertIn("convert 1 outbox rows into proposals/", actions)
        self.assertFalse((agents / "tracking").exists())
        (converted,), _ = B.proposals_of(agents)
        self.assertEqual((converted.target, converted.claim, converted.carrier, converted.base), ("mine", "learned here", "r-bbbbbb", "0.0.1"))
        self.assertEqual(B.verify_problems(agents), [])

    def test_an_old_layout_carrier_with_an_id_minted_since_is_converted(self) -> None:
        repo = make_legacy(self.root, "old")
        for path in (repo / ".agents/README.md", repo / ".agents/method/prompt-context.md"):
            path.write_text("\n".join(l for l in path.read_text().split("\n") if not l.startswith("carrier:")))
        B.write_carrier(repo / ".agents", {"carrier": "r-cccccc"})
        commit(repo, "id minted")

        self.splice(repo)

        self.assertEqual(B.read_carrier(repo / ".agents")["carrier"], "r-cccccc")
        (converted,), _ = B.proposals_of(repo / ".agents")
        self.assertEqual(converted.carrier, "r-cccccc")

    def test_lost_does_not_list_outbox_rows_taken_in_or_a_table_a_formatter_respaced(self) -> None:
        repo = make_legacy(self.root, "old")
        base = self.root / "base"
        base.mkdir()
        (base / "tracking").mkdir()
        (base / "tracking/candidates.md").write_text("| Candidate | Kind | Lacks | Evidence | First seen |\n|---|---|---|---|---|\n"
                                                    "| theirs — the release's | K | nothing | there | 2026-01-01 |\n")
        (repo / ".agents/tracking/candidates.md").write_text(
            "| Candidate | Kind | Lacks | Evidence | First seen |\n| --- | --- | --- | --- | --- |\n"
            "| theirs — the release's   | K    | nothing | there | 2026-01-01 |\n"
            "| mine — learned here | K | a second occurrence | here | 2026-01-03 |\n")

        found = self.R.lost(base, {"old": repo / ".agents"}, self.home)
        self.assertEqual([line for _, rel, line in found if rel.startswith("tracking/")], [])

    def test_what_an_old_layout_carrier_added_outside_its_rows_stops_the_conversion(self) -> None:
        repo = make_legacy(self.root, "old")
        (repo / ".agents/tracking/experiments.md").write_text("## Queued\n\n| Note | Experiment | Cost | Would change |\n"
                                                              "|---|---|---|---|\n| alpha | a new experiment | hours | its boundary |\n")
        commit(repo, "queued an experiment")

        with self.assertRaisesRegex(self.R.RefusedError, "neither rows to convert nor held by the home"):
            self.splice(repo)
        self.assertTrue((repo / ".agents/tracking/experiments.md").is_file())

    def test_a_pack_member_whose_id_is_not_its_name_is_not_taken_in(self) -> None:
        import tarfile

        repo = make_carrier(self.root, "one")
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.splice(repo)
        path = a_proposal(repo / ".agents", "Seen once.")
        pack = self.root / "pack.tar"
        with tarfile.open(pack, "w") as archive:
            archive.add(path, arcname="proposals/p-0000000000.md")

        report = self.R.gather([repo], self.root / "out", self.home, packs=[pack])

        self.assertEqual(report["packs"]["pack.tar"]["proposals"], [])
        self.assertIn("not its file name", " ".join(report["packs"]["pack.tar"]["problems"]))

    def test_old_headers_that_disagree_are_refused(self) -> None:
        repo = make_legacy(self.root, "old")
        context = repo / ".agents/method/prompt-context.md"
        context.write_text(context.read_text().replace('"the gate is one command"', '"another gate"'))

        with self.assertRaisesRegex(self.R.RefusedError, "disagree"):
            self.R.legacy_own_fields(repo / ".agents")

    def test_a_carrier_outside_the_workspace_is_not_written(self) -> None:
        inside, outside = make_carrier(self.root, "inside"), make_carrier(self.root, "outside")

        with self.assertRaises(B.OutsideWorkspaceError):
            self.splice(outside, scope=[inside])


class Queue(Base):
    def test_a_queued_candidate_without_its_slug_fails_the_check(self) -> None:
        R = release()
        home = make_home(self.root)
        self.assertEqual(R.queue_problems(home), [])
        queue = home / "meta/tracking/candidates.md"
        queue.write_text(queue.read_text() + "| **A claim in bold, with no slug.** | K | nothing | here | 2026-01-01 | 0.0.1 |\n")

        self.assertIn("does not open with its slug", "\n".join(R.queue_problems(home)))

    def test_a_slug_naming_a_method_document_and_its_section_passes(self) -> None:
        """The intake writes a proposal's slug as it came, and a method change names `document/section` (0.0.44's
        cut was refused on nine such rows the intake itself had written)."""
        R = release()
        home = make_home(self.root)
        queue = home / "meta/tracking/candidates.md"
        queue.write_text(queue.read_text()
                         + "| extends plan/running-unattended — a claim | K | nothing | here | 2026-01-01 | 0.0.1 |\n"
                         + "| bundle-tool/integer-carrier-fields — a claim | K | nothing | here | 2026-01-01 | 0.0.1 |\n")
        self.assertEqual(R.queue_problems(home), [])


class TrackingSlugs(Base):
    def test_a_slug_claimed_as_a_file_must_name_one_and_a_gone_one_is_not_a_false_positive(self) -> None:
        R = release()
        home = make_home(self.root)
        notes = home / "sources/notes/active"
        notes.mkdir(parents=True, exist_ok=True)
        (notes / "a-real-note.md").write_text("---\nslug: a-real-note\n---\n")
        track = home / "meta/tracking"
        (track / "history.md").write_text(
            "| Candidate | Where it went |\n|---|---|\n"
            "| `a-real-note` | **admitted as a note at 0.0.1** |\n"
            "| `an-invented-one` | **admitted as a note at 0.0.1** |\n"
            "| `a-refused-idea` | refused: a preference |\n"
            "| `folded-idea` | **folded** into `a-real-note` |\n")
        (track / "experiments.md").write_text("| Note | Experiment | Cost | Would change |\n|---|---|---|---|\n"
                                             "| a-real-note | run it | x | y |\n| a-ghost-note | run it | x | y |\n")
        (track / "retired.md").write_text("| Date | Note | W | E | R |\n|---|---|---|---|---|\n"
                                          "| 2026-01-01 | [vanished](../../sources/notes/retired/vanished.md) | s | e | r |\n")

        problems, warnings = R.tracking_slug_problems(home)

        self.assertEqual(len(problems), 2, problems)
        self.assertTrue(any("an-invented-one" in p for p in problems), problems)
        self.assertTrue(any("vanished.md" in p for p in problems), problems)
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("a-ghost-note", warnings[0])

    def test_a_method_slug_resolves_against_the_queue_and_cannot_silence_an_invented_one(self) -> None:
        """The column is headed *Note*, so an experiment on a rule of the method writes `method:<slug>` and
        resolves against this file's own *Queued* table. The first attempt at this merely skipped anything
        holding a colon, which made the prefix a silencer: any invented slug could be hidden by writing
        `method:` in front of it, and a `method:` run with no queued row was never reported. Found by the
        phase's review on 2026-11-27."""
        R = release()
        home = make_home(self.root)
        track = home / "meta/tracking"
        (track / "history.md").write_text("| Candidate | Where it went |\n|---|---|\n")
        (track / "experiments.md").write_text(
            "## Queued\n\n| Note | Experiment | Cost | Would change |\n|---|---|---|---|\n"
            "| method:a-method-rule | count them | per session | whether the rule earns its place |\n"
            "| a-queued-ghost | run it | x | y |\n\n"
            "## Run\n\n| Date | Note | Where | What was run | Result | Verdict |\n|---|---|---|---|---|---|\n"
            "| 2026-01-01 | method:a-method-rule | somewhere | a count | a result | confirms |\n"
            "| 2026-01-02 | method:never-queued | somewhere | a count | a result | confirms |\n"
            "| 2026-01-03 | a-run-of-nothing | somewhere | a count | a result | confirms |\n")

        _, warnings = R.tracking_slug_problems(home)

        joined = "\n".join(warnings)
        self.assertNotIn("method:a-method-rule", joined, warnings)      # queued, so resolved
        self.assertIn("method:never-queued", joined, warnings)          # the prefix is not a silencer
        self.assertIn("a-queued-ghost", joined, warnings)               # a queued row still resolves to a note
        self.assertIn("a-run-of-nothing", joined, warnings)


class Ledger(Base):
    def test_nothing_is_discarded_by_age_and_the_ledger_names_every_idea_met(self) -> None:
        R = release()
        home = make_home(self.root)
        for n in (2, 3, 4):
            changelog = home / "sources/bundle/CHANGELOG.md"
            changelog.write_text(changelog.read_text().replace("## [Unreleased]\n", f"## [Unreleased]\n\n## [0.0.{n}] - 2026-02-0{n}\n\n- More.\n"))
            R.release(f"0.0.{n}", home)
            commit(home, f"release 0.0.{n}")
            git(home, "tag", "-a", f"v0.0.{n}", "-m", f"0.0.{n}")
        history = home / "meta/tracking/history.md"
        history.write_text(history.read_text() + "\n| Candidate | Where it went |\n|---|---|\n| `dropped-idea` | dropped: the default already does it |\n")
        R.build(home)

        ledger = (home / "meta/tracking/INDEX.md").read_text()

        self.assertEqual(R.funnel(home)["by_releases_waited"], {"3": 1})
        self.assertFalse(hasattr(R, "triage"))
        self.assertIn("- `old-idea` — K, since 0.0.1", ledger)
        self.assertIn("- `dropped-idea` — dropped: the default already does it", ledger)
        self.assertIn("- `gone` — superseded", ledger)
        self.assertEqual(R.build(home, check=True), [])
        history.write_text(history.read_text() + "| `another` | refused |\n")
        self.assertIn("meta/tracking/INDEX.md", "\n".join(R.build(home, check=True)))


class Cut(Base):
    """The cut as a build rule: the original keeps the full block, the release ships the short one."""

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.home = make_home(self.root)
        self.original = self.home / "sources/bundle/method/prompt-bootstrap.md"
        self.built = self.home / ".agents/method/prompt-bootstrap.md"

    def block(self, full: str, short: str, name: str = "") -> None:
        self.original.write_text(self.original.read_text()
                                 + f"\n<!-- release: short{' ' + name if name else ''} -->\n{full}\n"
                                   f"<!-- release: as -->\n{short}\n<!-- /release -->\n")

    def ledger(self, *rows: str) -> None:
        (self.home / self.R.CUT_LEDGER).write_text(
            "# Ledger of the cut\n\n" + self.R.CUT_LEDGER_HEADER + "\n|---|---|---|---|\n" + "".join(r + "\n" for r in rows))

    def test_the_short_form_ships_and_the_full_one_stays_in_the_home(self) -> None:
        self.block("**Never** fold another session's work, in five rounds.", "**Never** fold another session's work.")
        self.ledger("| sources/bundle/method/prompt-bootstrap.md | * | five | dropped: the rounds are in §21.4 |")
        self.R.build(self.home)

        self.assertIn("in five rounds", self.original.read_text())
        self.assertNotIn("in five rounds", self.built.read_text())
        self.assertIn("**Never** fold another session's work.", self.built.read_text())
        self.assertNotIn("release: short", self.built.read_text())
        self.assertEqual(self.R.build(self.home, check=True), [])

    def test_an_empty_short_form_is_a_home_only_block(self) -> None:
        self.block("Only for the home.", "")
        self.ledger("| sources/bundle/method/prompt-bootstrap.md | * | only | dropped: home only |")
        self.R.build(self.home)

        self.assertNotIn("Only for the home.", self.built.read_text())

    def test_a_drop_with_no_ledger_row_fails_the_build(self) -> None:
        self.block("The gate runs on every `intermediate` tree.", "The gate runs.", name="commit-split")
        with self.assertRaisesRegex(self.R.BuildError, "commit-split.*every"):
            self.R.build(self.home)
        self.ledger("| sources/bundle/method/prompt-bootstrap.md | commit-split | every | dropped: in the topic |")
        with self.assertRaisesRegex(self.R.BuildError, "intermediate"):
            self.R.build(self.home)
        self.ledger("| sources/bundle/method/prompt-bootstrap.md | commit-split | every | dropped: in the topic |",
                    "| sources/bundle/method/prompt-bootstrap.md | commit-split | `intermediate` | kept at the topic |")
        self.R.build(self.home)
        self.assertEqual(self.R.build(self.home, check=True), [])

    def test_a_malformed_or_unclosed_marker_is_refused(self) -> None:
        self.original.write_text(self.original.read_text() + "\n<!-- release: shrt -->\nx\n")
        with self.assertRaisesRegex(self.R.BuildError, "not a marker the build knows"):
            self.R.build(self.home)
        self.original.write_text(self.original.read_text().replace("release: shrt", "release: short"))
        with self.assertRaisesRegex(self.R.BuildError, "has no"):
            self.R.build(self.home)

    def test_a_skill_ships_its_release_description_and_the_home_installs_the_full_one(self) -> None:
        skill = self.home / "sources/bundle/method/skills/close/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text('---\nname: close\ndescription: "The long description, with every trigger phrase."\n'
                         'release_description: "The short one."\n---\n\n# Close\n')
        self.R.build(self.home)
        shipped = (self.home / ".agents/method/skills/close/SKILL.md").read_text()

        self.assertIn('description: "The short one."', shipped)
        self.assertNotIn("release_description", shipped)
        self.assertNotIn("every trigger phrase", shipped)
        B.install_skills(self.home, self.home / ".agents")
        installed = (self.home / ".claude/skills/close/SKILL.md").read_text()
        self.assertIn("every trigger phrase", installed)
        self.assertNotIn("release_description", installed)
        self.assertEqual(B.installed_skill_problems(self.home, self.home / ".agents"), [])


class Manifest(Base):
    """`MANIFEST.md`'s checked limits: the export does not grow, the descriptions every turn loads, the hand-off."""

    def tree(self) -> Path:
        root = self.root / "home"
        skill = root / ".agents/method/skills/close/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("---\nname: close\ndescription: Close the session.\n---\n\nBody.\n")
        (root / ".agents/README.md").write_text("A bundle.\n")
        (root / "meta").mkdir()
        (root / "meta/roadmap.md").write_text("# Roadmap\n\n## Where we are\n\nOne two three.\n\n## Next\n\n" + "word " * 900)
        return root

    def test_a_tree_within_every_limit_passes(self) -> None:
        R = release()
        self.assertEqual(R.manifest_problems(self.tree(), export_cap=10_000), [])

    def test_each_description_has_the_cap_of_its_kind(self) -> None:
        R = release()
        root = self.tree()
        skill = root / ".agents/method/skills/close/SKILL.md"
        skill.write_text("---\nname: close\ndescription: " + "x" * 751 + "\n---\n\nBody.\n")
        self.assertIn("close", "\n".join(R.manifest_problems(root, export_cap=10_000, descriptions_cap=10_000)))
        skill.write_text("---\nname: close\ndescription: " + "x" * 750 + "\n---\n\nBody.\n")
        self.assertEqual(R.manifest_problems(root, export_cap=10_000, descriptions_cap=10_000), [])
        other = root / ".agents/method/skills/unknown/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("---\nname: unknown\ndescription: Short.\n---\n\nBody.\n")
        self.assertIn("no kind", "\n".join(R.manifest_problems(root, export_cap=10_000, descriptions_cap=10_000)))

    def test_each_limit_crossed_fails(self) -> None:
        R = release()
        root = self.tree()
        self.assertIn("descriptions", "\n".join(R.manifest_problems(root, export_cap=10_000, descriptions_cap=5)))
        (root / "meta/roadmap.md").write_text("## Where we are\n\n" + "word " * 501 + "\n## Next\n")
        self.assertIn("hand-off", "\n".join(R.manifest_problems(root, export_cap=10_000)))
        # a heading with trailing spaces or CRLF is still read, and a missing section is a problem, never a pass
        (root / "meta/roadmap.md").write_text("## Where we are  \r\n\r\n" + "word " * 501 + "\r\n## Next\r\n")
        self.assertIn("hand-off", "\n".join(R.manifest_problems(root, export_cap=10_000)))
        (root / "meta/roadmap.md").write_text("# Roadmap\n\n## Next\n")
        self.assertIn("no *Where we are*", "\n".join(R.manifest_problems(root, export_cap=10_000)))

    def test_check_warns_and_passes_over_the_export_cap(self) -> None:
        R = release()
        root = self.tree()
        self.assertNotIn("export", "\n".join(R.manifest_problems(root, export_cap=10)))
        message = R.export_over_cap(root, export_cap=10)
        self.assertRegex(message, r"^the export ships \d+ bytes, over the manifest's cap of 10; shrink it before the cut$")
        self.assertIsNone(R.export_over_cap(root, export_cap=10_000))

    def test_check_prints_the_export_overrun_as_a_warn_not_a_problem(self) -> None:
        R = release()
        home = make_home(self.root)
        with mock.patch.object(R, "EXPORT_CAP", 10):
            problems, notes = R.check(home)
        self.assertTrue([n for n in notes if "WARN" in n and "the export ships" in n])
        self.assertFalse([p for p in problems if "the export ships" in p])


class PrivacyRatchet(Base):
    """`check` reads the home's records against the baseline (`d-5ed7e8-af36e9`), and the release holds no warning."""

    WARNED = "It took " + "1," + "017" + " runs to see it."

    def test_a_new_warning_in_the_records_fails_and_a_known_one_is_counted(self) -> None:
        R = release()
        home = make_home(self.root)
        roadmap = home / "meta/roadmap.md"
        roadmap.write_text(roadmap.read_text() + "\n" + self.WARNED + "\n")

        problems, _ = R.check(home)
        self.assertTrue([p for p in problems if "meta/roadmap.md" in p and "exact-count" in p and "new" in p], problems)

        fingerprint = B.privacy_fingerprint("meta/roadmap.md", "exact-count", self.WARNED)
        (home / "meta/tracking/privacy-baseline.txt").write_text("# baseline\n" + fingerprint + "\n")
        problems, notes = R.check(home)
        self.assertFalse([p for p in problems if "exact-count" in p], problems)
        self.assertTrue([n for n in notes if "1 known" in n], notes)

    def test_a_stale_fingerprint_is_reported_not_failed(self) -> None:
        R = release()
        home = make_home(self.root)
        gone = B.privacy_fingerprint("meta/roadmap.md", "exact-count", "a line no longer there")
        (home / "meta/tracking/privacy-baseline.txt").write_text(gone + "\n")

        problems, notes = R.check(home)

        self.assertFalse([p for p in problems if "baseline" in p], problems)
        self.assertTrue([n for n in notes if "1 stale" in n], notes)

    def test_a_fingerprint_not_in_the_base_version_of_the_baseline_fails(self) -> None:
        # Shrink-only, enforced: against its version at the merge-base, the baseline may lose lines, never gain.
        R = release()
        home = make_home(self.root)
        git(home, "branch", "-M", "main")
        roadmap, baseline = home / "meta/roadmap.md", home / "meta/tracking/privacy-baseline.txt"
        roadmap.write_text(roadmap.read_text() + "\n" + self.WARNED + "\n")
        known = B.privacy_fingerprint("meta/roadmap.md", "exact-count", self.WARNED)
        baseline.write_text("# baseline\n" + known + "\n")
        commit(home, "docs: the baseline")
        git(home, "switch", "-q", "-c", "work")
        problems, _ = R.check(home)
        self.assertFalse([p for p in problems if "baseline" in p], problems)

        leak = "It took " + "2," + "345" + " runs to see it."
        roadmap.write_text(roadmap.read_text() + leak + "\n")
        added = B.privacy_fingerprint("meta/roadmap.md", "exact-count", leak)
        for how, text in (("hand-added", "# baseline\n" + known + "\n" + added + "\n"),
                          ("rewritten", "\n".join(sorted([known, added])) + "\n")):
            with self.subTest(how=how):
                baseline.write_text(text)
                problems, _ = R.check(home)
                self.assertTrue([p for p in problems if "privacy-baseline.txt" in p and "version at the base" in p], problems)
                self.assertFalse([p for p in problems if "a new warning" in p], problems)

        baseline.write_text("")  # shrunk to nothing: allowed, the warning is new again
        problems, _ = R.check(home)
        self.assertFalse([p for p in problems if "privacy-baseline.txt" in p and "version at the base" in p], problems)

    def test_any_warning_in_the_release_fails_whatever_the_baseline(self) -> None:
        R = release()
        home = make_home(self.root)
        readme = home / "sources/bundle/knowledge/README.md"
        readme.write_text(readme.read_text() + "\n" + self.WARNED + "\n")
        R.build(home)
        fingerprint = B.privacy_fingerprint("knowledge/README.md", "exact-count", self.WARNED)
        (home / "meta/tracking/privacy-baseline.txt").write_text(fingerprint + "\n")

        problems, _ = R.check(home)

        self.assertTrue([p for p in problems if "knowledge/README.md" in p and "release" in p
                         and not p.startswith("privacy: " + str(home))], problems)


class CommitCommand(Base):
    """`release.py commit -m MSG FILE...` (`d-5ed7e8-f61f95`): the gate on its own exit status, then only the
    named files committed, everything else left as it was."""

    PASS = (("tests", [sys.executable, "-c", "print('ran 3 tests: OK')"]),
            ("check", [sys.executable, "-c", "print('home check: passed')"]))

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.repo = init_repo(self.root / "repo")
        for name in ("a.md", "b.md", "c.md"):
            (self.repo / name).write_text(f"{name} one\n")
        commit(self.repo, "docs: start")

    def call(self, files: list[str], gate=None, message: str = "docs: a", stale=lambda root: []) -> tuple[int, str]:  # noqa: ANN001
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.R.commit_files(message, files, self.repo, gate=gate or self.PASS, stale=stale)
        return code, out.getvalue()

    def test_a_stale_release_names_the_files_to_add_rather_than_only_saying_to_build(self) -> None:
        """Counted three times in one session (2026-12-23): the refusal said *run build and name its files too*
        and left the caller to work out which. It already holds the answer — every problem begins with the path
        of the file that is wrong — so naming them turns a search into a copy."""
        problems = ["CHANGELOG.md: generated, and not what the sources produce (run `release.py build`)",
                    "tools/bundle.py: generated, and not what the sources produce (run `release.py build`)"]

        with self.assertRaises(self.R.RefusedError) as refused:
            self.call(["a.md"], stale=lambda root: problems)

        said = str(refused.exception)
        self.assertIn("CHANGELOG.md", said)
        self.assertIn("tools/bundle.py", said)

    def test_only_the_named_files_are_committed_and_the_rest_is_left_as_it_was(self) -> None:
        for name in ("a.md", "b.md", "c.md"):
            (self.repo / name).write_text(f"{name} two\n")
        git(self.repo, "add", "c.md")  # staged by someone else: stays staged, uncommitted

        code, out = self.call(["a.md"])

        self.assertEqual(code, 0, out)
        self.assertEqual(git(self.repo, "show", "--name-only", "--format=%s", "HEAD").split(), ["docs:", "a", "a.md"])
        status = git(self.repo, "status", "--porcelain").splitlines()
        self.assertEqual(sorted(status), [" M b.md", "M  c.md"])

    def test_a_failing_step_refuses_the_commit_and_prints_its_tail(self) -> None:
        (self.repo / "a.md").write_text("a two\n")
        # The output says OK; only the exit status says otherwise, and the status is what is read.
        failing = (("tests", [sys.executable, "-c", "import sys; print('\\n'.join(f'line {i}' for i in range(100))); "
                                                     "print('boom: one test failed'); sys.exit(1)"]),
                   ("check", [sys.executable, "-c", "print('home check: passed')"]))
        before = git(self.repo, "rev-parse", "HEAD")

        code, out = self.call(["a.md"], gate=failing)

        self.assertEqual(code, 1, out)
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), before)
        self.assertIn("boom: one test failed", out)
        self.assertNotIn("line 3\n", out)  # the tail, not the whole output
        self.assertIn("tests", out)
        self.assertEqual(git(self.repo, "status", "--porcelain").splitlines(), [" M a.md"])

    def test_every_step_runs_and_each_failure_is_named(self) -> None:
        (self.repo / "a.md").write_text("a two\n")
        both = (("tests", [sys.executable, "-c", "import sys; print('red one'); sys.exit(1)"]),
                ("check", [sys.executable, "-c", "import sys; print('red two'); sys.exit(3)"]))

        code, out = self.call(["a.md"], gate=both)

        self.assertEqual(code, 1, out)
        self.assertIn("red one", out)
        self.assertIn("red two", out)

    def test_an_empty_list_is_refused(self) -> None:
        with self.assertRaises(self.R.RefusedError):
            self.call([])
        with self.assertRaises(self.R.RefusedError):
            self.call(["a.md"], message="  ")

    def test_a_release_file_is_refused_while_the_build_is_stale(self) -> None:
        (self.repo / ".agents").mkdir()
        (self.repo / ".agents/x.md").write_text("x\n")
        ran = []
        gate = (("tests", [sys.executable, "-c", f"open({str(self.root / 'ran')!r}, 'w').write('1')"]),)

        with self.assertRaises(self.R.RefusedError) as caught:
            self.call([".agents/x.md"], gate=gate, stale=lambda root: ["x.md: differs from its build"])

        self.assertIn("build", str(caught.exception))
        self.assertFalse((self.root / "ran").exists(), ran)  # refused before the gate runs
        code, out = self.call([".agents/x.md"], gate=gate)
        self.assertEqual(code, 0, out)

    def test_the_gate_reads_what_is_committed_not_the_working_tree(self) -> None:
        # The named file's new text is in the export; an unnamed change and an untracked file are not.
        (self.repo / "a.md").write_text("a two\n")
        (self.repo / "b.md").write_text("b unfinished\n")
        (self.repo / "u.md").write_text("untracked\n")
        seen = {}

        def stale(root: Path) -> list[str]:
            seen.update(root=root, a=(root / "a.md").read_text(), b=(root / "b.md").read_text(),
                        u=(root / "u.md").exists())
            return []
        where = self.root / "cwd"
        gate = (("tests", [sys.executable, "-c", f"import os; open({str(where)!r}, 'w').write(os.getcwd())"]),)

        code, out = self.call(["a.md"], gate=gate, stale=stale)

        self.assertEqual(code, 0, out)
        self.assertNotEqual(Path(seen["root"]).resolve(), self.repo.resolve())
        self.assertEqual((seen["a"], seen["b"], seen["u"]), ("a two\n", "b.md one\n", False))
        self.assertEqual(Path(where.read_text()).resolve(), Path(seen["root"]).resolve())
        self.assertFalse(Path(seen["root"]).exists())  # the export is removed afterwards
        self.assertEqual(sorted(git(self.repo, "status", "--porcelain").splitlines()), [" M b.md", "?? u.md"])

    def test_a_stale_export_refuses_and_leaves_the_index_as_it_was(self) -> None:
        (self.repo / "a.md").write_text("a two\n")
        (self.repo / "c.md").write_text("c two\n")
        git(self.repo, "add", "c.md")
        before = git(self.repo, "rev-parse", "HEAD")

        with self.assertRaises(self.R.RefusedError) as caught:
            self.call(["a.md"], stale=lambda root: ["x.md: differs from its build"])

        self.assertIn("build", str(caught.exception))
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"), before)
        self.assertEqual(sorted(git(self.repo, "status", "--porcelain").splitlines()), [" M a.md", "M  c.md"])

    def test_sources_committed_without_their_built_release_are_refused(self) -> None:
        home = make_home(self.root / "h")
        readme = home / "sources/bundle/knowledge/README.md"
        readme.write_text(readme.read_text() + "\nA new line.\n")
        self.R.build(home)  # the working tree is current; what is named is not
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(self.R.RefusedError) as caught:
            self.R.commit_files("docs: x", ["sources/bundle/knowledge/README.md"], home, gate=self.PASS)
        self.assertIn("build", str(caught.exception))
        with contextlib.redirect_stdout(out):
            # the plugins carry the release too (`d-5ed7e8-8ef284`), so they are named with it
            code = self.R.commit_files("docs: x", ["sources/bundle/knowledge/README.md", ".agents", "plugins",
                                                   ".claude-plugin"], home, gate=self.PASS)
        self.assertEqual(code, 0, out.getvalue())

    def test_a_file_changed_in_the_same_second_at_the_same_size_is_exported_as_it_is(self) -> None:
        # Racy git: an index whose stat data the file still matches (same size, same second) trusts the old blob.
        # A scratch index copied from the real one carried that data, and the export held the stale file
        # (`i-5ed7e8-33c9b5`); an index read from HEAD carries none, so the named file is hashed as it is.
        (self.repo / "a.md").write_text("a two\n")
        git(self.repo, "add", "a.md")
        (self.repo / "a.md").write_text("a 2nd\n")
        seen = {}

        def stale(root: Path) -> list[str]:
            seen["a"] = (root / "a.md").read_text()
            return []

        code, out = self.call(["a.md"], stale=stale)

        self.assertEqual(code, 0, out)
        self.assertEqual(seen, {"a": "a 2nd\n"})
        self.assertEqual(git(self.repo, "show", "HEAD:a.md"), "a 2nd\n")

    def test_a_change_staged_but_not_named_is_neither_gated_nor_committed(self) -> None:
        # `git commit -- FILES` commits HEAD plus FILES: the gate reads the same, so a staged source cannot
        # make a release named alone look current while the commit holds a stale one.
        (self.repo / "a.md").write_text("a two\n")
        (self.repo / "c.md").write_text("c two\n")
        git(self.repo, "add", "c.md")
        seen = {}

        def stale(root: Path) -> list[str]:
            seen.update(a=(root / "a.md").read_text(), c=(root / "c.md").read_text())
            return []

        code, out = self.call(["a.md"], stale=stale)

        self.assertEqual(code, 0, out)
        self.assertEqual(seen, {"a": "a two\n", "c": "c.md one\n"})
        self.assertEqual(git(self.repo, "show", "HEAD:c.md"), "c.md one\n")
        self.assertEqual(sorted(git(self.repo, "status", "--porcelain").splitlines()), ["M  c.md"])

    def test_a_named_file_deleted_or_renamed_leaves_the_export_and_the_commit(self) -> None:
        (self.repo / "b.md").unlink()
        (self.repo / "c.md").rename(self.repo / "d.md")
        seen = {}

        def stale(root: Path) -> list[str]:
            seen.update(b=(root / "b.md").exists(), c=(root / "c.md").exists(), d=(root / "d.md").read_text())
            return []

        code, out = self.call(["b.md", "c.md", "d.md"], stale=stale)

        self.assertEqual(code, 0, out)
        self.assertEqual(seen, {"b": False, "c": False, "d": "c.md one\n"})
        self.assertEqual(sorted(git(self.repo, "ls-files").split()), ["a.md", "d.md"])
        self.assertEqual(git(self.repo, "status", "--porcelain"), "")

    def test_a_repository_with_no_commit_yet_commits_the_named_files(self) -> None:
        fresh = init_repo(self.root / "fresh")
        (fresh / "a.md").write_text("a\n")
        (fresh / "b.md").write_text("b\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.R.commit_files("docs: a", ["a.md"], fresh, gate=self.PASS, stale=lambda root: [])
        self.assertEqual(code, 0, out.getvalue())
        self.assertEqual(git(fresh, "ls-files").split(), ["a.md"])

    def test_every_step_reads_the_scratch_index_and_it_is_removed_on_every_way_out(self) -> None:
        # Inside the export git reads the scratch index, so a newly named file is tracked there
        # (`privacy --tracked` reads `git ls-files`); the index goes with the export, a refusal included.
        (self.repo / "new.md").write_text("new\n")
        listed, index = self.root / "listed", self.root / "index-path"
        probe = ("import os, subprocess; "
                 f"open({str(listed)!r}, 'w').write(subprocess.run(['git', 'ls-files'], capture_output=True, text=True).stdout); "
                 f"open({str(index)!r}, 'w').write(os.environ.get('GIT_INDEX_FILE', ''))")
        for code_out in (0, 1):
            with self.subTest(exit=code_out):
                gate = (("check", [sys.executable, "-c", probe + f"; raise SystemExit({code_out})"]),)
                code, out = self.call(["new.md"], gate=gate)
                self.assertEqual(code, code_out, out)
                self.assertIn("new.md", listed.read_text().split())
                self.assertTrue(index.read_text(), "GIT_INDEX_FILE is not set for the step")
                self.assertFalse(Path(index.read_text()).exists())
                git(self.repo, "reset", "-q", "--soft", "HEAD~1") if code_out == 0 else None
                git(self.repo, "reset", "-q") if code_out == 0 else None
        seen = {}

        def refuse(root: Path) -> list[str]:
            seen["index"] = root.parent / "index"
            seen["existed"] = seen["index"].exists()
            return ["x.md: differs from its build"]
        with self.assertRaises(self.R.RefusedError):
            self.call(["new.md"], stale=refuse)
        self.assertTrue(seen["existed"])
        self.assertFalse(seen["index"].exists())

    def test_the_command_line_takes_a_message_and_files(self) -> None:
        with mock.patch.object(self.R, "commit_files", return_value=0) as called:
            self.assertEqual(self.R.main(["commit", "-m", "docs: b", "b.md", "c.md"]), 0)
        self.assertEqual(called.call_args.args[:2], ("docs: b", ["b.md", "c.md"]))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.R.main(["commit", "-m", "docs: b"]), 2)


class Dequeue(Base):
    """`release.py dequeue SLUG VERDICT --release X.Y.Z --reason TEXT` (`i-5ed7e8-655151`): a queued row moves to
    the history with its verdict, in the history's own form, and the ledger is rebuilt."""

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.home = make_home(self.root)
        self.queue = self.home / "meta/tracking/candidates.md"
        self.history = self.home / "meta/tracking/history.md"
        self.queue.write_text(self.queue.read_text()
                              + "| new-idea — a second idea | M | an occurrence | elsewhere | 2026-01-02 | 0.0.1 |\n")

    def test_the_row_leaves_the_queue_and_the_history_gains_its_line_newest_first(self) -> None:
        lines = self.R.dequeue("old-idea", "refused", "0.0.2", "one occurrence, and textbook", self.home)

        self.assertNotIn("old-idea", self.queue.read_text())
        self.assertIn("new-idea", self.queue.read_text())
        history = self.history.read_text()
        self.assertIn("## Taken out of the queue for the release 0.0.2\n\n| Candidate | Where it went |\n|---|---|\n"
                      "| `old-idea` | **refused at 0.0.2**: one occurrence, and textbook |\n", history)
        self.assertLess(history.index("0.0.2"), history.index("## First"))
        self.assertIn("old-idea", (self.home / "meta/tracking/INDEX.md").read_text())
        self.assertTrue(any("old-idea" in line for line in lines), lines)

    def test_a_second_row_of_the_same_release_joins_its_section(self) -> None:
        self.R.dequeue("old-idea", "refused", "0.0.2", "textbook", self.home)
        self.R.dequeue("new-idea", "admitted", "0.0.2", "as the note `alpha`", self.home)

        history = self.history.read_text()
        self.assertEqual(history.count("## Taken out of the queue for the release 0.0.2"), 1)
        self.assertIn("| `old-idea` | **refused at 0.0.2**: textbook |\n| `new-idea` | **admitted at 0.0.2**: as the note `alpha` |",
                      history)
        self.assertNotIn("| new-idea", self.queue.read_text())

    def test_an_unknown_slug_verdict_or_release_is_refused_and_nothing_written(self) -> None:
        before = (self.queue.read_text(), self.history.read_text())
        for args in (("no-such-idea", "refused", "0.0.2", "why"), ("old-idea", "liked", "0.0.2", "why"),
                     ("old-idea", "refused", "next", "why"), ("old-idea", "refused", "0.0.2", "  ")):
            with self.subTest(args=args), self.assertRaises(self.R.RefusedError):
                self.R.dequeue(*args, root=self.home)
        self.assertEqual((self.queue.read_text(), self.history.read_text()), before)

    HAND = ("# History\n\n## Taken out of the queue for the release 0.0.2\n\nWritten by hand, before the command.\n\n"
            "| Candidate | Where it went |\n|---|---|\n| `gone-idea` | **extended**, applying the queued row: in its note |\n\n"
            "## First\n\nnothing\n")

    def test_the_release_s_hand_written_section_is_joined_not_doubled(self) -> None:
        self.history.write_text(self.HAND)

        self.R.dequeue("old-idea", "refused", "0.0.2", "textbook", self.home)

        history = self.history.read_text()
        self.assertEqual(history.count("## Taken out of the queue"), 1, history)
        self.assertIn("| `gone-idea` | **extended**, applying the queued row: in its note |\n"
                      "| `old-idea` | **refused at 0.0.2**: textbook |\n", history)

    def test_an_older_by_the_release_heading_is_joined_too(self) -> None:
        self.history.write_text(self.HAND.replace("for the release", "by the release"))
        self.R.dequeue("old-idea", "refused", "0.0.2", "textbook", self.home)
        self.assertEqual(self.history.read_text().count("## Taken out of the queue"), 1)

    def test_a_hand_written_bold_verdict_still_queued_fails_the_check(self) -> None:
        # The history's hand-written form, `**extended**, ...`, under the release's section, read as the command's.
        self.history.write_text(self.HAND.replace("gone-idea", "old-idea"))
        problems = self.R.answered_still_queued(self.home)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("extended at 0.0.2", problems[0])

    def test_a_row_answered_by_the_command_and_still_queued_fails_the_check(self) -> None:
        self.R.dequeue("old-idea", "fixed", "0.0.2", "the tool now refuses it", self.home)
        self.assertEqual(self.R.answered_still_queued(self.home), [])
        self.queue.write_text(self.queue.read_text() + "| old-idea — back by hand | K | x | y | 2026-01-01 | 0.0.1 |\n")

        self.assertIn("old-idea", "\n".join(self.R.answered_still_queued(self.home)))

    def test_the_command_line(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(self.R, "ROOT", self.home):
            code = self.R.main(["dequeue", "old-idea", "dropped", "--release", "0.0.2", "--reason", "superseded"])
        self.assertEqual(code, 0, out.getvalue())
        self.assertIn("| `old-idea` | **dropped at 0.0.2**: superseded |", self.history.read_text())


class Received(Base):
    def test_only_the_last_two_releases_keep_their_verdicts(self) -> None:
        R = release()
        meta = self.root / "meta"
        (meta / "tracking").mkdir(parents=True)
        rows = [("p-aaaaaaaaaa", "0.0.9", "queued as a long verdict"), ("p-bbbbbbbbbb", "0.0.10", "admitted into x"),
                ("p-cccccccccc", "0.0.11", "folded into y")]
        (meta / "tracking/received.md").write_text("# Received\n\n" + B.RECEIVED_HEADER + "\n|---|---|---|\n"
                                                   + "".join(f"| `{a}` | {b} | {c} |\n" for a, b, c in rows))
        page = R.render_received(meta)
        self.assertIn("| `p-aaaaaaaaaa` | 0.0.9 | — |", page)  # older: the id still prunes, the verdict stays home
        self.assertIn("admitted into x", page)
        self.assertIn("folded into y", page)
        self.assertNotIn("a long verdict", page)


class Open(Base):
    def test_a_waiting_candidate_ships_as_its_slug_and_kind(self) -> None:
        R = release()
        meta = self.root / "meta"
        (meta / "tracking").mkdir(parents=True)
        (meta / "tracking/candidates.md").write_text(
            "# Candidates\n\n| Candidate | Kind | Lacks | Evidence | Seen | Since |\n|---|---|---|---|---|---|\n"
            "| a-long-slug — a claim written out at length | K | a second repository with real numbers | x | 2026-01-01 | 0.0.1 |\n")
        page = R.render_open(meta)
        self.assertIn("| `a-long-slug` | K |", page)
        self.assertNotIn("a claim written out at length", page)  # recognised by slug; the home keeps the rest
        self.assertNotIn("a second repository", page)


class ShippedChangelog(Base):
    def test_the_shipped_changelog_starts_at_the_oldest_carriers_version(self) -> None:
        R = release()
        text = ("# Changelog\n\nIntro.\n\n## [Unreleased]\n\n- next\n\n## [0.0.3] - 2026-01-03\n\n- three\n\n"
                "## [0.0.2] - 2026-01-02\n\n- two\n\n## [0.0.1] - 2026-01-01\n\n- one\n")
        shipped = R.trim_changelog(text, "0.0.2")
        for kept in ("Intro.", "## [Unreleased]", "- three", "## [0.0.2]", "- two"):
            self.assertIn(kept, shipped)
        self.assertNotIn("- one", shipped)
        self.assertIn("sources/bundle/CHANGELOG.md", shipped)  # where the earlier versions are
        self.assertEqual(R.trim_changelog(text, None), text)  # no carrier registered: nothing cut


class ShippedTool(Base):
    ROOT = Path(__file__).resolve().parents[2]

    def test_the_shipped_tool_has_no_comments_but_its_mark(self) -> None:
        import tokenize
        R = release()
        with (self.ROOT / ".agents/tools/bundle.py").open("rb") as f:
            comments = [t.string for t in tokenize.tokenize(f.readline) if t.type == tokenize.COMMENT]
        self.assertEqual([c for c in comments if not c.startswith("#!") and R.RELEASE_MARK not in c], [])

    def test_the_shipped_tool_parses_to_the_same_tree_as_its_original(self) -> None:
        import ast
        original = (self.ROOT / "sources/bundle/tools/bundle.py").read_text(encoding="utf-8")
        shipped = (self.ROOT / ".agents/tools/bundle.py").read_text(encoding="utf-8")
        self.assertEqual(ast.dump(ast.parse(original)), ast.dump(ast.parse(shipped)))

    def test_a_hash_inside_a_string_survives(self) -> None:
        R = release()
        src = '#!/usr/bin/env python3\n# whole line\nx = "# not a comment"  # a comment\n\ny = 1\n'
        self.assertEqual(R.strip_comments(src), '#!/usr/bin/env python3\nx = "# not a comment"\n\ny = 1\n')


class UnattendedRule(Base):
    """Both built prompts carry the shared unattended rule in their pre-flight, with every choice it may never take."""

    ROOT = Path(__file__).resolve().parents[2]
    NEVER = {"prompt-harvest.md": ("a privacy warning or allowance", "step 3's candidate list",
                                   "a delete outside an approved table"),
             "prompt-update.md": ("a privacy warning or allowance", "step 5's approval",
                                  "a delete outside an approved table")}

    def test_the_harvest_and_the_update_state_the_unattended_rule_before_they_start(self) -> None:
        for name in ("prompt-harvest.md", "prompt-update.md"):
            text = (self.ROOT / ".agents/method" / name).read_text(encoding="utf-8")
            start = text.index("\n## Before you start")
            end = text.find("\n## ", start + 1)
            preflight = " ".join(text[start:end if end != -1 else None].split())
            with self.subTest(prompt=name):
                self.assertIn("**Unattended run (no one to answer).**", preflight)
                self.assertIn("`unattended: <question> -> <default>`", preflight)
                self.assertIn("Never take a choice that needs the human's yes", preflight)
                for choice in self.NEVER[name]:
                    self.assertIn(choice, preflight)
                self.assertIn("Record it as pending and leave it unwritten. Stop rules still stop.", preflight)
                # `p-68a70c4f52`: a merge and a push wait for a review, not a person, with step 9's exceptions kept.
                self.assertIn("A merge and a push wait for a review, not for a person", preflight)
                self.assertNotIn("a merge or push", preflight)
                for kept in ("a forced push", '`push_main = "owner"`'):
                    self.assertIn(kept, preflight)
                if name == "prompt-harvest.md":
                    self.assertIn("unless the run is unattended", preflight)

    def test_bundle_updates_alone_are_nothing_to_harvest_and_each_harvest_entry_has_its_own_title(self) -> None:
        harvest = " ".join((self.ROOT / ".agents/method/prompt-harvest.md").read_text(encoding="utf-8").split())
        update = " ".join((self.ROOT / ".agents/method/prompt-update.md").read_text(encoding="utf-8").split())
        for text in (harvest, update):
            self.assertIn("only the bundle's own updates", text)
        self.assertIn('new entry "harvest through', harvest)
        self.assertIn("its own `tools/bundle.py export`", update)


class CheckRunsRedCheck(Base):
    """`release.py check` runs `red-check` over the merge-base with main to HEAD, when in git (d-5ed7e8-8c417c)."""

    def test_outside_git_it_is_skipped(self) -> None:
        problems, notes = release().red_check_problems(self.root)
        self.assertEqual(problems, [])
        self.assertTrue([n for n in notes if "red-check" in n and "skipped" in n], notes)

    def test_a_branch_s_untested_fix_is_a_problem(self) -> None:
        repo = init_repo(self.root / "r")
        (repo / ".agents").mkdir()
        (repo / ".agents/carrier.toml").write_text('carrier = "r-aaaaaa"\n[red_check]\ncode = ["tools/**"]\ntests = ["tests/test_*.py"]\n')
        (repo / "tools").mkdir()
        (repo / "tools/bundle.py").write_text("# " + bundle.RED_CHECK_MARK + "\n")
        commit(repo, "chore: start")
        git(repo, "branch", "-M", "main")
        git(repo, "switch", "-q", "-c", "work")
        (repo / "tools/calc.py").write_text("X = 1\n")
        commit(repo, "fix: x is one")
        problems, notes = release().red_check_problems(repo)
        self.assertEqual(len(problems), 1, (problems, notes))
        self.assertIn("red-check", problems[0])

    def test_on_main_itself_the_commits_since_the_last_tag_are_judged(self) -> None:
        # After a fast-forward the merge-base with main is HEAD: the last tag reachable from HEAD is the base.
        repo = init_repo(self.root / "m")
        (repo / ".agents").mkdir()
        (repo / ".agents/carrier.toml").write_text('carrier = "r-aaaaaa"\n[red_check]\ncode = ["tools/**"]\ntests = ["tests/test_*.py"]\n')
        (repo / "tools").mkdir()
        (repo / "tools/bundle.py").write_text("# " + bundle.RED_CHECK_MARK + "\n")
        commit(repo, "chore: start")
        git(repo, "branch", "-M", "main")
        git(repo, "tag", "-a", "v0.0.1", "-m", "0.0.1")
        (repo / "tools/calc.py").write_text("X = 1\n")
        commit(repo, "fix: x is one")
        problems, notes = release().red_check_problems(repo)
        self.assertEqual(len(problems), 1, (problems, notes))
        self.assertTrue([n for n in notes if "v0.0.1" in n], notes)

    def _main_with_a_fix(self, name: str) -> Path:
        repo = init_repo(self.root / name)
        (repo / ".agents").mkdir()
        (repo / ".agents/carrier.toml").write_text('carrier = "r-aaaaaa"\n[red_check]\ncode = ["tools/**"]\ntests = ["tests/test_*.py"]\n')
        (repo / "tools").mkdir()
        (repo / "tools/bundle.py").write_text("# " + bundle.RED_CHECK_MARK + "\n")
        commit(repo, "chore: start")
        git(repo, "branch", "-M", "main")
        return repo

    def test_a_detached_head_at_main_is_judged_as_main(self) -> None:
        # How CI checks out: a detached HEAD whose merge-base with main is HEAD itself.
        repo = self._main_with_a_fix("d")
        git(repo, "tag", "-a", "v0.0.1", "-m", "0.0.1")
        (repo / "tools/calc.py").write_text("X = 1\n")
        commit(repo, "fix: x is one")
        git(repo, "checkout", "-q", "--detach", "HEAD")
        problems, notes = release().red_check_problems(repo)
        self.assertEqual(len(problems), 1, (problems, notes))
        self.assertTrue([n for n in notes if "v0.0.1" in n], notes)

    def test_only_a_release_tag_is_the_base(self) -> None:
        repo = self._main_with_a_fix("t")
        git(repo, "tag", "-a", "v0.0.1", "-m", "0.0.1")
        (repo / "tools/calc.py").write_text("X = 1\n")
        commit(repo, "fix: x is one")
        git(repo, "tag", "-a", "nightly", "-m", "not a release")
        self.assertEqual(release().review_base(repo)[1], "v0.0.1")

    def test_on_main_with_no_release_tag_check_says_nothing_was_judged(self) -> None:
        repo = self._main_with_a_fix("n")
        (repo / "tools/calc.py").write_text("X = 1\n")
        commit(repo, "fix: x is one")
        R = release()
        self.assertEqual(R.review_base(repo)[0], None)
        problems, notes = R.red_check_problems(repo)
        self.assertEqual(problems, [])
        self.assertTrue([n for n in notes if "red-check" in n and "no base" in n and "judged nothing" in n], notes)
        _, notes = R.baseline_growth(repo)
        self.assertTrue([n for n in notes if "baseline" in n and "no base" in n and "judged nothing" in n], notes)


class HomeOnlySkills(Base):
    """A skill only the home runs (`meta/method/skills/<name>/SKILL.md`): installed by `release.py`, never shipped."""

    def setUp(self) -> None:
        super().setUp()
        self.home = make_home(self.root)
        self.original = self.home / "meta/method/skills/cut/SKILL.md"
        self.original.parent.mkdir(parents=True)
        self.original.write_text('---\nname: cut\ndescription: "Cut a release of the bundle."\n---\n\n# Cut\n\nThe steps.\n')

    def test_it_installs_into_the_assistant_s_folder_and_names_its_original(self) -> None:
        R = release()
        written = R.install_home_skills(self.home)
        self.assertEqual(written, [".claude/skills/cut/SKILL.md"])
        text = (self.home / ".claude/skills/cut/SKILL.md").read_text()
        self.assertIn("meta/method/skills/cut/SKILL.md", text)
        self.assertIn("The steps.", text)
        self.assertIn("description: Cut a release of the bundle.", text)

    def test_it_never_reaches_the_export(self) -> None:
        R = release()
        R.install_home_skills(self.home)
        R.build(self.home)
        self.assertFalse((self.home / ".agents/method/skills/cut").exists())
        self.assertFalse([r for r in B.shipped(self.home / ".agents") if "skills/cut" in r])

    def test_the_bundle_s_own_skill_check_leaves_it_alone(self) -> None:
        R = release()
        R.install_home_skills(self.home)
        self.assertEqual(B.installed_skill_problems(self.home, self.home / ".agents"), [])
        self.assertEqual(B.verify_problems(self.home / ".agents"), [])

    def test_stale_or_hand_edited_is_a_problem_until_it_is_installed_again(self) -> None:
        R = release()
        self.assertIn("not installed", "\n".join(R.home_skill_problems(self.home)))
        R.install_home_skills(self.home)
        self.assertEqual(R.home_skill_problems(self.home), [])
        self.original.write_text(self.original.read_text() + "\nAnother step.\n")
        self.assertIn("meta/method/skills/cut/SKILL.md", "\n".join(R.home_skill_problems(self.home)))
        R.install_home_skills(self.home)
        self.assertEqual(R.home_skill_problems(self.home), [])
        installed = self.home / ".claude/skills/cut/SKILL.md"
        installed.write_text(installed.read_text() + "\nA hand edit.\n")
        self.assertIn("edited by hand", "\n".join(R.home_skill_problems(self.home)))

    def test_check_reports_it_and_the_command_line_checks_without_writing(self) -> None:
        R = release()
        self.assertIn("home skill", "\n".join(R.check(self.home)[0]))
        out = io.StringIO()
        with mock.patch.object(R, "ROOT", self.home), contextlib.redirect_stdout(out):
            code = R.main(["install-home-skills", "--check"])
        self.assertEqual(code, 1, out.getvalue())
        self.assertFalse((self.home / ".claude/skills/cut").exists())
        with mock.patch.object(R, "ROOT", self.home), contextlib.redirect_stdout(out):
            self.assertEqual(R.main(["install-home-skills"]), 0)
        self.assertTrue((self.home / ".claude/skills/cut/SKILL.md").is_file())
        with mock.patch.object(R, "ROOT", self.home), contextlib.redirect_stdout(out):
            self.assertEqual(R.main(["install-home-skills", "--check"]), 0)


class CrossDomainRequests(Base):
    R = release()
    """T17 part 2 (`d-5ed7e8-45fdf9`): a note whose occurrences cross domains carries a request phrased in
    another of those domains, and the check fails when the router does not reach the note from it.

    The case that opened it, reproduced before the check existed: `derive-state-from-one-clock` is reached
    by renderer vocabulary (`dt`, `requestAnimationFrame`) and **not reached at all** by a control loop's
    (`sample period`, `jitter`, `deadline`), though the note's own occurrences include a field machine. A
    cue list written from one domain routes only from that domain.
    """

    def a_tree(self) -> Path:
        tree = self.root / "notes"
        (tree / "active").mkdir(parents=True, exist_ok=True)
        return tree

    def a_note(self, tree: Path, slug: str, body: str) -> Path:
        path = tree / "active" / f"{slug}.md"
        path.write_text(body, encoding="utf-8")
        return path

    def test_a_request_naming_a_domain_the_note_never_saw_is_refused(self) -> None:
        tree = self.a_tree()
        self.a_note(tree, "n", '---\nslug: "n"\nseen_in: ["embedded", "analytics"]\n'
                              'requests:\n  - {in: "renderer", ask: "something"}\n---\n\nBody.\n')
        found = self.R.request_problems(tree, reach=lambda text: ["n"])
        self.assertTrue(any("renderer" in p and "seen_in" in p for p in found), found)

    def test_a_request_the_router_does_not_reach_fails(self) -> None:
        tree = self.a_tree()
        self.a_note(tree, "clock", '---\nslug: "clock"\nseen_in: ["embedded", "interactive-client"]\n'
                                   'requests:\n  - {in: "embedded", ask: "the sample period drifts"}\n---\n\nBody.\n')
        found = self.R.request_problems(tree, reach=lambda text: ["something-else"])
        self.assertTrue(any("clock" in p and "sample period drifts" in p for p in found), found)

    def test_a_request_the_router_reaches_says_nothing(self) -> None:
        tree = self.a_tree()
        self.a_note(tree, "clock", '---\nslug: "clock"\nseen_in: ["embedded", "interactive-client"]\n'
                                   'requests:\n  - {in: "embedded", ask: "the sample period drifts"}\n---\n\nBody.\n')
        self.assertEqual([], self.R.request_problems(tree, reach=lambda text: ["clock", "other"]))

    def test_a_cross_domain_note_with_no_request_is_counted_not_failed(self) -> None:
        """Thirty-five of the fifty-three active notes cross domains. Failing all of them at once would
        make the check unrunnable and so unrun; the backlog is reported instead, as the privacy ratchet
        does, and the rule tightens when the backlog is gone."""
        tree = self.a_tree()
        self.a_note(tree, "n", '---\nslug: "n"\nseen_in: ["embedded", "analytics"]\n---\n\nBody.\n')
        found, waiting = self.R.request_report(tree, reach=lambda text: [])
        self.assertEqual([], found)
        self.assertEqual(["n"], waiting)

    def test_a_single_domain_note_is_not_waiting_for_anything(self) -> None:
        tree = self.a_tree()
        self.a_note(tree, "one", '---\nslug: "one"\nseen_in: ["embedded"]\n---\n\nBody.\n')
        found, waiting = self.R.request_report(tree, reach=lambda text: [])
        self.assertEqual(([], []), (found, waiting))


class ManifestMeasuredCells(Base):
    """`i-5ed7e8-876368`: the frame's *Today* column was prose a reader had to re-measure. Four of its
    cells were wrong at once, the decision that answered it could only add a date, and **within one day
    the descriptions cell was a third low again** — three skills landed after it was written. A date says
    when a figure was taken, not whether it is still true."""

    R = release()

    def test_a_cell_that_matches_what_the_tool_computes_says_nothing(self) -> None:
        found = self.R.measured_cell_problems(
            "| Export, shipped bytes | 1,000 bytes, measured 2026-01-01 | x | y |",
            {"export_bytes": 1000})
        self.assertEqual([], found)

    def test_an_exact_cell_that_disagrees_fails_and_prints_both_figures(self) -> None:
        found = self.R.measured_cell_problems(
            "| Export, shipped bytes | 1,000 bytes, measured 2026-01-01 | x | y |",
            {"export_bytes": 1e3 + 4e2})
        self.assertTrue(found)
        self.assertIn("1,000", found[0])
        self.assertIn("1,4" + "00", found[0])

    def test_an_about_figure_tolerates_its_own_rounding(self) -> None:
        """A cell reading "about 6.9k" must not fail on an exact token count inside its last digit."""
        row = "| A coding session's reads | about 6.9k tokens, measured 2026-01-01 | x | y |"
        self.assertEqual([], self.R.measured_cell_problems(row, {"coding_tokens": 6.9e3}))
        self.assertEqual([], self.R.measured_cell_problems(row, {"coding_tokens": 6.86e3}))
        self.assertTrue(self.R.measured_cell_problems(row, {"coding_tokens": 7.6e3}))

    def test_a_rounded_cell_tolerates_the_drift_a_day_of_commits_really_produces(self) -> None:
        """Measured 2026-12-23: this cell was 41 of about 104 failed build, check and commit runs — the single
        largest cause — and the same line was also 8 new privacy warnings, because an exact figure both
        fingerprints and has no slack. Over fourteen commits the shipped size moved between a few hundred and
        about nine thousand bytes, while the most the old rule could allow on a figure that size was five
        hundred. So the slack is a share of the figure, not only half its last digit."""
        row = "| Export, shipped bytes | about 1,661k bytes, measured 2026-01-01 | x | y |"

        self.assertEqual([], self.R.measured_cell_problems(row, {"export_bytes": 1_660_621}))
        self.assertEqual([], self.R.measured_cell_problems(row, {"export_bytes": 1_670_000}))

        self.assertTrue(self.R.measured_cell_problems(row, {"export_bytes": 1_900_000}),
                        "a real jump must still fail")

    def test_an_exact_cell_keeps_its_own_tight_slack(self) -> None:
        """The share applies to what a cell rounded; a figure written out exactly is still held to itself,
        so nothing that wanted an exact cell silently loosens."""
        row = "| Export, shipped bytes | 1,000 bytes, measured 2026-01-01 | x | y |"

        self.assertTrue(self.R.measured_cell_problems(row, {"export_bytes": 1400}))  # privacy-allow: agent: an invented test figure, no carrier's

    def test_a_row_the_check_cannot_compute_is_left_alone(self) -> None:
        self.assertEqual([], self.R.measured_cell_problems("| Something else | about 3 | x | y |", {}))

    def test_the_tool_writes_the_figure_it_computes(self) -> None:
        """`d-5ed7e8-37c343`: a figure the tools compute is written by the tools, so a stale cell is never a
        stop for anyone. The rewrite keeps the cell's style (an exact figure stays exact, `about` stays
        about) and dates it."""
        text = ("| Export, shipped bytes | 1,000 bytes, measured 2026-01-01 after the cut | x | y |\n"
                "| A coding session's reads | about 6.9k tokens, measured 2026-01-01 | x | y |\n"
                "| Something else | about 3 | x | y |\n")
        written = self.R.write_measured_cells(text, {"export_bytes": 1234, "coding_tokens": 7412}, "2026-02-02")  # privacy-allow: agent: invented test figures, no carrier's
        self.assertIn("| 1,234 bytes, measured 2026-02-02 after the cut |", written)  # privacy-allow: agent: invented test figures, no carrier's
        self.assertIn("| about 7.4k tokens, measured 2026-02-02 |", written)
        self.assertIn("| Something else | about 3 |", written)
        self.assertEqual([], self.R.measured_cell_problems(written, {"export_bytes": 1234, "coding_tokens": 7412}))  # privacy-allow: agent: invented test figures, no carrier's

    def test_the_live_manifest_is_checked_against_the_live_figures(self) -> None:
        """The check reaches the real file: with a figure deliberately wrong, it must say so."""
        row = "| One card | at most 999 | 360 | checked (existing) |"
        self.assertTrue(self.R.measured_cell_problems(row, {"largest_card": 360}))


class AuthorIsTheGlobalIdentity(Base):
    """i-5ed7e8-8aeaa7: a clone's own `.git/config` carried the tests' fixture identity for five days, and
    twenty-six commits were authored by it before anyone looked. The pre-commit hook now refuses the first."""

    def global_config(self, text: str) -> Path:
        path = self.root / "global.gitconfig"
        path.write_text(text, encoding="utf-8")
        return path

    def run_author(self, repo: Path, global_path: Path) -> tuple[int, str]:
        out = io.StringIO()
        clean = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_AUTHOR_", "GIT_COMMITTER_"))}
        with mock.patch.dict(os.environ, {**clean, "GIT_CONFIG_GLOBAL": str(global_path)}, clear=True), \
                contextlib.redirect_stdout(out):
            code = release().main(["author", "--repo", str(repo)])
        return code, out.getvalue()

    def test_a_local_override_of_the_identity_is_refused(self) -> None:
        repo = init_repo(self.root / "repo")  # init_repo writes the fixture identity into the clone's own config
        code, printed = self.run_author(repo, self.global_config("[user]\n\tname = Owner\n\temail = owner@example.org\n"))
        self.assertEqual(code, 1)
        self.assertIn("owner@example.org", printed)
        self.assertIn("t@example.com", printed)

    def test_the_global_identity_passes(self) -> None:
        repo = init_repo(self.root / "repo")
        git(repo, "config", "--unset", "user.name")
        git(repo, "config", "--unset", "user.email")
        code, _ = self.run_author(repo, self.global_config("[user]\n\tname = Owner\n\temail = owner@example.org\n"))
        self.assertEqual(code, 0)

    def test_an_identity_the_global_file_includes_counts(self) -> None:
        # The review: `git config --global` turns includes off unless asked, so an owner whose identity sits in an
        # included file was read as having none.
        repo = init_repo(self.root / "repo")
        git(repo, "config", "--unset", "user.name")
        git(repo, "config", "--unset", "user.email")
        (self.root / "identity.gitconfig").write_text("[user]\n\tname = Owner\n\temail = owner@example.org\n")
        code, printed = self.run_author(repo, self.global_config(f"[include]\n\tpath = {self.root / 'identity.gitconfig'}\n"))
        self.assertEqual(code, 0, printed)
        self.assertIn("owner@example.org", printed)

    def test_no_global_identity_judges_nothing(self) -> None:
        # A CI runner or a fresh machine has none; the check is about a clone overriding the owner's.
        repo = init_repo(self.root / "repo")
        code, printed = self.run_author(repo, self.global_config(""))
        self.assertEqual(code, 0)
        self.assertIn("no global identity", printed)

    def test_the_pre_commit_hook_calls_it(self) -> None:
        hook = (ROOT / ".githooks/pre-commit").read_text(encoding="utf-8")
        self.assertIn("release.py\" author", hook)


class SkillPathsCheckedAtHome(Base):
    """i-5ed7e8-6f12c9: an installed skill is read from the repository's root, where `method/...` is not there.
    The rule lives in the home's tool: in `verify` it failed every carrier holding the tagged 0.0.40, whose
    shipped skills no carrier can fix, and in the shipped tool it cost bytes no carrier runs (the review)."""

    def a_tree(self, body: str) -> Path:
        tree = self.root / "tree"
        (tree / "method/skills/one").mkdir(parents=True, exist_ok=True)
        (tree / "method/topics").mkdir(parents=True, exist_ok=True)
        (tree / "method/topics/env.md").write_text("# Env\n")
        (tree / "method/skills/one/SKILL.md").write_text('---\nname: one\ndescription: "x"\n---\n\n' + body)
        return tree

    def test_a_bare_bundle_path_in_a_skill_is_refused_and_the_rooted_one_passes(self) -> None:
        bare = release().skill_path_problems(self.a_tree("Load `method/topics/env.md`, then `bundle.py lookup`.\n"))
        self.assertEqual(1, len(bare), bare)
        self.assertIn(".agents/method/topics/env.md", bare[0])
        self.assertEqual([], release().skill_path_problems(self.a_tree("Load `.agents/method/topics/env.md`.\n")))

    def test_a_path_inside_a_longer_command_or_a_link_is_read_too(self) -> None:
        """`i-5ed7e8-443cff`, low 2. The rule matched only a span that was nothing but the path, so the two
        places a path is actually followed — inside a command and as a link target — went unseen."""
        inside = self.a_tree("Run `python3 method/topics/env.md --check` first.\n")
        self.assertEqual(1, len(release().skill_path_problems(inside)), "a path inside a command is followed")
        linked = self.a_tree("See [the environment](method/topics/env.md).\n")
        self.assertEqual(1, len(release().skill_path_problems(linked)), "a link target is followed")
        with self.subTest("prose is left alone, since nobody runs prose"):
            said = self.a_tree("The environment topic lives at method/topics/env.md in the bundle.\n")
            self.assertEqual([], release().skill_path_problems(said))

    def test_an_agents_file_is_read_by_the_same_rule(self) -> None:
        """An agent's file is copied into `.claude/` the way a skill is, so a path from the bundle's root
        does not resolve there either (`i-5ed7e8-443cff`, low 2)."""
        tree = self.a_tree("Nothing here.\n")
        (tree / "agents").mkdir(parents=True, exist_ok=True)
        (tree / "agents/reviewer.md").write_text("---\nname: r\n---\n\nRead `method/topics/env.md`.\n")
        found = release().skill_path_problems(tree)
        self.assertEqual(1, len(found), found)
        self.assertIn("agents/reviewer.md", found[0])

    def test_the_homes_check_itself_refuses_a_bare_path(self) -> None:
        """`i-5ed7e8-443cff`, low 3. The rule was run on a tree by its own test and never through `check`,
        so nothing proved the command carries it. Run here against this repository's real skills, with one
        planted and then removed."""
        import subprocess
        planted = ROOT / ".agents/method/skills/_bare_path_probe"
        planted.mkdir(parents=True, exist_ok=True)
        try:
            (planted / "SKILL.md").write_text('---\nname: probe\ndescription: "x"\n---\n\n'
                                              "Load `method/prompt-context.md`.\n", encoding="utf-8")
            said = subprocess.run([sys.executable, "meta/tools/release.py", "check"], cwd=ROOT,
                                  capture_output=True, text=True)
            self.assertNotEqual(said.returncode, 0, "check must fail on a bare path")
            self.assertIn("does not resolve from the repository's root", said.stdout + said.stderr)
        finally:
            (planted / "SKILL.md").unlink(missing_ok=True)
            planted.rmdir()

    def test_the_rule_is_the_homes_and_not_the_shipped_tools(self) -> None:
        self.assertFalse(hasattr(bundle, "skill_path_problems"))


class PluginsFromTheRelease(Base):
    """`d-5ed7e8-8ef284`, `d-5ed7e8-cdccdc`: the build generates four plugins and a marketplace from the
    release, so a carrier installs the global parts instead of receiving a copy of them."""

    R = release()

    def test_the_marketplace_lists_four_plugins_each_with_its_manifest(self) -> None:
        out = self.R.plugin_outputs(ROOT)
        market = json.loads(out[".claude-plugin/marketplace.json"])
        names = [p["name"] for p in market["plugins"]]
        self.assertEqual(sorted(names), sorted(self.R.PLUGINS))
        for entry in market["plugins"]:
            manifest = json.loads(out[f"{entry['source'][2:]}/.claude-plugin/plugin.json"])
            self.assertEqual(entry["name"], manifest["name"])
            self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")

    def test_each_skill_lands_in_the_plugin_for_its_kind_of_work(self) -> None:
        out = self.R.plugin_outputs(ROOT)
        for name, spec in self.R.PLUGINS.items():
            for skill in spec["skills"]:
                self.assertIn(f"plugins/{name}/skills/{skill}/SKILL.md", out, (name, skill))
        self.assertIn("plugins/ag-home/skills/cut/SKILL.md", out)

    def test_each_plugin_is_held_to_its_every_turn_budget(self) -> None:
        """A3 of the 0.0.41 plan: what a plugin puts in every turn is the names and descriptions of its skills and
        agents. Each plugin has its own ceiling, so one that grows cannot hide inside the total."""
        sizes = self.R.plugin_every_turn(self.R.plugin_outputs(ROOT))
        self.assertEqual(sorted(sizes), sorted(self.R.PLUGINS))
        self.assertEqual([], self.R.plugin_budget_problems(sizes))
        over = {name: self.R.PLUGIN_EVERY_TURN_BYTES[name] + 1 for name in sizes}
        self.assertEqual(len(self.R.plugin_budget_problems(over)), len(sizes))

    def test_the_host_validates_the_plugins_where_it_is_installed(self) -> None:
        """A2 of the 0.0.41 plan: the host's own validator runs in `check` wherever the host is installed; where it is
        not, as in CI, the check says so instead of passing in silence."""
        home = self.root / "h"
        (home / ".claude-plugin").mkdir(parents=True)
        with mock.patch.object(self.R.shutil, "which", return_value=None):
            problems, notes = self.R.plugin_validate(home)
        self.assertEqual(problems, [])
        self.assertIn("not installed", " ".join(notes))
        fake = self.root / "bin/claude"
        fake.parent.mkdir()
        fake.write_text("#!/bin/sh\necho 'x invalid manifest'\nexit 1\n")
        fake.chmod(0o755)
        with mock.patch.object(self.R.shutil, "which", return_value=str(fake)):
            problems, _ = self.R.plugin_validate(home)
        self.assertTrue(problems and "invalid manifest" in problems[0], problems)

    def test_the_core_carries_the_release_and_never_a_carriers_own_files(self) -> None:
        out = self.R.plugin_outputs(ROOT)
        tool = out["plugins/ag-core/bundle/tools/bundle.py"]
        self.assertEqual(tool, (ROOT / ".agents/tools/bundle.py").read_bytes())
        self.assertNotIn("plugins/ag-core/bundle/carrier.toml", out)
        self.assertFalse([k for k in out if "/bundle/proposals/p-" in k])
        hooks = json.loads(out["plugins/ag-core/hooks/hooks.json"])["hooks"]
        self.assertEqual(sorted(hooks), ["PostToolUse", "PreToolUse", "SessionStart", "Stop", "SubagentStart", "SubagentStop",
                                         "UserPromptSubmit"])
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/bundle/tools/bundle.py", json.dumps(hooks))
        # the guard (`d-5ed7e8-5cedf9`) reads every Bash command wherever the plugin is installed
        guard = hooks["PreToolUse"][0]
        self.assertEqual(guard["matcher"], "Bash")
        self.assertIn("hook guard", guard["hooks"][0]["command"])
        self.assertTrue(guard["hooks"][0]["command"].endswith(B.GUARD_FALLBACK))  # a guard that cannot start asks


class PruneCandidates(Base):
    """`d-5ed7e8-8b1320`: rules list what the records no longer need; the agent judges each case and the owner
    sees the batch at the cut. The listing deletes nothing."""

    R = release()

    def test_each_rule_lists_its_candidates_and_spares_what_is_still_read(self) -> None:
        home = self.root / "h"
        (home / "meta/reviews").mkdir(parents=True)
        (home / "meta/roadmap.md").write_text(
            "# Roadmap\n\n## Done\n\n- **2026-01-01: an old thing.** Gone.\n- **2026-03-01: a new thing.** Kept.\n")
        (home / "meta/decisions.md").write_text(
            "| Id | Status | Decision | Why | Enforced in |\n|---|---|---|---|---|\n"
            "| d-aaaaaa-111111 | superseded by d-aaaaaa-333333 2026-01-01 · h1 | x | y | — |\n"
            "| d-aaaaaa-222222 | declined 2026-01-01 · h1 | x | y | — |\n"
            "| d-aaaaaa-333333 | accepted 2026-01-01 · h1 | x | y | — |\n")
        (home / "meta/reviews/2026-01-01-cited.md").write_text("# Cited\n")
        (home / "meta/reviews/2026-01-01-alone.md").write_text("# Alone\n")
        (home / "AGENTS.md").write_text("See meta/reviews/2026-01-01-cited.md and d-aaaaaa-222222.\n")

        found = self.R.prune_candidates(home, cutoff="2026-02-01")
        items = {(c.rule, c.item) for c in found}

        self.assertIn(("done-after-a-release", "2026-01-01: an old thing."), items)
        self.assertNotIn(("done-after-a-release", "2026-03-01: a new thing."), items)
        self.assertIn(("decision-cited-by-nothing", "d-aaaaaa-111111"), items)
        self.assertNotIn(("decision-cited-by-nothing", "d-aaaaaa-222222"), items)  # AGENTS.md cites it
        self.assertNotIn(("decision-cited-by-nothing", "d-aaaaaa-333333"), items)  # accepted
        self.assertIn(("review-cited-by-nothing", "meta/reviews/2026-01-01-alone.md"), items)
        self.assertNotIn(("review-cited-by-nothing", "meta/reviews/2026-01-01-cited.md"), items)
        self.assertTrue((home / "meta/reviews/2026-01-01-alone.md").is_file())  # listed, never deleted


class OneCycleOneStop(Base):
    """`d-5ed7e8-dd2ad3`: the meta-session is one command that runs without stopping and shows the owner one
    batch: what the carriers offered, what pruning would remove, the allowances agents wrote, and whether the
    gate passes. The cut waits for the owner's yes; nothing before it asks."""

    R = release()

    def cut_repo(self) -> Path:
        home = init_repo(self.root / "cut")
        (home / "a.txt").write_text("a\n")
        commit(home, "chore: a")
        return home

    def test_the_cut_refuses_a_tree_with_unrelated_changes_before_releasing(self) -> None:
        home = self.cut_repo()
        (home / "mine.txt").write_text("not the release's\n")
        with mock.patch.object(self.R, "release") as cut, self.assertRaises(bundle.RefusedError):
            self.R.cycle_cut("0.0.9", home)
        cut.assert_not_called()

    def test_the_cut_commits_only_what_the_release_wrote_and_tags_it(self) -> None:
        home = self.cut_repo()

        def write(version: str, root: Path) -> str:
            (root / "a.txt").write_text("released\n")
            (root / "VERSION").write_text(version)
            return "git tag"

        committed = []

        def commit_them(message: str, files: list[str], root: Path) -> int:
            committed.append(sorted(files))
            git(root, "add", *files)
            git(root, "commit", "-q", "-m", message)
            return 0

        with mock.patch.object(self.R, "release", side_effect=write), \
                mock.patch.object(self.R, "commit_files", side_effect=commit_them):
            self.R.cycle_cut("0.0.9", home)
        self.assertEqual(committed, [["VERSION", "a.txt"]])
        self.assertIn("v0.0.9", git(home, "tag"))

    def test_a_refused_commit_or_an_existing_tag_is_a_refusal_not_a_success(self) -> None:
        home = self.cut_repo()
        with mock.patch.object(self.R, "release", side_effect=lambda v, r: (r / "VERSION").write_text(v) or "x"), \
                mock.patch.object(self.R, "commit_files", return_value=1), self.assertRaises(bundle.RefusedError):
            self.R.cycle_cut("0.0.9", home)
        git(home, "checkout", "-q", "--", ".")
        (home / "VERSION").unlink()
        git(home, "tag", "v0.0.8")
        with mock.patch.object(self.R, "release") as cut, self.assertRaises(bundle.RefusedError):
            self.R.cycle_cut("0.0.8", home)
        cut.assert_not_called()

    def test_the_batch_names_every_part_the_owner_decides_on(self) -> None:
        home = self.root / "h"
        (home / "meta/reviews").mkdir(parents=True)
        (home / "meta/roadmap.md").write_text("# Roadmap\n\n## Done\n\n- **2026-01-01: old.** x\n")
        (home / "notes.md").write_text("It took 12," + "345 runs. <!-- privacy-" + "allow: agent: an invented figure -->\n")
        calls = []
        batch = self.R.cycle_report(home, self.root / "out", [],
                                    gather_fn=lambda repos, out: calls.append("gather") or {"proposals": 2},
                                    check_fn=lambda root: (["one problem"], []), cutoff="2026-02-01")
        text = "\n".join(batch)
        self.assertEqual(calls, ["gather"])
        self.assertIn("proposals: 2", text)
        self.assertIn("done-after-a-release", text)
        self.assertIn("by an agent", text)
        self.assertIn("one problem", text)
        self.assertIn("--cut", text)


class RegisterAndAlignAtMain(Base):
    """2026-12-09, the 0.0.44 carry: `register` with explicit paths left two carriers out and said nothing, and a
    carrier whose checkout sat on a work branch was reported not aligned although its `main` held the release."""

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.home = make_home(self.root)

    def carrier(self, name: str) -> Path:
        repo = make_carrier(self.root, name)
        B.mint_carrier_id(repo, upstream="r-aaaaaa")
        self.R.splice(repo, True, self.root / "backup", root=self.home)
        commit(repo, "bundle")
        return repo

    def test_register_warns_of_a_listed_carrier_none_of_the_paths_holds(self) -> None:
        one = self.carrier("one")
        manifest = self.root / "config/agent-guides/carriers.toml"
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text('carriers = ["/elsewhere/two"]\n\n[[carrier]]\ncarrier = "r-222222"\nname = "two"\n'
                            'path = "/elsewhere/two"\nversion = "0.0.1"\nseen = "2026-01-01"\n')
        (self.home / "meta/tracking/carriers.md").write_text(CARRIERS + "| r-333333 | 0.0.1 | 2026-01-01 |\n")

        notes = self.R.register([one], "2026-01-10", self.home, manifest=manifest)

        self.assertTrue(any("r-222222" in n and "two" in n and "not registered" in n for n in notes), notes)
        self.assertTrue(any("r-333333" in n and "not registered" in n for n in notes), notes)
        self.assertFalse(any(B.stored_carrier_id(one) in n for n in notes), notes)
        self.assertIn(f"| {B.stored_carrier_id(one)} | 0.0.1 | 2026-01-10 |", (self.home / "meta/tracking/carriers.md").read_text())

    def test_the_register_command_prints_the_warnings_and_still_succeeds(self) -> None:
        one = self.carrier("one")
        out = io.StringIO()
        with mock.patch.object(self.R, "register", return_value=["! r-222222: listed in meta/tracking/carriers.md; not registered"]), \
                mock.patch.object(B, "MANIFEST", self.root / "config/agent-guides/carriers.toml"), contextlib.redirect_stdout(out):
            code = self.R.main(["register", str(one)])
        self.assertEqual(code, 0, out.getvalue())
        self.assertIn("r-222222", out.getvalue())

    def on_a_work_branch(self, repo: Path) -> str:
        """The checkout moved to a branch whose bundle differs from main's: an older version, other checksums."""
        main = git(repo, "branch", "--show-current").strip()
        git(repo, "switch", "-q", "-c", "work")
        readme = repo / ".agents/README.md"
        text = readme.read_text()
        self.assertIn("0.0.1", text)
        readme.write_text(text.replace("0.0.1", "0.0.0", 1))
        commit(repo, "an older bundle on a work branch")
        return main

    def test_register_reads_the_carriers_main_branch_and_says_the_checkout_is_elsewhere(self) -> None:
        one = self.carrier("one")
        main = self.on_a_work_branch(one)
        self.assertEqual(B.bundle_version(one / ".agents"), "0.0.0")

        notes = self.R.register([one], "2026-01-10", self.home)

        self.assertIn(f"| {B.stored_carrier_id(one)} | 0.0.1 | 2026-01-10 |", (self.home / "meta/tracking/carriers.md").read_text())
        self.assertTrue(any("work" in n and main in n for n in notes), notes)

    def test_align_reads_the_carriers_main_branch_and_notes_the_checkout(self) -> None:
        one = self.carrier("one")
        self.R.register([one], "2026-01-10", self.home)
        main = self.on_a_work_branch(one)
        notes: list[str] = []

        problems = self.R.align([one], self.home, notes=notes)

        self.assertEqual(problems, [])
        self.assertTrue(any("work" in n and main in n for n in notes), notes)
        self.assertEqual(B.bundle_version(one / ".agents"), "0.0.0")  # the checkout is left as it was
        self.assertEqual(git(one, "branch", "--show-current").strip(), "work")

    def test_the_home_off_its_main_branch_is_aligned_read_as_the_whole_repository_at_main(self) -> None:
        # Only `.agents/` extracted, the checks that read the repository around it saw no `sources/bundle`, and an
        # empty `upstream` read as a carrier pretending to be the home.
        self.R.register([self.home], "2026-01-10", self.home)
        commit(self.home, "registered")
        git(self.home, "switch", "-q", "-c", "work")
        notes: list[str] = []
        self.assertEqual(self.R.align([self.home], self.home, notes=notes), [])
        self.assertTrue(any("work" in n for n in notes), notes)

    def test_a_carrier_off_main_with_installed_skills_is_aligned(self) -> None:
        one = self.carrier("one")
        skill = one / ".claude/skills/mine/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("---\nname: mine\ndescription: x\n---\n\nMine.\n")
        own = B.read_carrier(one / ".agents")
        B.write_carrier(one / ".agents", {**own, "skills": {"review": "mine"}})
        commit(one, "a skill of its own")
        self.R.register([one], "2026-01-10", self.home)
        self.on_a_work_branch(one)
        self.assertEqual(self.R.align([one], self.home), [])
        self.assertEqual(len(git(one, "worktree", "list").splitlines()), 1)  # its temporary copy of main is gone

    def test_align_on_main_reads_the_checkout_and_notes_nothing(self) -> None:
        one = self.carrier("one")
        self.R.register([one], "2026-01-10", self.home)
        notes: list[str] = []
        self.assertEqual(self.R.align([one], self.home, notes=notes), [])
        self.assertEqual(notes, [])


class HeldBackButShipped(Base):
    """A proposal intake held back (privacy, a malformed field) whose content the owner then generalised into a
    release was never written to `received.md`, so no carrier was ever told to prune it and every gather offered
    it again. `receive` records it, with why, as intake would have."""

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        (self.root / "meta/tracking").mkdir(parents=True)
        self.ledger = self.root / "meta/tracking/received.md"
        self.ledger.write_text("# Proposals received\n\n" + B.RECEIVED_HEADER
                               + "\n|---|---|---|\n| `p-aaaaaaaaaa` | 0.0.1 | queued as `x` |\n")

    def test_a_held_back_proposal_is_recorded_as_received_with_its_reason(self) -> None:
        lines = self.R.receive(["p-bbbbbbbbbb"], "0.0.2", "generalised into the note y", self.root)

        text = self.ledger.read_text()
        self.assertIn("| `p-bbbbbbbbbb` | 0.0.2 | held back at intake; shipped: generalised into the note y |", text)
        self.assertIn("p-bbbbbbbbbb", "\n".join(lines))
        self.assertIn("| `p-bbbbbbbbbb` | 0.0.2 |", self.R.render_received(self.root / "meta"))

    def test_an_id_already_received_a_bad_id_or_an_empty_reason_writes_nothing(self) -> None:
        before = self.ledger.read_text()
        for ids, version, reason in ((["p-aaaaaaaaaa"], "0.0.2", "r"), (["p-xyz"], "0.0.2", "r"),
                                     (["p-bbbbbbbbbb"], "0.0.2", " "), (["p-bbbbbbbbbb"], "next", "r"),
                                     (["p-bbbbbbbbbb", "p-bbbbbbbbbb"], "0.0.2", "r")):
            with self.assertRaises(self.R.RefusedError):
                self.R.receive(ids, version, reason, self.root)
        self.assertEqual(self.ledger.read_text(), before)

    def test_intake_names_the_way_to_record_a_held_back_proposal(self) -> None:
        out = io.StringIO()
        result = {"duplicates": [], "moved": [], "malformed": ["one: p-cccccccccc: a field"], "privacy_listed": [],
                  "privacy": ["one: p-dddddddddd: a term"], "received": [], "queued": [], "runs": 0, "skipped": 0}
        with mock.patch.object(self.R, "intake", return_value=result), contextlib.redirect_stdout(out):
            self.assertEqual(self.R.main(["intake", str(self.root / "out"), "--version", "0.0.2"]), 0)
        self.assertIn("release.py receive", out.getvalue())


class CutNamesThePush(Base):
    """`i-5ed7e8-b4d81b`: since `d-5ed7e8-2a5a73` the agent pushes, so the cut names the push as the next step."""

    def test_the_cut_names_the_push_as_the_next_step(self) -> None:
        R = release()
        home = init_repo(self.root / "cut")
        (home / "a.txt").write_text("a\n")
        commit(home, "chore: a")

        def commit_them(message: str, files: list[str], root: Path) -> int:
            git(root, "add", *files)
            git(root, "commit", "-q", "-m", message)
            return 0

        with mock.patch.object(R, "release", side_effect=lambda v, r: (r / "VERSION").write_text(v) or "git tag"), \
                mock.patch.object(R, "commit_files", side_effect=commit_them):
            lines = R.cycle_cut("0.0.9", home)
        text = "\n".join(lines)
        self.assertNotIn("when the owner says", text)
        self.assertIn("next: push", text)
        self.assertIn("v0.0.9", text)
        batch = "\n".join(R.cycle_report(home, self.root / "out", [], gather_fn=lambda r, o: {},
                                         check_fn=lambda root: ([], []), cutoff="2026-02-01"))
        self.assertIn("the push is the next step", batch)


class CommitTwoTiers(Base):
    """`d-5ed7e8-1e9727`, the two-tier gate: the full gate runs at integration points (a merge, the cut, a close); a
    feature's commit runs its own test modules, the release's staleness and privacy over the files named."""

    def setUp(self) -> None:
        super().setUp()
        self.R = release()

    def main(self, *argv: str) -> tuple[int, mock.MagicMock, str]:
        out = io.StringIO()
        with mock.patch.object(self.R, "commit_files", return_value=0) as committed, contextlib.redirect_stdout(out):
            code = self.R.main(["commit", *argv])
        return code, committed, out.getvalue()

    def test_the_fast_tier_runs_the_named_modules_and_privacy_over_the_named_files(self) -> None:
        gate = dict(self.R.fast_gate(["meta.tests.test_records_step_a", "meta.tests.test_release"], ["a.md", "b/c.py"]))
        self.assertEqual(list(gate), ["tests", "privacy"])
        self.assertEqual(gate["tests"][1:], ["-m", "unittest", "meta.tests.test_records_step_a", "meta.tests.test_release"])
        self.assertEqual(gate["privacy"][1:], [".agents/tools/bundle.py", "privacy", "--paths", "a.md", "b/c.py"])

    def test_the_command_takes_the_fast_tier_only_when_asked_and_the_full_gate_by_default(self) -> None:
        code, committed, _ = self.main("--fast", "--tests", "meta.tests.test_release", "-m", "test: x", "meta/tests/test_release.py")
        self.assertEqual(code, 0)
        self.assertEqual(committed.call_args.kwargs["gate"], self.R.fast_gate(["meta.tests.test_release"], ["meta/tests/test_release.py"]))
        code, committed, _ = self.main("-m", "test: x", "meta/tests/test_release.py")
        self.assertEqual(code, 0)
        self.assertNotIn("gate", committed.call_args.kwargs)  # the full gate, COMMIT_GATE, by default

    def test_a_fast_commit_of_deleted_files_only_has_no_privacy_step_to_fail(self) -> None:
        # `bundle.py privacy --paths` with no path exits 2: a commit that only deletes would always be refused.
        self.assertEqual([name for name, _ in self.R.fast_gate(["meta.tests.test_release"], [])], ["tests"])
        code, committed, _ = self.main("--fast", "--tests", "meta.tests.test_release", "-m", "chore: x", "meta/gone-for-good.md")
        self.assertEqual(code, 0)
        self.assertEqual([name for name, _ in committed.call_args.kwargs["gate"]], ["tests"])

    def test_the_fast_tier_names_its_tests_and_takes_no_module_that_is_not_one(self) -> None:
        for argv in (("--fast", "-m", "x", "a.md"), ("--fast", "--tests", "rm -rf", "-m", "x", "a.md"),
                     ("--tests", "meta.tests.test_release", "-m", "x", "a.md")):
            with self.subTest(argv=argv), self.assertRaises((self.R.RefusedError, SystemExit)):
                code, committed, out = self.main(*argv)
                if code:
                    raise SystemExit(code)
                committed.assert_not_called()


class TheQueueIsDrainedByTheReleasesOwnJudgement(Carry):
    """`release.py candidates --ready`: the rows a release may decide now, and why.

    `sources/README.md` says a candidate's *Lacks* is the proposing harvest's judgement and the release makes its
    own — in particular that a row asking only for a second carrier is admitted where the five steps are met
    without one. Nothing applied that: the table showed the harvest's view, so a queue of hundreds looked blocked
    on evidence when a large part of it was blocked on nobody re-reading it. Counted 2026-12-24.
    """

    def queue(self, *rows: str) -> Path:
        where = self.home / "meta/tracking/candidates.md"
        where.parent.mkdir(parents=True, exist_ok=True)
        where.write_text("# Candidates\n\n| Candidate | Kind | Lacks | Evidence | First seen | Since |\n"
                         "|---|---|---|---|---|---|\n" + "".join(rows))
        return where

    def test_a_row_lacking_nothing_is_ready(self) -> None:
        self.queue("| slug-a — A claim. | K | nothing | An incident. | 2026-01-01 | 0.0.24 |\n")

        ready = self.R.candidates_ready(self.home)

        self.assertEqual([r.slug for r in ready], ["slug-a"])
        self.assertIn("nothing", ready[0].why)

    def test_a_row_held_only_by_a_second_carrier_is_ready_and_says_why(self) -> None:
        self.queue("| slug-b — A claim. | K | a second carrier | An incident. | 2026-01-01 | 0.0.33 |\n")

        ready = self.R.candidates_ready(self.home)

        self.assertEqual([r.slug for r in ready], ["slug-b"])
        self.assertIn("second carrier", ready[0].why)
        self.assertIn("second occurrence", ready[0].why,
                      "the reader is told the rule that overrides the row's own text, not just that it is overridden")

    def test_a_method_row_held_by_a_second_carrier_is_not_ready(self) -> None:
        """`sources/README.md`: the second-repository relief is a *knowledge* candidate's. For a method candidate
        the owner's own instruction file is the common cause, so a second repository of theirs is not an
        independent occurrence. Found 2026-12-24 by using the command on the four oldest method rows."""
        self.queue("| slug-m — A claim. | M | a second carrier | An incident. | 2026-01-01 | 0.0.20 |\n",
                   "| slug-k — A claim. | K | a second carrier | An incident. | 2026-01-01 | 0.0.20 |\n")

        ready = self.R.candidates_ready(self.home)

        self.assertEqual([r.slug for r in ready], ["slug-k"],
                         "the relief is the knowledge candidate's; the method one keeps its common cause")

    def test_a_row_still_missing_evidence_is_not_ready(self) -> None:
        self.queue("| slug-c — A claim. | K | the literature | An incident. | 2026-01-01 | 0.0.41 |\n",
                   "| slug-d — A claim. | K | a cheap check that could catch it | An incident. | 2026-01-01 | 0.0.41 |\n")

        self.assertEqual([], self.R.candidates_ready(self.home),
                         "a step the release cannot supply by re-reading is still a step")

    def test_the_oldest_comes_first_so_a_release_drains_from_the_bottom(self) -> None:
        self.queue("| slug-new — A claim. | K | nothing | An incident. | 2026-01-01 | 0.0.41 |\n",
                   "| slug-old — A claim. | K | nothing | An incident. | 2026-01-01 | 0.0.24 |\n")

        self.assertEqual([r.slug for r in self.R.candidates_ready(self.home)], ["slug-old", "slug-new"])


class ANewNoteStartsFromAScaffold(Base):
    """`release.py note new SLUG`: the shape of a note before a word of it is written.

    Counted 2026-12-24, while admitting nine notes in one session: the build refused an unknown phase
    twice, once per batch, and once a bold lead-in collided with a `boundary:` — a rule nothing states
    until the build says so. The error messages are good; what was missing is a starting point
    (`i-5ed7e8-fb2558`).
    """

    def setUp(self) -> None:
        # A home is not built here: a scaffold reads the notes' own folder and writes one file, so the
        # fixture is that folder. Measured 2026-12-28, the heavier base cost this class 11.5 s of the suite.
        super().setUp()
        self.R = release()
        self.home = self.root / "home"
        (self.home / "sources/notes/active").mkdir(parents=True)

    def scaffold(self, slug: str = "a-new-claim", **kwargs) -> Path:  # noqa: ANN003
        return self.R.note_new(slug, root=self.home, **kwargs)

    def test_it_writes_the_note_where_its_state_puts_it(self) -> None:
        where = self.scaffold()

        self.assertEqual(where, self.home / "sources/notes/active/a-new-claim.md")
        self.assertTrue(where.exists())

    def test_every_field_a_note_carries_is_present_and_the_slug_is_filled(self) -> None:
        meta, _ = B.read_frontmatter(self.scaffold().read_text())

        self.assertEqual(meta.get("slug"), "a-new-claim", "the one field the tool can fill, it fills")
        for key in ("topic", "claim", "confidence", "check", "about", "rests_on", "strength",
                    "our_evidence", "seen_in", "cues", "phases"):
            self.assertIn(key, meta, f"`{key}` is missing, so it is forgotten rather than filled")

    def test_the_closed_vocabularies_are_in_the_file_as_comments(self) -> None:
        text = self.scaffold().read_text()

        for word in self.R.PHASES + self.R.CONFIDENCE + self.R.SEEN_IN:
            self.assertIn(word, text, f"{word!r} is a value the build refuses when it is guessed")

    def test_the_boundary_is_offered_once_and_not_twice(self) -> None:
        """The guard this item names: `boundary:` and the bold lead-ins are alternatives, and a scaffold
        that offers both writes the collision the build then refuses."""
        where = self.scaffold()
        meta, body = B.read_frontmatter(where.read_text())

        self.assertNotIn("boundary", meta, "the scaffold's standing form is the lead-ins, not the field")
        self.assertIn(self.R.BOUNDARY_SECTION, body)
        self.assertIn("boundary:", where.read_text(),
                      "the alternative is named in a comment, so the writer knows it exists")

    def test_it_carries_every_section_a_full_note_has(self) -> None:
        _, body = B.read_frontmatter(self.scaffold().read_text())

        headings = [text for _, level, text in self.R._headings(body) if level == 2]
        self.assertEqual(headings, list(self.R.NOTE_SECTIONS))

    def test_it_refuses_to_overwrite_a_note_that_exists(self) -> None:
        where = self.scaffold()
        where.write_text("mine\n")

        with self.assertRaises(B.RefusedError):
            self.scaffold()

        self.assertEqual("mine\n", where.read_text(), "a scaffold never costs a written note")


class TheSuiteRunsAsManyProcesses(Base):
    """`release.py tests`: the gate's slowest step, one process per module.

    Measured 2026-12-28, after the full gate crossed the host's tool timeout again: the suite is 231 s of
    the gate's 260 s, and two of its thirty-one modules are 69% of that. Run one process per module, four
    at a time, and the wall clock is 106 s with no failure; eight processes give 109 s, because the
    critical path is the slowest module. Splitting further is worse, not better (`i-5ed7e8-14398a`).
    """

    MODULE = ("import unittest\n\n\nclass T(unittest.TestCase):\n"
              "    def test_{name}(self) -> None:\n        self.assertTrue({passes})\n")

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.tests = self.root / "meta/tests"
        self.tests.mkdir(parents=True)
        (self.root / "meta/__init__.py").write_text("")
        (self.tests / "__init__.py").write_text("")

    def module(self, name: str, passes: bool = True) -> None:
        (self.tests / f"test_{name}.py").write_text(self.MODULE.format(name=name, passes=passes))

    def test_every_module_runs_and_a_passing_suite_returns_zero(self) -> None:
        self.module("one")
        self.module("two")

        code, report = self.R.run_tests(root=self.root)

        self.assertEqual(0, code)
        self.assertTrue(any("2 tests" in line for line in report),
                        f"the report counts what ran across the processes: {report}")

    def test_a_failing_module_fails_the_step_and_is_named_with_its_output(self) -> None:
        self.module("good")
        self.module("bad", passes=False)

        code, report = self.R.run_tests(root=self.root)

        self.assertEqual(1, code)
        self.assertTrue(any("test_bad" in line for line in report), report)
        self.assertFalse(any("test_good" in line and "x " in line for line in report),
                         "only the failing module is named; a passing one is not noise")
        self.assertTrue(any("FAILED" in line or "AssertionError" in line for line in report),
                        f"the tail of the failure is shown, not only that there was one: {report}")

    def test_the_modules_are_reported_in_a_fixed_order(self) -> None:
        for name in ("c", "a", "b"):
            self.module(name, passes=False)

        _, report = self.R.run_tests(root=self.root)

        named = [line.strip() for line in report if line.startswith("  x ")]
        self.assertEqual(["x meta.tests.test_a", "x meta.tests.test_b", "x meta.tests.test_c"], named,
                         "processes finish in any order; the report does not")

    def test_the_report_names_the_slowest_modules(self) -> None:
        """The wall clock of a sharded suite is its slowest module, not its total, so every run says
        which one that is — otherwise the next person measures it again by hand."""
        self.module("one")
        self.module("two")

        _, report = self.R.run_tests(root=self.root)

        self.assertRegex(report[-1], r"slowest test_(one|two) \d+ s")

    def test_a_test_process_does_not_inherit_the_gates_index(self) -> None:
        """`i-5ed7e8-c22ccf`: the gate names its export's index for its own steps; a test builds its own
        repositories, so its git state is not set from outside."""
        (self.tests / "test_env.py").write_text(
            "import os, unittest\n\n\nclass T(unittest.TestCase):\n"
            "    def test_no_index(self) -> None:\n"
            "        self.assertNotIn('GIT_INDEX_FILE', os.environ)\n")

        with mock.patch.dict(os.environ, {"GIT_INDEX_FILE": "/nonexistent/gate-index"}):
            code, report = self.R.run_tests(root=self.root)
            kept = os.environ["GIT_INDEX_FILE"]

        self.assertEqual(0, code, report)
        self.assertEqual("/nonexistent/gate-index", kept, "the runner's own environment is left as it was")

    def test_the_gate_runs_the_suite_this_way(self) -> None:
        step = dict((name, command) for name, command in self.R.COMMIT_GATE)

        self.assertIn("tests", step)
        self.assertIn("tests", step["tests"], f"the full gate still runs the slow serial discover: {step['tests']}")


class TheGatesStepsRunAtOnce(Base):
    """The gate's steps do not wait for each other.

    They read the same export and write nothing in it, so running them one after another only adds their
    times. Measured 2026-12-28: the suite is about 112 s and `check` about 29 s, and run in turn that is
    over the host's tool timeout while run together it is not (`i-5ed7e8-14398a`).
    """

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        # `init_repo`, not a bare `git init`: it sets the repository's identity, without which a commit
        # fails with status 128 anywhere no global identity is configured — which is every CI runner, and
        # no development machine. The test passed for months on the strength of the author's own git config.
        init_repo(self.root)
        (self.root / "a.txt").write_text("a\n")
        git(self.root, "add", "-A")
        commit(self.root, "chore: a tree")
        (self.root / "a.txt").write_text("b\n")

    def gate_of(self, seconds: float) -> tuple:
        step = [sys.executable, "-c", f"import time; time.sleep({seconds})"]
        return (("one", step), ("two", step))

    def test_two_slow_steps_cost_about_one_of_them(self) -> None:
        start = time.monotonic()

        code = self.R.commit_files("chore: a commit", ["a.txt"], root=self.root,
                                   gate=self.gate_of(2), stale=lambda root: [])

        spent = time.monotonic() - start
        self.assertEqual(0, code)
        self.assertLess(spent, 3.4, f"the steps waited for each other: {spent:.1f} s for two 2 s steps")

    def test_a_failing_step_still_refuses_the_commit_and_is_named(self) -> None:
        bad = [sys.executable, "-c", "import sys; print('the reason'); sys.exit(1)"]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.R.commit_files("chore: a commit", ["a.txt"], root=self.root,
                                       gate=(("one", [sys.executable, "-c", "pass"]), ("two", bad)),
                                       stale=lambda root: [])

        self.assertEqual(1, code)
        self.assertIn("two", out.getvalue())
        self.assertIn("the reason", out.getvalue())
        self.assertEqual("chore: a tree", git(self.root, "log", "-1", "--format=%s").strip(),
                         "nothing is committed when a step fails")


class APassingStepStillSaysWhatItFound(Base):
    """A step that passes is not silent: its last line is printed beside its exit status.

    The suite names its slowest modules and `check` names what it checked, and both were captured and
    discarded while the step passed — the gate showed `exit 0` and nothing else, so the measurement the
    tool had just taken reached nobody (`p-374db91eca`: a tool's output read through a filter is not its
    output).
    """

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        # `init_repo`, not a bare `git init`: it sets the repository's identity, without which a commit
        # fails with status 128 anywhere no global identity is configured — which is every CI runner, and
        # no development machine. The test passed for months on the strength of the author's own git config.
        init_repo(self.root)
        (self.root / "a.txt").write_text("a\n")
        git(self.root, "add", "-A")
        commit(self.root, "chore: a tree")
        (self.root / "a.txt").write_text("b\n")

    def test_the_last_line_of_a_passing_step_is_printed(self) -> None:
        says = [sys.executable, "-c", "print('noise'); print('tests: 12 tests; slowest one 3 s')"]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.R.commit_files("chore: a commit", ["a.txt"], root=self.root,
                                       gate=(("tests", says),), stale=lambda root: [])

        self.assertEqual(0, code)
        self.assertIn("slowest one 3 s", out.getvalue())
        self.assertNotIn("noise", out.getvalue(), "its last line, not its whole output")

    def test_a_step_that_prints_nothing_is_still_reported(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.R.commit_files("chore: a commit", ["a.txt"], root=self.root,
                                gate=(("quiet", [sys.executable, "-c", "pass"]),), stale=lambda root: [])

        self.assertIn("quiet: exit 0", out.getvalue())


class AHeavyModuleIsSplitIntoItsClasses(Base):
    """The suite's wall clock is its slowest shard, and one module was 114 s of a 147 s gate.

    Measured 2026-12-28 from the gate's own line: `test_bundle` 114 s, `test_release` 46 s,
    `test_review_pilot` 34 s. Splitting every module into its classes was measured and is worse — 215
    processes, and each class slower under contention — but splitting *the heavy ones* keeps the
    process count near the modules' own and drops the critical path to the next module down
    (`i-5ed7e8-14398a`).
    """

    def setUp(self) -> None:
        super().setUp()
        self.R = release()
        self.tests = self.root / "meta/tests"
        self.tests.mkdir(parents=True)
        (self.root / "meta/__init__.py").write_text("")
        (self.tests / "__init__.py").write_text("")

    def module(self, name: str, classes: int) -> None:
        body = "import unittest\n\n"
        for n in range(classes):
            body += (f"\nclass C{n}(unittest.TestCase):\n"
                     f"    def test_it(self) -> None:\n        self.assertTrue(True)\n")
        (self.tests / f"test_{name}.py").write_text(body)

    def test_a_small_module_runs_whole(self) -> None:
        self.module("small", 3)

        self.assertEqual(["meta.tests.test_small"], self.R.test_shards(self.root))

    def test_a_module_with_more_classes_than_the_threshold_runs_one_process_per_class(self) -> None:
        self.module("heavy", self.R.TEST_SPLIT_CLASSES + 2)

        shards = self.R.test_shards(self.root)

        self.assertEqual(self.R.TEST_SPLIT_CLASSES + 2, len(shards))
        self.assertTrue(all(s.startswith("meta.tests.test_heavy.C") for s in shards), shards)

    def test_the_split_module_still_runs_every_one_of_its_tests(self) -> None:
        self.module("heavy", self.R.TEST_SPLIT_CLASSES + 2)
        self.module("small", 2)

        code, report = self.R.run_tests(root=self.root)

        self.assertEqual(0, code)
        self.assertTrue(any(f"{self.R.TEST_SPLIT_CLASSES + 4} tests" in line for line in report), report)
