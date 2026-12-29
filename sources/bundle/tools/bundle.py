#!/usr/bin/env python3
"""The agent-guides tool that every carrier runs. Python 3.11+, standard library only.

A carrier is a repository that holds this bundle in `.agents/`. This tool checks that copy against its
release (`SHA256SUMS`), checks what the carrier may write itself (its carrier file, its proposals to the
bundle), writes those proposals, and mints the ids its records carry. The release itself is built and carried by the home repository's
own tool, never by this one.

    python3 .agents/tools/bundle.py verify [TREE]               everything a carrier's gate should fail on:
                                                                checksums, links, reachability, session reads,
                                                                privacy, invisible characters, proposals, incoming
    python3 .agents/tools/bundle.py check-local [REPO...]       the carrier changed only what it owns
    python3 .agents/tools/bundle.py privacy [TREE] [--paths FILE...] [--terms FILE]
                                                                nothing that identifies a private repository,
                                                                its people or its infrastructure
    python3 .agents/tools/bundle.py privacy --commits RANGE [--repo R]
    python3 .agents/tools/bundle.py privacy --tracked [--repo R] [--baseline FILE [--write-baseline]]
                                                                the same rules over a range's commit messages
                                                                and added lines: what a push publishes
    python3 .agents/tools/bundle.py trailers [RANGE] [--repo R] no commit message in the range credits an assistant
                                                                (an attribution trailer, a "Generated with" line);
                                                                default @{u}..HEAD, else the commits on no remote
    python3 .agents/tools/bundle.py red-check RANGE [--repo R]  each fix commit touching code: its new or changed
                                                                tests fail on its parent and pass on it, or it says
                                                                `Red: none, <reason>`; carrier.toml's [red_check]
    python3 .agents/tools/bundle.py shell-check [--shell S] [--hook] [-- CMD]
                                                                under zsh, a variable assigned words with spaces and
                                                                expanded unquoted in the same command
    python3 .agents/tools/bundle.py carrier-id [REPO] [--mint]  the carrier's stored random id; --mint writes one
    python3 .agents/tools/bundle.py id d|i|s TEXT... [--repo R] a record id: decision, roadmap item, session
    python3 .agents/tools/bundle.py ids [--carrier REPO] FILE... record ids in files: malformed, defined twice,
                                                                or defined under another carrier's id
    python3 .agents/tools/bundle.py decisions FILE... [--migrate [--write]]
                                                                a decisions log: its Status cells, supersession
                                                                both ways, no agent over a person; --migrate adds
                                                                the Status column to a four-column log
    python3 .agents/tools/bundle.py report [TREE] [--json] [--check]   size per folder and session; budgets
    python3 .agents/tools/bundle.py changelog --since X.Y.Z     what changed after the version this carrier holds
    python3 .agents/tools/bundle.py home [TREE]                 the home this release came from, its parent tag, this
                                                                carrier's lineage, proposals and incoming waiting
    python3 .agents/tools/bundle.py usage show|set|add|use|forget|brief|summary|report|needs-consent|measure
                                                                consented usage data, local only; `show` says where;
                                                                `measure` a generalised figure the owner enters, or not
    python3 .agents/tools/bundle.py usage measure QUESTION [--raw] [--record FILE [--approve]]
                                                                a named question answered already generalised, over
                                                                this machine's own sessions; `--raw` the exact counts
                                                                for the owner alone; without `--approve` nothing is
                                                                written and the refusal is said aloud; `context` the
                                                                per-turn inventory over every carrier's transcripts
    python3 .agents/tools/bundle.py schedule --install|--remove|--status   the daily plugin update on this machine
                                                                (launchd or cron), outside every repository
    python3 .agents/tools/bundle.py spec FILE [--decisions LOG] [--plan PLAN]   a spec's requirements: each decided,
                                                                with a scenario, nothing open; --plan: each one cited
    python3 .agents/tools/bundle.py docs fingerprint OLD NEW | --rev REV FILE   what carries meaning, kept by an edit
    python3 .agents/tools/bundle.py docs lint FILE...           headings, links, anchors and mechanics of Markdown
    python3 .agents/tools/bundle.py plan page FILE [--out HTML] [--lang L]   a plan's state rendered as a page
    python3 .agents/tools/bundle.py machine [--mint | --write --waits W | --check]   this machine's random id and
                                                                its row in the machine register
    python3 .agents/tools/bundle.py export [--replace] DEST   the shipped files and SHA256SUMS: a release as it travels
    python3 .agents/tools/bundle.py propose --kind K --target SLUG [--topic SLUG] (--from FILE | --claim C --evidence E) [...]
                                                                one proposal to the bundle, in proposals/; --topic:
                                                                which part of the target, grouped by the home
    python3 .agents/tools/bundle.py proposals [--prune | --pack FILE | --from-outbox]
                                                                list them and what the home received; remove
                                                                the received; pack them; convert the old outbox
    python3 .agents/tools/bundle.py activate [--done]           a release received, brought into use: skills, agents,
                                                                proposals pruned, hooks; prints the triage left; the
                                                                session start offers it while `activated` is behind
    python3 .agents/tools/bundle.py install-skills [NAME...] [--check] [--force]
                                                                the bundle's skills, each merged with the
                                                                carrier's LOCAL.md, into .claude/skills/
    python3 .agents/tools/bundle.py secret keys|ask|rm|mv SOURCE [KEY [NEW]]
    python3 .agents/tools/bundle.py secret run SOURCE... -- CMD...
                                                                a secret used, never seen: SOURCE is
                                                                keychain:SERVICE or a dotenv file; keys and whether
                                                                set, a hidden dialog for a value, CMD run with the
                                                                values in its environment alone; never a value
    python3 .agents/tools/bundle.py new entry TITLE... [--write] a changelog entry skeleton with its minted id
    python3 .agents/tools/bundle.py docs-drift --range BASE..HEAD   documents a change left stale (also --staged,
                                                                --map, --refs, --report --since 7d); docs-map.toml
    python3 .agents/tools/bundle.py count SYMPTOM [FILE...]     how many entries mention a friction, by search:
                                                                entries, not incidents; a repeated line is flagged
    python3 .agents/tools/bundle.py memory-diff                 the local memories the repository does not hold
    python3 .agents/tools/bundle.py turns [--since DATE] [PROJECT_DIR...]
                                                                what the human said in this repository's local
                                                                session transcripts, oldest first; read-only

With no REPO, the repositories are this session's workspace: `AGENT_WORKSPACE` if it is set, else the
local manifest (see `MANIFEST`), which lists this machine's paths and never travels with the bundle.
"""

from __future__ import annotations

import sys

# Before any import that needs 3.11 (`tomllib`): an older interpreter gets one line, not a traceback. Written
# in syntax that 3.9 still parses, so the refusal is reached at all.
# A guard refuses with the refusing status whatever stopped it deciding: as the researcher's hook, where the host
# treats any status but 2 as a non-blocking error and lets the call through, this refusal exits 2 (d-5ed7e8-fe6673).
if sys.version_info < (3, 11):
    _old = (f"bundle.py needs Python 3.11 or newer; this is {sys.version.split()[0]} at {sys.executable}. "
            "Run it with a newer one: python3.11 .agents/tools/bundle.py ... (or uv run --python 3.11 ...)")
    if "research-hook" in sys.argv[1:]:
        sys.stderr.write(f"researcher: refused, the hook cannot decide ({_old})\n")
        raise SystemExit(2)
    if sys.argv[1:2] == ["hook"] and sys.argv[2:3] != ["guard"]:
        # A hook never stops the session (the owner, 2026-12-09): one line and a clean exit. The guard alone fails,
        # so its wiring runs the spare copy and then asks (`d-5ed7e8-ca4f26`).
        import json
        print(json.dumps({"systemMessage": f"bundle.py hook {' '.join(sys.argv[2:3])} did not run: {_old}"}))
        raise SystemExit(0)
    sys.exit(_old)

import argparse
import ast
import builtins
import collections
import datetime
import fnmatch
import functools
import glob
import hashlib
import html
import io
import json
import math
import os
import platform
import plistlib
import posixpath
import re
import secrets
import shutil
import statistics
import subprocess
import tarfile
import tempfile
import shlex
import time
import tomllib
import unicodedata
from collections import Counter
import dataclasses
from dataclasses import dataclass
from pathlib import Path
from typing import Callable
from urllib.parse import unquote


HERE = Path(__file__).resolve().parent
OWN_BUNDLE = HERE.parent
OWN_REPO = OWN_BUNDLE.parent

# Where this machine lists its carriers. Paths are per machine and never belong in the bundle: the
# bundle names a carrier only by its stored random id, in the home repository's carriers table.
MANIFEST = (Path(os.environ["XDG_CONFIG_HOME"]) if Path(os.environ.get("XDG_CONFIG_HOME") or ".").is_absolute()
            else Path.home() / ".config") / "agent-guides/carriers.toml"  # a relative value is ignored, as XDG says

# How a session says which repositories it has open. A machine carries more of this bundle than any
# session works on: the workspace is **all** the repositories open in this session and **only** those,
# because a carrier nobody is looking at must not receive a release, and an open one must not be left
# behind on an older version. Declared by argument, or by `AGENT_WORKSPACE` (paths separated as this
# platform separates them); the manifest is the fallback and says so.
WORKSPACE_ENV = "AGENT_WORKSPACE"


class NotACarrierError(RuntimeError):
    """A path given as a repository of the workspace holds no `.agents` bundle."""


class OutsideWorkspaceError(RuntimeError):
    """A carrier that this session does not have open, and therefore does not write to."""


class UndeclaredScopeError(RuntimeError):
    """Raised when a command that writes was given no scope, and would otherwise take every carrier."""


class DirtyTreeError(RuntimeError):
    """A carrier's bundle holds uncommitted changes that a write would overwrite."""


class RefusedError(RuntimeError):
    """A request the tool will not carry out as given: an empty set, an unknown name, an ambiguous key.

    Each of these used to surface as a traceback (`IndexError`, `KeyError`, `CalledProcessError`) or,
    worse, as silence; a refusal says what was asked and why it is not done, and exits 2.
    """


# --- documents -------------------------------------------------------------------------------------


def _hidden(rel: str) -> bool:
    """A dotfile or anything under a dot-folder: `.DS_Store`, an editor's swap file, a cache."""
    return any(part.startswith(".") for part in rel.split("/"))


def _header_span(text: str, suffix: str) -> tuple[int, int] | None:
    """Where a markdown document's frontmatter starts and ends, in characters, or None when it has none."""
    if suffix != ".md" or not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    return (0, end + 5) if end != -1 else None


def header(path: Path) -> str:
    """A document's frontmatter block, fences included, or the empty string."""
    text = path.read_text(encoding="utf-8")
    span = _header_span(text, path.suffix)
    return "" if span is None else text[span[0] : span[1]]


def field(front: str, name: str) -> str | None:
    """One top-level field's raw value, trailing comment dropped: how headers before 0.0.22 are read."""
    match = re.search(rf"^{name}:[ \t]*(.*?)[ \t]*(?:#.*)?$", front, re.MULTILINE)
    return match.group(1) if match else None


def _markdown(tree: Path) -> list[str]:
    """The shipped documents: what links, headings and sessions are read from."""
    return [rel for rel in shipped(tree) if rel.endswith(".md")]


# The note lifecycle: the folder a note sits in is its state. A carrier holds `active` and `review`;
# `retired` stays in the home repository, which is what keeps a withdrawn note from costing a carrier
# anything.
NOTE_STATES = ("active", "review", "retired")
NOTES = "knowledge/notes"


def _a_bundle(tree: Path) -> Path:
    """The tree, or a refusal: a check run over a folder that is not a bundle passes on nothing."""
    if not (tree / "README.md").exists() or not (tree / "method").is_dir():
        raise NotACarrierError(f"{tree} is not a bundle: expected `README.md` and `method/` in it")
    return tree


def _rels(tree: Path, pattern: str) -> list[str]:
    return [p.relative_to(tree).as_posix() for p in tree.glob(pattern) if p.is_file() and not _hidden(p.relative_to(tree).as_posix())]

# --- links -----------------------------------------------------------------------------------------
# A link is `](target)`, optionally `](<target> "title")`. Only relative ones are the bundle's to keep
# true: a scheme (`https:`, `mailto:`), an absolute path and a bare `#anchor` are skipped. Fenced
# blocks and inline code are examples, not pointers, and are skipped too.

LINK = re.compile(r"\]\(\s*<?([^()\s<>]+)>?(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
INLINE_CODE = re.compile(r"(`+).+?\1")
FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")


def _prose(lines: list[str]) -> list[bool]:
    """For each line, whether it is prose: outside every fenced block, fence lines included."""
    out, fence = [], None
    for line in lines:
        m = FENCE.match(line)
        if fence is None and m:
            fence = m.group(1)
            out.append(False)
        elif fence is not None:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line.strip()[len(m.group(1)):].strip():
                fence = None
            out.append(False)
        else:
            out.append(True)
    return out


def _each_link(text: str, visit) -> tuple[str, int]:  # noqa: ANN001 -- visit: (target) -> str | None
    """Calls `visit` on every link target in prose; a string it returns replaces that target.

    Returns:
        The text with the replacements made, and how many were made.
    """
    lines = text.split("\n")
    count = 0
    for i, (line, prose) in enumerate(zip(lines, _prose(lines))):
        if not prose or "](" not in line:
            continue
        code = [m.span() for m in INLINE_CODE.finditer(line)]
        pieces, at = [], 0
        for m in LINK.finditer(line):
            if any(a <= m.start() < b for a, b in code):
                continue
            new = visit(m.group(1))
            if new is not None and new != m.group(1):
                pieces += [line[at : m.start(1)], new]
                at = m.end(1)
                count += 1
        lines[i] = "".join(pieces) + line[at:]
    return "\n".join(lines), count


def _relative(target: str) -> tuple[str, str] | None:
    """(path, `#anchor` or ""), or None for a link that is not a relative path."""
    if target.startswith(("#", "/")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
        return None
    path, _, anchor = target.partition("#")
    return unquote(path), ("#" + anchor if anchor else "")


def _resolve(rel: str, target: str) -> str | None:
    """A link in document `rel`, as a path relative to the folder `rel` is relative to; None for a
    link that is not a relative path. A link that leaves that folder resolves to `../…`."""
    parts = _relative(target)
    if parts is None or not parts[0]:
        return None
    return posixpath.normpath(posixpath.join(posixpath.dirname(rel), parts[0]))


def _outside(resolved: str) -> bool:
    return resolved == ".." or resolved.startswith("../")


def _links(tree: Path, rel: str) -> list[tuple[str, str]]:
    """(target as written, bundle-relative path it resolves to) for every checkable link in `rel`."""
    found: list[tuple[str, str]] = []

    def visit(target: str) -> None:
        resolved = _resolve(rel, target)
        if resolved is not None:
            found.append((target, resolved))

    _each_link((tree / rel).read_text(encoding="utf-8", errors="replace"), visit)
    return found


def link_problems(tree: Path) -> list[str]:
    """Every relative link in a shipped document that is dead, or that leaves the bundle.

    A dead pointer reads as a reference until somebody follows it. A link out of `.agents/` points into
    whatever repository holds the copy, which is a different one in every carrier: in the home it finds
    the full notes and the release records, and in a carrier it finds nothing. The carrier's own
    files (`incoming/` contents, evaluation reports, its proposals) are not read.
    """
    problems = []
    for rel in _markdown(tree):
        for target, resolved in _links(tree, rel):
            if _outside(resolved):
                problems.append(f"{rel}: links to {target}, outside the bundle, which a carrier does not have")
            elif not (tree / resolved).exists():
                problems.append(f"{rel}: links to {target}, which does not exist")
    return problems


def reachability_problems(tree: Path) -> list[str]:
    """Every active or under-review note that neither `knowledge/INDEX.md` nor an area index links to.

    The index is the mechanism: a note it does not route to is never read at the moment it applies.
    A retired note is exempt, because being out of the routing tables is what retiring it means.
    """
    indexes = [rel for rel in ("knowledge/INDEX.md",) if (tree / rel).exists()] + sorted(_rels(tree, "knowledge/areas/*.md"))
    linked = {resolved for index in indexes for _, resolved in _links(tree, index)}
    # Since 0.0.30 a note is reached through its card: the index links the card, the card links the note.
    linked |= {resolved for card in sorted(linked) if card.startswith("knowledge/cards/") and (tree / card).is_file()
               for _, resolved in _links(tree, card)}
    problems = [
        f"{rel}: an {rel.split('/')[2]} note that no index or card links to (knowledge/INDEX.md, its cards)"
        for state in ("active", "review")
        for rel in sorted(_rels(tree, f"{NOTES}/{state}/**/*.md"), key=str.encode)
        if rel not in linked
    ]
    # A card is one lookup from the index, or it is not the entry point it is meant to be (0.0.23).
    from_index = {resolved for _, resolved in _links(tree, "knowledge/INDEX.md")} if (tree / "knowledge/INDEX.md").exists() else set()
    problems += [f"{rel}: a card that knowledge/INDEX.md does not link to"
                 for rel in sorted(_rels(tree, "knowledge/cards/*.md"), key=str.encode) if rel not in from_index]
    return problems

# --- privacy ---------------------------------------------------------------------------------------
# Nothing in the bundle may let a reader identify, directly or by putting details together, a private
# repository, its owner, organisation, customers, users or infrastructure, or any person who uses or
# iterates the bundle: it travels through public carriers. Until 2026-09-24 that was a sentence in the
# method, and a review that day found the bundle full of what it forbids -- figures, exact constants,
# quoted code, field names, time zones, and carrier ids that could be reversed -- each one written by a
# session that had the sentence in front of it. A rule that is only remembered is not kept.
#
# The rules are generic and need no private word to run: they are the shapes a leak takes. What only
# this machine knows -- the names of its private repositories, owners, customers -- lives in a local
# terms file that never travels (`default_terms_path`), and every term in it is a failure too.
#
# A FAIL is a leak. A WARN is advisory: a large exact count or a long quote is sometimes the evidence
# itself, and only a reader tells a fingerprint from a round number. `privacy-allow: <reason>` on a line
# (in markdown, inside an HTML comment) waives that line, on the user's explicit instruction; an agent may
# write `privacy-allow: agent: <reason>`, which answers a WARN and never a FAIL (`d-5ed7e8-37c343`). Every
# waiver is printed on every run, an agent's marked as such, so none is silent.

# Where the evidence of a note is written. What a carrier's own code said is quoted and named there,
# so there, and in all of `tracking/`, code names and long quotes are read as what they usually are.
EVIDENCE_HEADINGS = ("where it came from", "evidence")
# Where published work is cited. A version, a count or a title quoted from a paper names the paper, not
# a carrier, so these sections and `references.md` are exempt from the quote, count and version rules.
LITERATURE_HEADINGS = ("literature",)
LITERATURE_FILES = ("references.md",)

# Mail domains the IETF reserves for examples and tests: an address there reaches nobody.
EXAMPLE_MAIL_DOMAINS = ("example.com", "example.org", "example.net", "example", "test", "invalid", "localhost")
EMAIL = re.compile(r"(?<![\w.%+-])([A-Za-z0-9._%+-]+)@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})(?![\w-])")

# The forges whose paths are `owner/repo`. A path on one names somebody, and the owner is the part a
# reader follows to the rest of their work.
FORGE_HOSTS = ("github.com", "gitlab.com", "bitbucket.org", "codeberg.org", "gitea.com", "git.sr.ht",
               "gist.github.com", "raw.githubusercontent.com")
FORGE = re.compile(
    r"(?<![\w.-])(?:[a-z+]+://)?(?:[\w.-]+@)?(" + "|".join(map(re.escape, FORGE_HOSTS)) + r")(?::\d+)?[/:]~?([\w.-]+)(?:/([\w.-]+))?",
    re.IGNORECASE)
# Owners that are placeholders in examples (`owner/repo`), and first path segments of a forge that are
# its own pages rather than an account.
FORGE_PLACEHOLDER_OWNERS = frozenset({"owner", "user", "you", "your-org", "your-name", "your-user", "org", "example", "me", "someone", "name"})
FORGE_PAGES = frozenset({"about", "features", "pricing", "marketplace", "topics", "settings", "login", "apps", "enterprise",
                         "security", "site", "explore", "collections", "readme", "en", "docs", "solutions", "resources", "trending"})
# Public projects the bundle cites as literature, as `owner/repo`, lowercase. A citation names a project
# the world already knows; any other forge path names somebody. None is cited on a forge today.
PUBLISHED_PROJECTS: frozenset[str] = frozenset()

# A home folder carries its owner's login name. Placeholders written in examples are not anybody's.
HOME_PATH = re.compile(r"(?<![\w/.~-])(?:/Us(?:ers)/|/ho(?:me)/|[A-Za-z]:\\Us(?:ers)\\)([^\s/\\`'\"<>)\]]+)|(?<=/)-Users-([A-Za-z0-9._]+)-")
HOME_PLACEHOLDERS = frozenset({"you", "user", "username", "me", "name", "example", "runner", "shared", "someone", "$user", "${user}", "<you>"})

# An id somebody chose, `[A-Z]{2,}-\d{2,}`, is a tracker's key: it names the project it was chosen in.
CHOSEN_ID = re.compile(r"(?<![\w-])([A-Z]{2,})-(\d{2,})(?![\w-])")
# Prefixes of the same shape that name a published standard, report or primitive, never a project.
CITATION_ID_PREFIXES = frozenset({"RFC", "CVE", "CWE", "ISO", "IEC", "IEEE", "ECMA", "ES", "PEP", "UTF", "UCS", "SHA", "AES", "RSA",
                                  "CRC", "HMAC", "ECDSA", "FIPS", "NIST", "SP", "ANSI", "HTTP", "TLS", "WCAG", "COVID"})
# Whole citation ids of that shape, for a report number that holds a prefix-and-number pair inside it.
CITATION_IDS = frozenset({"ESD-TR-73-51"})

CURRENCY_CODES = "USD|EUR|GBP|JPY|CNY|CHF|CAD|AUD|NZD|MXN|BRL|ARS|CLP|COP|PEN|UYU|INR|KRW|SGD|HKD|SEK|NOK|DKK|PLN|ZAR"
_AMOUNT = r"\d{1,3}(?:[,.\u00a0\u202f ]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?"
CURRENCY = re.compile(
    rf"(?<![\w$\\{{])(?:US|CA|AU|NZ|HK|MX|R)?[$€£¥₹₩]\s?(?:{_AMOUNT})(?:\s?(?:k|K|M|MM|bn|million|thousand|billion)\b)?"
    rf"|\b(?:{CURRENCY_CODES})\s?\$?\s?(?:{_AMOUNT})"
    rf"|(?<![\w.])(?:{_AMOUNT})\s?(?:{CURRENCY_CODES}|(?i:dollars?|euros?|pesos?|yen))\b")
# `$1` is a shell's first argument far more often than a price, so a symbol before one lone digit is
# not read as an amount. A price that small fingerprints nothing.
SHELL_ARGUMENT = re.compile(r"^\$\d$")

# An offset or a zone name places a person on the map.
TIMEZONE = re.compile(
    r"\b(?:UTC|GMT)\s?[+\-−–]\s?\d{1,2}(?::?\d{2})?\b"
    r"|\b\d\d:\d\d(?::\d\d(?:\.\d+)?)?[+\-−]\d\d:?\d\d\b"
    r"|\bEtc/GMT[+-]\d+"
    r"|\b(?:Africa|America|Antarctica|Asia|Atlantic|Australia|Europe|Indian|Pacific)/[A-Z][A-Za-z_]+(?:/[A-Z][A-Za-z_]+)?")

# A pinned library version is the dependency list of one codebase, which a search engine matches.
_VERSION = r"v?\d+(?:\.\d+)+(?:[-+.]?(?:a|b|rc|f|p|post|dev)\d+)*"

# A carrier or record id next to what the carrier does ties the id to a kind of business. The list is
# broad on purpose: a list of only the domains this bundle's own carriers work in would name them.
CARRIER_OR_RECORD_ID = re.compile(r"(?<![\w-])(?:r-([0-9a-f]{6})|[dis]-([0-9a-f]{6})-[0-9a-f]{3,6})(?![\w-])")
# The hex of ids written as examples (`r-abcdef`, `d-abcdef-123456`): obviously nobody's.
EXAMPLE_ID_HEX = frozenset({"abcdef", "aaaaaa", "bbbbbb", "cccccc", "000000", "fedcba"})
DOMAIN_NOUNS = ("bank", "banking", "loan", "fraud", "credit card", "debit card", "credit-card", "debit-card",
    "card number", "cardholder", "prepaid card", "card issuing", "card issuer", "card present", "card-present",
    "card-not-present", "wallet", "invoice", "tax", "payroll", "insurance", "trading", "crypto", "national id",
    "passport", "citizen", "election", "voter", "court", "patient", "clinic", "hospital", "medical", "pharmacy",
    "student", "school", "university", "vehicle", "merchant", "retail", "restaurant", "hotel", "dating",
    "social network",
    # Eleven more, queued with their cost measured at zero and approved by the owner on 2026-12-01: media,
    # travel, devices and the things that carry them. A note from any of these domains used to read as a
    # note from no domain at all.
    "album", "booking", "drone", "iot", "movie", "playlist", "podcast", "printer", "robot", "song", "tablet")
DOMAIN_NOUN = re.compile(r"\b(?:" + "|".join(re.escape(n) for n in DOMAIN_NOUNS) + r")(?:e?s)?\b", re.IGNORECASE)
# Where a noun names no domain, each exception as narrow as the false positive it answers (the 0.0.35
# review found wider ones let real evidence through). Empty since the owner's reading of 2026-11-26
# (`d-5ed7e8-966ff3`): the three words these answered — a unit of length, *technical debt*, git's working
# copy — are ordinary software words and left the list itself, which is the cheaper fix. The table stays
# because the next false positive may be a word that does name a domain in some other sentence.
# There was a `DOMAIN_NOUN_IDIOM` table here, consulted on every match by an `_idiom` helper, and it was
# empty — so the helper could only ever return False while reading, to anyone changing this check, as a
# working filter. Removed 2026-11-30: a filter that filters nothing is worse than none, which is the
# shape this file names most often and had grown inside the privacy check itself. An idiom that needs
# excusing gets a rule here when there is one, with the occurrence that asked for it.



# Names in code: `camelCase`, `PascalCase` with two humps or more, `snake_case`, `SCREAMING_CASE`.
CODE_NAME_FORMS = (
    re.compile(r"^_*[a-z][a-z0-9]*[A-Z][A-Za-z0-9]*$"),
    re.compile(r"^[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]*)+$"),
    re.compile(r"^_*[a-z0-9]+(?:_[a-z0-9]+)+_*$"),
    re.compile(r"^_*[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+_*$"),
)
# Keys and names that vendors publish: an API's parameters, a CI's variables, a product's spelling.
# Naming one says which tool was used, which thousands of repositories share, not which repository.
VENDOR_KEYS = frozenset({
    "max_tokens", "stop_reason", "stop_sequences", "tool_use", "tool_result", "tool_choice", "cache_control", "input_schema",
    "pull_request", "workflow_dispatch", "GITHUB_TOKEN", "GITHUB_OUTPUT", "GITHUB_ENV", "XDG_CONFIG_HOME", "LC_ALL",
    "PYTHONPATH", "node_modules", "site_packages", "iOS", "macOS", "iPadOS", "tvOS", "watchOS", "GitHub", "GitLab",
    "JavaScript", "TypeScript", "PostgreSQL", "MySQL", "SQLite", "MongoDB", "OpenAPI", "WebSocket", "PowerShell", "DuckDB",
    "BigQuery", "PyPI", "YouTube", "LaTeX", "NumPy", "SciPy", "PyTorch", "TensorFlow", "FastAPI", "OpenAI", "DeepMind",
    "WebAssembly", "GraphQL", "DynamoDB", "CloudFormation", "PyInstaller", "OAuth",
})
# The bundle's own vocabulary, which every carrier already holds: header fields, the report's keys, the
# workspace variable. The tool's own names and Python's are added in `_public_names`.
BUNDLE_NAMES = frozenset({"forked_at", "retired_because", "superseded_by", "tokens_estimate", "context_share", "base_rule",
                          "base_from", "AGENT_WORKSPACE", "CLAUDE_md", "AGENTS_md"})

QUOTE = re.compile(r"\"([^\"\n]+)\"|“([^”\n]+)”")
BLOCKQUOTE = re.compile(r"^\s*>\s+(.*\S)")
# A large number, with or without thousands separators; years, dates, ids and decimals are not read.
LARGE_NUMBER = re.compile(r"(?<![\w.,:/#@$€£¥-])(\d{1,3}(?:[,\u00a0\u202f ]\d{3})+|\d{4,})(?![\w/:@%-]|[.,]\d)")
N_OF_M = re.compile(r"\b\d+\s+(?:of|out of)\s+(?:the\s+)?\d+\b")
# A number that names a standard ("RFC 7396", "RFC 7396 / 6902") is not a count.
STANDARD_NUMBER = re.compile(r"\b(?:RFC|ISO|IEC|IEEE|PEP)[\s-]*(?:\d+\s*/\s*)*$")
# The waiver. Assembled, so that this file's own source does not read as a waiver of this line.
PRIVACY_ALLOW = re.compile("privacy-" + r"allow:[ \t]*([^`\n|]*?)[ \t]*(?:-->|\||$)")
# A waiver whose reason begins `agent:` was written by an agent on its own judgement: it answers a WARN, never a
# FAIL, and is listed apart so the owner sees every one in the batch at the cut.
AGENT_WAIVER = re.compile(r"agent:\s*\S")
# The same shape for the record-id scan (0.0.32, d-5ed7e8-9e947a): an append-only entry that quotes an
# id-shaped placeholder is never rewritten, so without a marker its line is red for ever.
IDS_ALLOW = re.compile("ids-" + r"allow:[ \t]*([^`\n]*?)[ \t]*(?:-->|$)")
# A waiver written as documentation (`<reason>`) is an example of the syntax, not a waiver.
PLACEHOLDER_REASON = re.compile(r"^<[^>]*>$")
# What makes a fenced block an example rather than a record: a placeholder a reader has to replace.
PLACEHOLDER = re.compile(r"<[A-Za-z][\w .-]*>|\bexample\.(?:com|org|net)\b|\b(?:owner|OWNER)/(?:repo|REPO)\b|\b(?:YOUR|your)[-_]")


def default_terms_path() -> Path:
    """The local private terms file: one term per line, case-insensitive, never committed anywhere."""
    return _config_dir() / "private-terms.txt"


def read_terms(path: Path) -> list[str]:
    """The terms of a terms file; blank lines and `#` comments skipped."""
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.strip().startswith("#")]


@functools.lru_cache(maxsize=None)
def _public_names() -> frozenset[str]:
    """Names that are public wherever they appear: vendor keys, the bundle's own, this tool's, Python's.

    This tool travels in every carrier, so its own names are already public; so are Python's builtins
    and the standard library modules it imports, which an incident about the tool names in its evidence.
    """
    names = set(VENDOR_KEYS) | set(BUNDLE_NAMES) | set(globals()) | set(dir(builtins))
    for module in (os, re, sys, io, json, math, hashlib, shutil, subprocess, tarfile, tempfile, argparse, datetime, posixpath,
                   secrets, functools, tomllib, unicodedata, Path, str, dict, list):
        names |= set(dir(module))
    return frozenset(names)


def _emails(text: str) -> list[str]:
    found = []
    for m in EMAIL.finditer(text):
        domain = m.group(2).lower()
        if any(domain == d or domain.endswith("." + d) for d in EXAMPLE_MAIL_DOMAINS):
            continue
        if m.group(1) == "git" and domain in FORGE_HOSTS:
            continue  # the ssh user of a public forge; the forge rule judges the path after it
        found.append(m.group(0))
    return found


def _home_paths(text: str) -> list[str]:
    return [m.group(0) for m in HOME_PATH.finditer(text) if (m.group(1) or m.group(2) or "").lower() not in HOME_PLACEHOLDERS]


def _forge_paths(text: str) -> list[str]:
    found = []
    for m in FORGE.finditer(text):
        owner, repo = m.group(2).lower(), (m.group(3) or "").lower().removesuffix(".git")
        if owner in FORGE_PLACEHOLDER_OWNERS or owner in FORGE_PAGES or f"{owner}/{repo}" in PUBLISHED_PROJECTS:
            continue
        found.append(m.group(0))
    return found


def _chosen_ids(text: str) -> list[str]:
    for citation in CITATION_IDS:
        text = text.replace(citation, " ")
    return [m.group(0) for m in CHOSEN_ID.finditer(text) if m.group(1) not in CITATION_ID_PREFIXES]


def _amounts(text: str) -> list[str]:
    return [m.group(0).strip() for m in CURRENCY.finditer(text) if not SHELL_ARGUMENT.match(m.group(0).strip())]


def _offsets(text: str) -> list[str]:
    return [m.group(0) for m in TIMEZONE.finditer(text)]


# Versions that name no codebase: this bundle's own (0.0.x while the format settles), and the published
# standards it follows, which every reader can look up.


def _ids_beside_domains(text: str) -> list[str]:
    ids = [m.group(0) for m in CARRIER_OR_RECORD_ID.finditer(text) if (m.group(1) or m.group(2)) not in EXAMPLE_ID_HEX]
    nouns = [m.group(0) for m in DOMAIN_NOUN.finditer(text)]
    return [f"{ids[0]} beside {nouns[0]!r}"] if ids and nouns else []


# How many lines of one paragraph an id and its description may be apart and still be read together: the line
# itself and the two before it (i-5ed7e8-408166). A blank line ends it.
NEARBY_LINES = 3


def _ids_beside_domains_across(previous: list[str] | str, text: str) -> list[str]:
    """An id on one line and a description of it a line or two later, in one paragraph (i-5ed7e8-408166): what
    the one-line rule cannot see once a sentence or a table wraps. Only what no line shows alone, and only
    where `text` is one of the two halves, so a pair is reported once, on the line that completes it."""
    before = [previous] if isinstance(previous, str) else list(previous)
    before = before[-(NEARBY_LINES - 1):]
    if not text.strip() or not before or any(not line.strip() for line in before):
        return []
    if any(_ids_beside_domains(line) for line in [*before, text]):
        return []
    together = "\n".join(before)
    if _ids_beside_domains(together):
        return []  # the lines before already held the pair
    return _ids_beside_domains(together + "\n" + text)


def _code_names(text: str) -> list[str]:
    found = []
    for span in INLINE_CODE.finditer(text):
        for token in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", span.group(0)):
            if token not in _public_names() and any(form.match(token) for form in CODE_NAME_FORMS):
                found.append(token)
    return found


# A frontmatter field a tool writes and no human reads as a number. A proposal's `digest` is twelve hex of the
# release's checksums, the same for every proposal written against that release — so when those twelve happen to
# be all digits, which is about one release in two hundred, *every* proposal any carrier writes against it trips
# the count rule and the home's intake holds them all back. Found 2026-12-23, with four proposals blocked at once.
MACHINE_FIELD = re.compile(r'^(digest|sha|sha256|checksum|fingerprint|id)\s*:\s*"?[0-9a-f]{7,64}"?\s*$', re.I)


def _large_counts(text: str) -> list[str]:
    found = []
    for m in LARGE_NUMBER.finditer(text):
        digits = re.sub(r"\D", "", m.group(1))
        if len(m.group(1)) == 4 and 1900 <= int(digits) <= 2100:
            continue  # a year
        if len(digits.rstrip("0")) < 2:
            continue  # one significant figure: an order of magnitude, which is what the rule asks for
        if STANDARD_NUMBER.search(text[:m.start(1)]):
            continue  # a standard's number
        if m.group(1).isdigit() and 7 <= len(digits) <= 40:
            # A digest, a hash or a checksum that happens to hold digits only. It used to need backticks
            # around it; the owner asked on 2026-12-29 that none of these raise anything at all, and a run
            # of seven or more digits with no thousands separator is not how a count of that size is written.
            continue
        if text[m.start(1) - 1 : m.start(1)] == "{" and text[m.end(1) : m.end(1) + 1] in ("}", ","):
            continue  # a regular expression's repeat count
        if MACHINE_FIELD.match(text.strip()):
            continue  # a hash a tool wrote into frontmatter, not a figure about anybody
        found.append(m.group(1))
    return found


def _n_of_m(text: str) -> list[str]:
    return [m.group(0) for m in N_OF_M.finditer(text)]


def _quotes(text: str) -> list[str]:
    # A proposal header's value that YAML needs quoted (`lacks: "refused: <reason>"`) is a value, not a quote.
    field_value = re.match(r"(?:" + "|".join(PROPOSAL_KEYS) + r'): (?=")', text)
    quoted = [q for m in QUOTE.finditer(text) if len((q := m.group(1) or m.group(2)).split()) >= 5
              and not (field_value and m.start() == field_value.end())]
    block = BLOCKQUOTE.match(text)
    return quoted + ([block.group(1)] if block and len(block.group(1).split()) >= 5 else [])


@dataclass(frozen=True)
class PrivacyRule:
    """One shape of leak: how bad it is, what finds it, and where it is not read.

    Attributes:
        level: "FAIL" (a leak; `privacy` exits 1 and `verify` fails) or "WARN" (advisory).
        find: The offending pieces of one line.
        evidence_only: Read only in *Where it came from* and *Evidence* sections and in `tracking/`.
        literature_exempt: Not read in *Literature* sections nor in `references.md`.
        placeholder_exempt: Not read in a fenced block that shows an obvious placeholder.
    """

    level: str
    find: Callable[[str], list[str]]
    evidence_only: bool = False
    literature_exempt: bool = False
    placeholder_exempt: bool = False


# Every file of a carrier's private folder starts with this line. Found as a line of its own anywhere that
# travels, it is a private file pasted out whole, whatever the rest of it holds and whatever no terms list
# names; written inside a sentence, as the method describes it, it is not.
PRIVATE_SENTINEL = "confidential: never leaves this repository"
PRIVATE_FOLDER = ".private"  # at the root: never under `docs/`, which a site generator publishes


# Usage data (`bundle.py usage`) is kept outside every repository: its files start with one of these, so a copy
# found in anything that travels fails the check, the way a pasted private file does.
CONSENT_FIRST = "# agent-guides usage consent \u2014 local only; see `bundle.py usage show`"
USAGE_HEADER = re.compile(r'\{\s*"agent-guides-usage"\s*:')


def _usage_records(text: str) -> list[str]:
    bare = text.strip()
    return ["usage data"] if bare == CONSENT_FIRST or USAGE_HEADER.match(bare) else []


def _sentinels(text: str) -> list[str]:
    bare = re.sub(r"^\s*(?:<!--|[#>*+`-])*\s*|\s*(?:-->|`)*\s*$", "", text)
    return [PRIVATE_SENTINEL] if bare.casefold() == PRIVATE_SENTINEL else []


PRIVACY_RULES: dict[str, PrivacyRule] = {
    "private-record": PrivacyRule("FAIL", _sentinels),
    "usage-record": PrivacyRule("FAIL", _usage_records),
    "email": PrivacyRule("FAIL", _emails, placeholder_exempt=True),
    "home-path": PrivacyRule("FAIL", _home_paths, placeholder_exempt=True),
    "forge-url": PrivacyRule("FAIL", _forge_paths, placeholder_exempt=True),
    "chosen-id": PrivacyRule("FAIL", _chosen_ids),
    "currency": PrivacyRule("FAIL", _amounts),
    "timezone": PrivacyRule("FAIL", _offsets),
    "id-beside-domain": PrivacyRule("FAIL", _ids_beside_domains),
    "code-identifier": PrivacyRule("FAIL", _code_names, evidence_only=True),
    "exact-count": PrivacyRule("WARN", _large_counts, literature_exempt=True),
    "n-of-m": PrivacyRule("WARN", _n_of_m, literature_exempt=True),
    "quote": PrivacyRule("WARN", _quotes, evidence_only=True, literature_exempt=True),
}


def term_hits(text: str, terms: list[str]) -> list[int]:
    """The positions, in the terms file, of every private term the line holds."""
    return [i for i, term in enumerate(terms, 1)
            if re.search(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", text, re.IGNORECASE)]


@dataclass(frozen=True)
class PrivacyLine:
    """One line to read, and the scope it sits in."""

    shown: str
    number: int
    text: str
    evidence: bool
    literature: bool
    placeholder_fence: bool


@dataclass(frozen=True)
class Finding:
    level: str
    rule: str
    where: str
    match: str
    # The warned line itself, kept only to fingerprint it for the ratchet (`privacy_fingerprint`); never printed.
    text: str = dataclasses.field(default="", compare=False, repr=False)


@dataclass
class PrivacyReport:
    """What one `privacy` run found, what it was told to let pass, and which private terms it used."""

    findings: list[Finding]
    allowances: list[tuple[str, str]]
    files: int
    terms: str
    skipped: str = ""
    partial: bool = False  # no private-terms list on this machine: the generic rules ran, the private names did not
    commits: int | None = None  # with `--commits`: how many commits; `files` is then their messages and changed files

    @property
    def failures(self) -> list[Finding]:
        return [f for f in self.findings if f.level == "FAIL"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.level == "WARN"]

    @property
    def agent_allowances(self) -> list[tuple[str, str]]:
        """The waivers an agent wrote on its own judgement, for the owner's batch at the cut."""
        return [(where, reason) for where, reason in self.allowances if AGENT_WAIVER.match(reason)]

    def notes(self) -> list[str]:
        """The warnings, every waiver, and which terms were checked: printed whether or not anything failed."""
        return ([f"  ! WARN {f.where} {f.rule}: {f.match}" for f in self.warnings]
                + [f"  . allowed {where}" + (" by an agent" if AGENT_WAIVER.match(reason) else "") + f": {reason}"
                   for where, reason in self.allowances]
                + [f"  ! WARN {self.terms}" if self.partial else f"  . {self.terms}"]
                + ([f"  . {self.skipped}"] if self.skipped else []))

    def summary(self) -> str:
        counts: dict[str, int] = {}
        for f in self.findings:
            counts[f"{f.level} {f.rule}"] = counts.get(f"{f.level} {f.rule}", 0) + 1
        per_rule = ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        scope = (f"{self.commits} commits ({self.files} messages and changed files)" if self.commits is not None
                 else f"{self.files} files")
        return (f"privacy over {scope}: {len(self.failures)} FAIL, {len(self.warnings) + self.partial} WARN, "
                f"{len(self.allowances)} allowed" + (f" ({per_rule})" if per_rule else "")
                + ("; partial: no private-terms list, private names not checked" if self.partial else ""))


def _bundle_rel(path: Path) -> str:
    """A file's path for scoping: inside the nearest `.agents` folder above it; from `meta/` or `sources/`
    for the home repository's own records (so `meta/tracking/` reads as evidence and `sources/references.md`
    as literature); else its name."""
    parts = path.resolve().parts
    for folder, keep in ((".agents", False), ("meta", True), ("sources", True)):
        if folder in parts:
            at = len(parts) - 1 - parts[::-1].index(folder)
            return "/".join(parts[at if keep else at + 1 :])
    return path.name


def _evidence_file(rel: str) -> bool:
    """A carrier's proposals, the outbox before them and the home's records: where what a carrier's own
    code said is quoted."""
    return rel.startswith(("tracking/", "meta/tracking/")) or (rel.startswith(f"{PROPOSALS}/") and is_carrier_owned(rel))


def _never_travels(rel: str) -> bool:  # noqa: D103
    """An evaluation report or material offered in `incoming/`: this repository's own, never published by
    the bundle, so not what the privacy check guards (an evaluation report names its repository)."""
    parts = rel.split("/")
    return (len(parts) == 1 and parts[0].startswith("evaluation-")) or (parts[0] == "incoming" and rel != "incoming/README.md")


def all_files(tree: Path) -> list[str]:
    """Every file of a bundle, the carrier's own and hidden ones included: what privacy, invisible-text and
    stray-file checks read. Only caches and a file browser's `.DS_Store` are left out, and only when it is
    one: a file of that name holding anything else is read like any other."""
    return sorted((p.relative_to(tree).as_posix() for p in tree.rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts and not _finder_metadata(p)), key=str.encode)


def _finder_metadata(path: Path) -> bool:
    """A `.DS_Store` that is what macOS writes: the name, and the store's magic bytes."""
    if path.name != ".DS_Store":
        return False
    with path.open("rb") as f:
        return f.read(8) == b"\x00\x00\x00\x01Bud1"


def stray_problems(tree: Path) -> list[str]:
    """Files no release ships and no carrier writes: hidden files, and anything in the carrier's own space
    that is not its carrier file, a proposal, the outbox of 0.0.22 and 0.0.23 (named by `proposal_problems`) or a
    markdown evaluation report. A malformed file in `proposals/` is named by `proposal_problems` too."""
    problems = []
    for rel in all_files(tree):
        top = rel.split("/")
        if top[0] == "incoming":
            continue
        if _hidden(rel):
            problems.append(f"{rel}: a hidden file in the bundle; no release ships one and no check reads it")
        elif is_carrier_owned(rel) and rel != CARRIER_FILE and rel not in OUTBOX and top[0] != PROPOSALS and not (
                len(top) == 1 and rel.startswith("evaluation-") and rel.endswith(".md")):
            problems.append(f"{rel}: not a file this repository owns in the bundle (carrier.toml, proposals/, evaluation-*.md)")
    return problems


def _privacy_lines(path: Path, rel: str, shown: str) -> list[PrivacyLine]:
    """Every line of a file with its scope: evidence, literature, and fenced with a placeholder.

    Headings are read in markdown only, outside its frontmatter and its fenced blocks, as `section`
    reads them; a section runs to the next heading of the same or a higher level.
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.split("\n")
    evidence_file, literature_file = _evidence_file(rel), rel.rsplit("/", 1)[-1] in LITERATURE_FILES
    if path.suffix != ".md":
        return [PrivacyLine(shown, n, line, evidence_file, literature_file, False) for n, line in enumerate(lines, 1)]
    span = _header_span(text, ".md")
    skip = text[: span[1]].count("\n") if span else 0
    prose = _prose(lines)
    placeholder = [False] * len(lines)
    i = 0
    while i < len(lines):
        if prose[i]:
            i += 1
            continue
        j = i
        while j < len(lines) and not prose[j]:
            j += 1
        shows = bool(PLACEHOLDER.search("\n".join(lines[i:j])))
        placeholder[i:j] = [shows] * (j - i)
        i = j
    out, stack = [], []  # stack: (level, heading text, lowercased)
    for n, line in enumerate(lines):
        m = HEADING.match(line) if prose[n] and n >= skip else None
        if m:
            level = len(m.group(1))
            stack = [h for h in stack if h[0] < level] + [(level, m.group(2).strip("*_ ").lower())]
        titles = [t for _, t in stack]
        evidence = evidence_file or any(t.startswith(EVIDENCE_HEADINGS) for t in titles)
        literature = literature_file or any(t.startswith(LITERATURE_HEADINGS) for t in titles)
        out.append(PrivacyLine(shown, n + 1, line, evidence, literature, placeholder[n] and not prose[n]))
    return out


def _squash(text: str) -> str:
    """Whitespace collapsed to single spaces and case folded: how a quote and the text it may quote are compared."""
    return " ".join(text.split()).casefold()


def bundle_text(tree: Path) -> str:
    """What a bundle itself says, normalised: its shipped files' text and the string literals of its tools.

    A quote of this is the bundle quoting itself, not somebody's words. A Python file contributes only the
    string literals `ast` reads (the pieces of an f-string one by one), so its code is not text; the carrier's
    own files (proposals, `incoming/`) are not shipped and so never excuse a quote.
    """
    parts: list[str] = []
    for rel in shipped(tree):
        path = tree / rel
        if path.is_symlink() or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".py":
            try:
                parts += [n.value for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
            except (SyntaxError, ValueError):
                parts.append(text)
        else:
            parts.append(text)
    return "\n".join(_squash(part) for part in parts)


def quotes_bundle(quote: str, text: str) -> bool:
    """Whether the whole quoted span, normalised, appears verbatim in `bundle_text`. A span that only contains
    words of the bundle inside a longer sentence of its own is not a quote of it."""
    span = _squash(quote)
    return bool(span) and span in text


def harvest_gap_problems(gaps: object, through: object = None) -> list[str]:
    """What is wrong with a carrier's `harvested_gaps`: the spans before its harvest frontier that no harvest
    has read (0.0.32). Each is `YYYY-MM-DD..YYYY-MM-DD` with real dates, the earlier one first, and the spans
    themselves run earliest first. A value that is not a list is one problem, not one per character of it.

    A span may name, after a colon, the sources it did not read (`..: transcripts`): the harvest read the rest,
    so the frontier passed it on purpose (0.0.34). A span with no such name was not read at all, and cannot
    reach `through`, the frontier: the frontier would then claim days nobody read, so it moves back instead.
    """
    where = f"{CARRIER_FILE}: `harvested_gaps`"
    if gaps is None:
        return []
    if not isinstance(gaps, list):
        return [f"{where} must be a list of `YYYY-MM-DD..YYYY-MM-DD` strings"]
    problems, last = [], None
    for span in gaps:
        if not isinstance(span, str) or not HARVEST_SPAN.match(span):
            problems.append(f"{where} holds {span!r}; each is `YYYY-MM-DD..YYYY-MM-DD`, the unread span")
            continue
        match = HARVEST_SPAN.match(span)
        start, _, end = match["span"].partition("..")
        try:
            first, second = datetime.date.fromisoformat(start), datetime.date.fromisoformat(end)
        except ValueError:
            problems.append(f"{where} holds {span!r}, which is not two real dates")
            continue
        if first > second:
            problems.append(f"{where} holds {span!r} backwards; a span runs from its earlier date to its later one")
        elif last and first < last:
            problems.append(f"{where} holds {span!r} after a later span; the spans run earliest first")
        if not match["unread"] and through and str(through) <= end:
            problems.append(f"{where} holds {span!r}, which reaches `harvested_through` ({through}) with nothing read; "
                            "move the frontier back to the last day read, or name the source not read (`..: transcripts`)")
        last = max(last, second) if last else second
    return problems


# Warnings the home lists over a proposal but never holds it back for (`d-5ed7e8-feeec8`).
PRIVACY_LISTED_ONLY = {"id-beside-domain-nearby"}


def held_proposal_warnings(result: "PrivacyResult") -> list:
    """The warnings the home's intake would hold a proposal back for: a WARN on a file under `proposals/`
    that no `privacy-allow` on its line answered (0.0.32). The carrier's own run reports them as failures,
    so a carrier is not told it may commit work the home will stop (`release.py` `proposal_privacy`).

    The test is on path components, not on a substring of the shown path: the tree walk shows a bundle-relative
    path (`proposals/p-1.md:5`) and `--paths` shows what the caller typed, so a slash-wrapped substring matched
    neither — the first version of this check never fired on the default invocation, found by review before release.
    """
    if getattr(result, "commits", 0):
        # A push is not an intake (the owner's first push of a forked history, 2026-12-29). Over a range of
        # commits the check reads every version of every file the range touched, including proposals written,
        # received and removed long before — none of which is on offer now. What *is* on offer is the working
        # tree, which `verify` reads and the home's intake reads again. Escalating here failed a legitimate
        # push on files that no longer exist, with no way to answer a line in a commit already made.
        return []
    held = []
    for f in result.findings:
        if f.level != "WARN" or f.rule in PRIVACY_LISTED_ONLY:
            continue
        path = f.where.rsplit(":", 1)[0].replace("\\", "/")
        if PROPOSALS in [part for part in path.split("/") if part]:
            held.append(f)
    return held



# --- the privacy ratchet (`d-5ed7e8-af36e9`) ---------------------------------------------------------------
# A warning printed on every run stops being read. A baseline holds one fingerprint per known warning: the
# file's path relative to its repository, the rule, and a short hash of the warned line, whitespace collapsed
# and case folded. Never the line's text or the value matched, so the file itself discloses nothing; and no
# line number, so a line that moves within its file keeps its fingerprint. A run with the baseline prints a
# new warning in full and counts the known ones. Writing it creates it when absent and afterwards only drops
# what is no longer found: a new warning is reworded, or allowed on its line (`privacy-allow`, an agent's `agent:`).
# A FAIL is never fingerprinted, so no baseline can hide one.
PRIVACY_BASELINE_HEADER = (
    "# The privacy ratchet's baseline (d-5ed7e8-af36e9): one known warning per line, as path, rule and a short\n"
    "# hash of the warned line; never its text. Written by `bundle.py privacy --tracked --baseline FILE\n"
    "# --write-baseline`, which only ever removes lines; never edit or add one by hand.\n")


def privacy_fingerprint(rel: str, rule: str, text: str) -> str:
    """One warning's fingerprint: `path<TAB>rule<TAB>sha256:` and 16 hex of the line's hash, normalised. The
    prefix keeps a hash that happens to be all digits from reading as an exact count to the check itself."""
    return f"{rel}\t{rule}\tsha256:{hashlib.sha256(_squash(text).encode('utf-8')).hexdigest()[:16]}"


def read_privacy_baseline(path: Path) -> Counter:
    """The fingerprints a baseline file holds, with how many warnings each stands for; empty when absent."""
    if not path.is_file():
        return Counter()
    return Counter(line for line in path.read_text(encoding="utf-8").split("\n") if line.strip() and not line.startswith("#"))


def finding_fingerprint(f: Finding, repo: Path) -> str:
    """A finding's fingerprint, its path made relative to `repo` when it lies inside it."""
    shown = f.where.rsplit(":", 1)[0]
    try:
        rel = Path(shown).resolve().relative_to(repo.resolve()).as_posix()
    except ValueError:
        rel = shown
    return privacy_fingerprint(rel, f.rule, f.text)


@dataclass
class BaselineSplit:
    """A run's warnings read against a baseline: the new ones, how many are known, and what is stale."""

    new: list[Finding]
    known: int
    stale: Counter
    found: Counter  # every warning's fingerprint, counted


def baseline_split(warnings: list[Finding], repo: Path, baseline: Counter, scope: set[str] | None = None) -> BaselineSplit:
    """Each warning is known while its fingerprint has a count left in the baseline, and new otherwise.

    `scope`, when given, is the relative paths read: a fingerprint of a file outside it is not called stale,
    because the run never looked there (the home's check reads `meta/` and `sources/` only)."""
    left, new, found = Counter(baseline), [], Counter()
    for f in warnings:
        mark = finding_fingerprint(f, repo)
        found[mark] += 1
        if left[mark] > 0:
            left[mark] -= 1
        else:
            new.append(f)
    stale = Counter({k: v for k, v in left.items() if v > 0 and (scope is None or k.split("\t", 1)[0] in scope)})
    return BaselineSplit(new, len(warnings) - len(new), stale, found)


def write_privacy_baseline(path: Path, split: BaselineSplit, existed: bool, baseline: Counter) -> int:
    """Writes the baseline: every warning found when there was none, and afterwards the old one less what is
    stale, never adding. Returns how many fingerprints it removed (or, on creation, wrote)."""
    kept = split.found if not existed else baseline - split.stale
    lines = sorted(kept.elements(), key=str.encode)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PRIVACY_BASELINE_HEADER + "".join(f"{line}\n" for line in lines), encoding="utf-8")
    return len(lines) if not existed else sum(split.stale.values())


@functools.lru_cache(maxsize=None)
def _private_folder_of(folder: Path) -> Path | None:
    """The private folder of the repository `folder` sits in, resolved, or None outside a repository."""
    try:
        top = Path(git(folder, "rev-parse", "--show-toplevel").strip()).resolve()
    except (subprocess.CalledProcessError, OSError):
        return None
    try:
        return (top / private_folder(top)).resolve()
    except (RefusedError, OSError):
        return (top / PRIVATE_FOLDER).resolve()


def _in_private_folder(path: Path) -> bool:
    """Whether a file lies in its repository's private folder, which never travels and so is never read."""
    try:
        here = path.resolve()
    except OSError:
        return False
    private = _private_folder_of(here.parent if here.parent.is_dir() else Path.cwd())
    try:
        return private is not None and here.is_relative_to(private)
    except OSError:
        return False


def privacy_check(tree: Path | None = None, paths: list[Path] | None = None, terms_file: Path | None = None,
                  commits: tuple[Path, str] | None = None, own: Path | None = None) -> PrivacyReport:
    """Reads every travelling file of a bundle, or the given files, for what could identify somebody.

    Args:
        tree: The `.agents` folder whose travelling files are read. Ignored when `paths` is given.
        paths: Files to read instead, anywhere: a hook checks a repository's README with the same rules.
        commits: (repository, range) to read instead: each commit's message, and the lines each commit adds
            (`commit_targets`), which is what a push publishes. The range is what `git rev-list` takes,
            words separated by spaces (`@{u}..HEAD`, `SHA --not --remotes`).
        own: The bundle whose own words a `quote` may repeat (default: this tool's). The home's check reads its
            records from the original tool, so it names the release, as the tracked run from `.agents/` does.
        terms_file: The private terms; default `default_terms_path()`. A default that is missing means
            no terms, said in the report; a file named here that is missing is refused, because a typo
            would otherwise check nothing and pass.

    Returns:
        The findings, the waivers honoured, the number of files read, and a line about the terms.
    """
    if terms_file is not None and not terms_file.is_file():
        raise RefusedError(f"--terms {terms_file}: no such file")
    source = terms_file or default_terms_path()
    terms = read_terms(source) if source.is_file() else []
    # Printed with `~` for the home folder: this line is pasted into sessions, and a home path is one
    # of the things this check exists to catch.
    shown = str(source).replace(str(Path.home()), "~", 1)
    # How many terms and which list, by a short hash of the normalised list: two machines, or two runs, that
    # print the same hash checked the same names, and the names themselves are never printed.
    normalised = sorted({term.casefold() for term in terms})
    fingerprint = hashlib.sha256("\n".join(normalised).encode("utf-8")).hexdigest()[:8]
    partial = not source.is_file()
    own_text = bundle_text(own or OWN_BUNDLE) if (own or OWN_BUNDLE).is_dir() else ""
    note = (f"partial: no private-terms list on this machine ({shown} does not exist), so no private name was checked"
            if partial else f"private terms: {len(normalised)} read from {shown}, list {fingerprint}")
    if commits:
        with tempfile.TemporaryDirectory() as scratch:
            targets, count = commit_targets(commits[0], commits[1], Path(scratch).resolve())
            report = _privacy_scan(targets, terms, note, partial, own_text)
        report.commits = count
        return report
    if paths:
        kept = [p for p in paths if not _in_private_folder(p)]
        skipped = len(paths) - len(kept)
        if skipped:
            # The same rule the commit check already applies (`commit_targets`): a private folder holds what
            # never travels, so a term inside it is not a leak, and a check that failed on it would make the
            # folder useless for the thing it exists for (the owner, 2026-12-29).
            note += f"; {skipped} file(s) skipped: they are in a private folder, which never travels"
        targets = [Target(p, _bundle_rel(p), str(p)) for p in kept]
    else:
        tree = _a_bundle(tree if tree is not None else OWN_BUNDLE)
        targets = [Target(tree / rel, rel, rel) for rel in all_files(tree) if not _never_travels(rel)]
    return _privacy_scan(targets, terms, note, partial, own_text)


@dataclass(frozen=True)
class Target:
    """One file the privacy check reads: where it is, its scope path, how it is shown, which of its lines are
    read (None: all), and the folder whose repository it belongs to (None: the file's own)."""

    path: Path
    rel: str
    shown: str
    lines: frozenset[int] | None = None
    home: Path | None = None


def commit_targets(repo: Path, rev_range: str, scratch: Path) -> tuple[list[Target], int]:
    """Each commit of a range as privacy targets: its message, and every file it adds lines to, written
    into `scratch` at its own path (so its scope reads as in the tree) with only the added lines read.

    A merge's message is read, and of its diff only the lines it writes itself (`_commit_files`). A binary file, or one with no added line, is not read. A git failure is a refusal of
    one line, never a traceback: the pre-push hook would block the push on it with nothing to act on."""
    try:
        shas = git(repo, "rev-list", "--reverse", *rev_range.split()).split()
    except subprocess.CalledProcessError as error:
        said = (error.stderr or "").strip().splitlines()
        raise RefusedError(f"--commits {rev_range}: not a range git reads here" + (f" ({said[-1]})" if said else "")) from None
    targets = []
    private = private_folder(repo) + "/"
    for sha in shas:
        short = sha[:10]
        try:
            message = scratch / short / "COMMIT_MESSAGE"
            message.parent.mkdir(parents=True, exist_ok=True)
            message.write_text(git(repo, "log", "-1", "--format=%B", sha), encoding="utf-8", errors="surrogateescape")
            targets.append(Target(message, message.name, f"{short} message", None, repo))
            for rel, lines in _commit_files(repo, sha):
                if not lines or rel.startswith(private):
                    continue  # nothing added, or the carrier's private folder, whose files are private by design
                if git(repo, "cat-file", "-t", f"{sha}:{rel}").strip() != "blob":
                    continue  # a submodule's pointer: the commit it names is that repository's to check
                content = git(repo, "cat-file", "blob", f"{sha}:{rel}", binary=True)
                if b"\0" in content:
                    continue
                copy = scratch / short / rel.encode("utf-8", "surrogateescape").decode("utf-8", "replace")
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_bytes(content)
                targets.append(Target(copy, _bundle_rel(copy), f"{short}:{rel}", frozenset(lines), repo))
        except subprocess.CalledProcessError as error:
            said = error.stderr.decode("utf-8", "replace") if isinstance(error.stderr, bytes) else (error.stderr or "")
            said = said.strip().splitlines()
            raise RefusedError(f"--commits {rev_range}: git could not read commit {short}"
                               + (f" ({said[-1]})" if said else "")) from None
    return targets, len(shas)


def _commit_files(repo: Path, sha: str) -> list[tuple[str, set[int]]]:
    """(path, the line numbers of the commit's version of it that the commit adds), for each file a commit
    adds or changes.

    The paths are read NUL-separated, never from a patch header, where git ends a path holding a space with
    a tab and C-quotes one holding a quote or a backslash. Each file's patch is then read on its own, its
    old path included so a rename still reads as one, and only its hunks are parsed.

    A merge is read as a combined diff: only the files it leaves different from every parent, and in them
    only the lines no parent holds, which the merge wrote itself (a conflict resolved by hand, or an evil
    merge). What it brings in from a parent is in that parent's commits, or was pushed before."""
    if len(git(repo, "rev-list", "--parents", "-n", "1", sha).split()) > 2:
        paths = [p for p in git(repo, "diff-tree", "-z", "-r", "--no-commit-id", "--cc", "--name-only", sha).split("\0") if p]
        return [(path, hunk_added(git(repo, "diff-tree", "-r", "--no-commit-id", "--cc", "-U0", "--no-color",
                                      "--no-ext-diff", sha, "--", f":(literal){path}"))) for path in paths]
    fields = git(repo, "diff-tree", "-z", "-r", "--root", "--no-commit-id", "--name-status", "-M",
                 "--diff-filter=AMRCT", sha).split("\0")
    files, i = [], 0
    while i < len(fields) and fields[i]:
        paths = fields[i + 1 : i + (3 if fields[i][0] in "RC" else 2)]
        i += 1 + len(paths)
        patch = git(repo, "diff-tree", "-r", "--root", "--no-commit-id", "-p", "-U0", "--no-color", "--no-ext-diff",
                    "-M", sha, "--", *(f":(literal){p}" for p in paths))
        files.append((paths[-1], hunk_added(patch)))
    return files


HUNK = re.compile(r"^(@{2,}) (?:-\d+(?:,\d+)? )+\+(\d+)(?:,\d+)? @{2,}")


def hunk_added(patch: str) -> set[int]:
    """The line numbers, in the result, that a zero-context patch of one file adds: a plain patch's `+`
    lines, or a combined (merge) patch's lines that are `+` against every parent.

    No header is read as a path. A hunk's body is every line after its `@@` header that starts with one
    prefix column per parent, each a space, `+` or `-`; a header line (`diff`, `@@`) starts otherwise."""
    added: set[int] = set()
    width, at = 0, 0
    for line in patch.split("\n"):
        if m := HUNK.match(line):
            width, at = len(m.group(1)) - 1, int(m.group(2))
            continue
        if not width or line.startswith("\\"):  # "\ No newline at end of file"
            continue
        prefix = line[:width]
        if len(prefix) < width or set(prefix) - set(" +-"):
            width = 0
        elif "-" not in prefix:  # a line the result holds
            if set(prefix) == {"+"}:
                added.add(at)
            at += 1
    return added


def _privacy_scan(targets: list[Target], terms: list[str], note: str, partial: bool, own_text: str = "") -> PrivacyReport:
    """The rules and the private terms over every target; see `privacy_check`. `own_text` is `bundle_text` of this
    tool's bundle: a `quote` that is verbatim in it is the bundle's own words and is not reported."""
    findings: list[Finding] = []
    allowances: list[tuple[str, str]] = []
    skipped: set[int] = set()
    for target in targets:
        path, rel, shown = target.path, target.rel, target.shown
        # A private repository's name is a leak anywhere but inside that repository: there it is the
        # repository's own name. Its proposals still leave it (the home takes them in), so they keep
        # every term, and so does the home, whose files are what it publishes.
        home = target.home or (path.parent if path.is_file() else path)
        own = set() if rel.startswith(f"{PROPOSALS}/") else _own_names(home)
        exempt = {i for i, term in enumerate(terms, 1) if term.casefold() in own}
        # A shipped file of this bundle is part of `own_text`, so it would excuse its own quotes: it keeps the warning.
        text_of_bundle = "" if path.resolve().is_relative_to(OWN_BUNDLE.resolve()) and not is_carrier_owned(rel) else own_text
        previous: list[str] = []
        for line in _privacy_lines(path, rel, shown):
            before = previous
            previous = [*previous, line.text][-NEARBY_LINES:] if line.text.strip() else []
            if target.lines is not None and line.number not in target.lines:
                continue
            where = f"{line.shown}:{line.number}"
            found: list[Finding] = []
            for name, rule in PRIVACY_RULES.items():
                if (rule.evidence_only and not line.evidence) or (rule.literature_exempt and line.literature) \
                        or (rule.placeholder_exempt and line.placeholder_fence):
                    continue
                found += [Finding(rule.level, name, where, hit, line.text) for hit in rule.find(line.text)
                          if not (name == "quote" and quotes_bundle(hit, text_of_bundle))]
            # Two lines read together can only warn: the window is wider than a sentence, so a person decides.
            found += [Finding("WARN", "id-beside-domain-nearby", where, f"{hit} (the lines before and this one)", line.text)
                      for hit in _ids_beside_domains_across(before, line.text)]
            # The term itself is not printed: this output is pasted into sessions and changelogs, and
            # the one thing it must not carry is the word it caught.
            hits = term_hits(line.text, terms)
            skipped.update(i for i in hits if i in exempt)
            found += [Finding("FAIL", "private-term", where, f"term on line {i} of the terms file")
                      for i in hits if i not in exempt]
            code = [m.span() for m in INLINE_CODE.finditer(line.text)]
            marker = next((m for m in PRIVACY_ALLOW.finditer(line.text)
                           if not any(a <= m.start() < b for a, b in code)), None)
            reason = marker.group(1).strip() if marker else ""
            if marker and PLACEHOLDER_REASON.match(reason):
                marker = None  # the syntax, written as an example of itself
            if marker and not reason:
                found.append(Finding("FAIL", "allow-without-reason", where, "a waiver must say why, and who asked"))
            elif marker:
                allowances.append((where, reason))
                # An agent's waiver (`d-5ed7e8-37c343`) answers only a warning: a leak still stops for a person.
                found = [f for f in found if f.level == "FAIL"] if AGENT_WAIVER.match(reason) else []
            findings += found
    said = (f"private terms on line{'s' if len(skipped) > 1 else ''} {', '.join(map(str, sorted(skipped)))} of the terms file "
            "skipped inside the repository they name (its folder or its origin remote); its proposals still checked") if skipped else ""
    return PrivacyReport(findings, allowances, len(targets), note, said, partial)


@functools.lru_cache(maxsize=None)
def _own_names(folder: Path) -> frozenset[str]:
    """The names, casefolded, of the git repository `folder` sits in: its folder's and its origin remote's.

    Empty outside a repository, and in a home that publishes what it holds: there a private term is a
    leak whatever it names. **Which that is comes from `visibility`, not from the file layout** (the
    owner, 2026-12-29). The layout says a repository builds releases; it does not say the releases are
    public, and reading one off the other left a home unable to hold anything of its own — the private
    folder and the private stance were built for carriers. A home that declares `visibility = "private"`
    keeps its own terms, like any other private repository, and what it ships is checked as ever, since
    `.agents/` and its proposals are what travel.
    """
    try:
        top = Path(git(folder, "rev-parse", "--show-toplevel").strip())
    except (subprocess.CalledProcessError, OSError):
        return frozenset()
    if (top / "sources/bundle/tools/bundle.py").is_file() and (top / "meta/tools/release.py").is_file():
        try:
            declared = str((read_carrier(top / ".agents") or {}).get("visibility") or "").strip()
        except (RefusedError, OSError):
            declared = ""
        if declared != "private":
            return frozenset()
    names = {top.name}
    try:
        remote = git(top, "remote", "get-url", "origin").strip()
    except (subprocess.CalledProcessError, OSError):
        remote = ""
    if remote:
        names.add(re.split(r"[/:]", remote.rstrip("/"))[-1].removesuffix(".git"))
    names |= _declared_own_terms(top)
    return frozenset(n.casefold() for n in names if n)


def _declared_own_terms(top: Path) -> set[str]:
    """The terms a **private** repository declares as its own in `own_terms`, so they are private inside it
    and a leak anywhere else (the owner, 2026-12-29).

    Read only when `visibility = "private"`, and `verify` refuses the field anywhere else: the carrier file
    is committed, so a public repository declaring them would publish the very names it wants kept. What
    this permits is bounded by what the skip already covers: a repository's own files and what it releases
    to its own carriers. **A proposal is still checked against every term**, because a proposal is what
    leaves for another home, and that is the one direction these names must not take.
    """
    try:
        carrier = read_carrier(top / ".agents") or {}
    except (RefusedError, OSError):
        return set()
    if str(carrier.get("visibility") or "").strip() != "private":
        return set()
    declared = carrier.get("own_terms")
    return {t.strip() for t in declared if isinstance(t, str) and t.strip()} if isinstance(declared, list) else set()


# --- sessions and their size ------------------------------------------------------------------------
# What each type of session loads is declared once, in the method: every invocation carries a `Reads:`
# list, one line per file, `- <bundle-relative path>` followed by ` §<heading>` for each section it
# needs (none: the whole file). A heading means only that section, from its line to the next heading
# of the same or a higher level. The tool reads those lists rather than keeping a copy of them: a table
# here would be a second source of truth, and the first draft of this command was exactly that, marked
# provisional until somebody reconciled it by hand. `SESSION_SOURCES` only says where each list is:
# the file, and which `Reads:` list in it counting from 0, because the bootstrap document carries two
# (the bootstrap itself, and the working invocation it installs for every coding session).
SESSION_SOURCES: dict[str, tuple[str, int]] = {
    "coding": ("method/prompt-bootstrap.md", 1),
    "consult": ("README.md", 0),
    "evaluate": ("method/prompt-evaluate.md", 0),
    "bootstrap": ("method/prompt-bootstrap.md", 0),
    "update": ("method/prompt-update.md", 0),
    "harvest": ("method/prompt-harvest.md", 0),
    # The reviewer subagent of the phased session: what it loads before it opens any card.
    "review": ("agents/knowledge-reviewer.md", 0),
}


def reads_lists(text: str) -> list[list[tuple[str, str | None]]]:
    """Every `Reads:` list in a document, in order, as (path, heading or None) parts."""
    lists, lines = [], text.split("\n")
    for i, line in enumerate(lines):
        if line.strip() != "Reads:":
            continue
        parts: list[tuple[str, str | None]] = []
        for item in lines[i + 1 :]:
            if not item.startswith("- "):
                break
            path, *headings = [piece.strip() for piece in item[2:].split(" §")]
            parts += [(path, h) for h in headings] if headings else [(path, None)]
        lists.append(parts)
    return lists


def sessions_of(tree: Path) -> tuple[dict[str, list[tuple[str, str | None]]], list[str]]:
    """The load set of every session type, read from the method's `Reads:` lists, and what is missing."""
    sessions, missing = {}, []
    for name, (rel, index) in SESSION_SOURCES.items():
        path = tree / rel
        found = reads_lists(path.read_text(encoding="utf-8")) if path.is_file() else []
        if index < len(found):
            # A subagent's definition is its prompt: loaded whole, before anything its list names.
            sessions[name] = ([(rel, None)] if rel.startswith("agents/") else []) + found[index]
        else:
            missing.append(f"session {name!r}: {rel} has no `Reads:` list number {index}")
    return sessions, missing


CONTEXT_WINDOW = 200_000
HEADING = re.compile(r"^(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")


def section(path: Path, heading: str | None) -> str | None:
    """A document, or one section of it: the heading line to the next heading of the same or higher level.

    Headings are read outside the provenance header and outside fenced blocks, where `# CLAUDE.md`
    in a template is an example and not a section of the method. None when the heading is absent.
    """
    text = path.read_text(encoding="utf-8")
    if heading is None:
        return text
    span = _header_span(text, path.suffix)
    skip = text[: span[1]].count("\n") if span else 0
    lines = text.split("\n")
    prose = _prose(lines)
    start = level = None
    for i in range(skip, len(lines)):
        m = HEADING.match(lines[i]) if prose[i] else None
        if not m:
            continue
        if start is None and m.group(2) == heading:
            start, level = i, len(m.group(1))
        elif start is not None and len(m.group(1)) <= level:
            return "\n".join(lines[start:i]) + "\n"
    return None if start is None else "\n".join(lines[start:])


def _session_parts(tree: Path, entries: list[tuple[str, str | None]]) -> tuple[list[tuple[str, str]], list[str]]:
    """(label, text) for every part of one session that is found, and a problem for every part that is not."""
    parts, missing = [], []
    for pattern, heading in entries:
        rels = sorted(_rels(tree, pattern), key=str.encode) if any(c in pattern for c in "*?[") else [pattern]
        if not rels:
            missing.append(f"{pattern}: matches no file")
        for rel in rels:
            label = rel + (f" § {heading}" if heading else "")
            if not (tree / rel).is_file():
                missing.append(f"{rel}: no such file")
                continue
            text = section(tree / rel, heading)
            if text is None:
                missing.append(f"{rel}: no heading {heading!r}")
            else:
                parts.append((label, text))
    return parts, missing


def session_problems(tree: Path, sessions: dict[str, list[tuple[str, str | None]]] | None = None) -> list[str]:
    """Every session whose `Reads:` list is missing, or names a file or a heading the tree does not have."""
    missing: list[str] = []
    if sessions is None:
        sessions, missing = sessions_of(tree)
    return missing + [f"session {name!r}: {problem}" for name, entries in sessions.items() for problem in _session_parts(tree, entries)[1]]


def _tokens(chars: int) -> int:
    return math.ceil(chars / 4)


def _folder(rel: str) -> str:
    """The folder a file is counted under: its first segment, two more under `knowledge/notes/` so states show."""
    parts = rel.split("/")
    if len(parts) == 1:
        return "(root)"
    if parts[:2] == ["knowledge", "notes"]:
        return "/".join(parts[:3]) if len(parts) > 3 else NOTES
    return parts[0]


def report(tree: Path, sessions: dict[str, list[tuple[str, str | None]]] | None = None) -> dict:
    """The size of what travels, per folder and per session type.

    Tokens are an **estimate**, `ceil(characters / 4)`, not a tokenizer's count: close enough to
    compare one release with the last and one session type with another, and labelled so nobody
    quotes it as a measurement.
    """
    sessions = sessions_of(tree)[0] if sessions is None else sessions
    folders: dict[str, dict[str, int]] = {}
    total = {"files": 0, "bytes": 0, "chars": 0}
    for rel in shipped(_a_bundle(tree)):
        data = (tree / rel).read_bytes()
        chars = len(data.decode("utf-8", errors="replace"))
        for row in (folders.setdefault(_folder(rel), {"files": 0, "bytes": 0, "chars": 0}), total):
            row["files"] += 1
            row["bytes"] += len(data)
            row["chars"] += chars
    for row in (*folders.values(), total):
        row["tokens_estimate"] = _tokens(row["chars"])
    by_session = {}
    for name, entries in sessions.items():
        parts, missing = _session_parts(tree, entries)
        chars = sum(len(text) for _, text in parts)
        tokens = _tokens(chars)
        by_session[name] = {
            "parts": [label for label, _ in parts],
            "missing": missing,
            "bytes": sum(len(text.encode()) for _, text in parts),
            "chars": chars,
            "tokens_estimate": tokens,
            "context_share": round(tokens / CONTEXT_WINDOW, 4),
        }
    return {
        "tree": str(tree),
        # Measured on 2026-10-05 from usage deltas on one machine: bundle text runs at about 2.9 characters
        # per token, so this estimate is about 1.4 times low. Every budget is set in this same unit, so
        # relative comparisons and the budgets stand; only the absolute figure is low.
        "tokens": "estimate: ceil(characters / 4), about 1.4× low for bundle text",
        "context_window": CONTEXT_WINDOW,
        "total": total,
        "folders": dict(sorted(folders.items(), key=lambda item: item[0].encode())),
        "sessions": by_session,
    }


def report_markdown(data: dict) -> str:
    """The report as two markdown tables, the estimate labelled in both."""
    lines = [
        f"# Bundle size — {data['tree']}",
        "",
        f"Tokens are an {data['tokens']}, not a tokenizer's count.",
        "",
        "| Folder | Files | Bytes | Tokens (est.) |",
        "|---|---:|---:|---:|",
        *[f"| {name} | {r['files']} | {r['bytes']} | {r['tokens_estimate']} |" for name, r in data["folders"].items()],
        f"| **total** | {data['total']['files']} | {data['total']['bytes']} | {data['total']['tokens_estimate']} |",
        "",
        f"| Session | Parts | Bytes | Tokens (est.) | Share of {data['context_window'] // 1000}k |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, s in data["sessions"].items():
        flag = f" (missing: {'; '.join(s['missing'])})" if s["missing"] else ""
        lines.append(f"| {name}{flag} | {len(s['parts'])} | {s['bytes']} | {s['tokens_estimate']} | {s['context_share']:.1%} |")
    return "\n".join(lines) + "\n"

# --- ids -------------------------------------------------------------------------------------------


# A carrier's id is random, minted once, and stored in the carrier's own file, `.agents/carrier.toml`,
# which no release writes, so every release keeps it.
#
# Until 2026-09-24 it was derived from the repository's remote, on the claim that a hash names the
# repository without naming it. It did not: a hash of an input somebody can guess is reversed by
# guessing, and one carrier was reversed from its owner's public repositories in a few dozen guesses.
# Six random hex say nothing about the repository; what ties them to it is only that it stores them.
CARRIER_FIELD = "carrier"
CARRIER_ID = re.compile(r"^r-[0-9a-f]{6}$")


def git(repo: Path, *args: str, binary: bool = False) -> str | bytes:
    result = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=not binary,
                            **({} if binary else {"encoding": "utf-8", "errors": "surrogateescape"}))
    return result.stdout


def tracked_files(repo: Path) -> list[Path]:
    """Every file git tracks in `repo` but the bundle's `.agents/`: what a public repository publishes, read
    without a list that a new file would fall outside of."""
    listed = str(git(repo, "ls-files", "-z")).split("\0")
    return [repo / rel for rel in listed if rel and not rel.startswith(".agents/") and (repo / rel).is_file()]


def stored_carrier_id(repo: Path) -> str | None:
    """The id a repository stores in `.agents/carrier.toml`, or None when it stores none.

    Raises:
        NotACarrierError: If the repository holds no bundle.
        RefusedError: If the stored value is not `r-` and six hex: a hand edit, and not an id to build on.
    """
    if not (repo / ".agents").is_dir():
        raise NotACarrierError(f"{repo}: no .agents folder, so no carrier id to read")
    value = (read_carrier(repo / ".agents") or {}).get(CARRIER_FIELD)
    if value is None:
        return None
    if not CARRIER_ID.match(value):
        raise RefusedError(f"{repo / '.agents' / CARRIER_FILE}: `{CARRIER_FIELD} = {value!r}` is not `r-` and six hex")
    return value


def repo_carrier_id(repo: Path) -> str:
    """A repository's stored id, or a refusal that names the command minting one.

    Never computed as a fallback: an id worked out when none is stored would have to come from
    something about the repository, which is the reversible id this replaced.
    """
    value = stored_carrier_id(repo)
    if value is None:
        raise RefusedError(
            f"{repo}: its .agents/{CARRIER_FILE} stores no `{CARRIER_FIELD}` id; mint one with "
            f"`bundle.py carrier-id --mint {repo}`, once, and commit it")
    return value


def mint_carrier_id(repo: Path, today: str | None = None, upstream: str | None = None) -> str:
    """Writes a new random id into a repository's carrier file, creating the file if needed, and returns it.

    Refused when one is already stored, never replaced: records carry the id as their prefix
    (`d-<repo6>-...`) and the home's carriers table keys its rows by it, so a second id would orphan both.
    A new carrier file also records today as the day the repository adopted the bundle.
    """
    present = stored_carrier_id(repo)
    if present is not None:
        raise RefusedError(f"{repo}: already stores {present}; an id is minted once and never replaced")
    tree = repo / ".agents"
    # The release names its home; an empty `upstream` is what marks the home itself (2026-10-07).
    try:
        home = read_frontmatter((tree / "README.md").read_text(encoding="utf-8"))[0].get("home") if (tree / "README.md").is_file() else None
    except FrontmatterError:
        home = None
    data = read_carrier(tree) or {"adopted": today or datetime.date.today().isoformat(), "upstream": upstream or home or "",
                                   "adapted": [], "declined": []}
    minted = "r-" + secrets.token_hex(3)
    write_carrier(tree, {CARRIER_FIELD: minted, **data})
    return minted


# Records that parallel sessions write in one carrier: a decision, a roadmap item, a session entry.
# A counter (`D-017`) is what two sessions pick at once, and what one carrier's log shares with the
# next carrier's; an id derived from the carrier and the text is neither.
RECORD_KINDS = {"d": "decision", "i": "roadmap item", "s": "session entry"}


def record_id(kind: str, text: str, carrier: str) -> str:
    """`<kind>-<repo6>-<content6>`: the carrier's six hex, then six hex of the text, whitespace collapsed.

    Minted once, when the record is written, and frozen: a later edit to the record does not move
    its id, so an audit checks the form, the prefix and uniqueness, never the hash against the text.
    """
    if kind not in RECORD_KINDS:
        raise RefusedError(f"record kind {kind!r}: one of {', '.join(RECORD_KINDS)}")
    content = " ".join(text.split())
    if not content:
        raise RefusedError("a record id is minted from the record's text, and none was given")
    return f"{kind}-{carrier.removeprefix('r-')}-{hashlib.sha256(content.encode()).hexdigest()[:6]}"


# How a record id is found in a document, and what counts as writing one down rather than citing it.
# A record is defined once, where it is written: a row whose first cell is the id (`| d-... |`), or a
# heading that carries it after a `·` (`## 2026-01-01 · s-... — title`). Anywhere else the id is a
# citation, and a citation may repeat. Fenced blocks are examples and are not read.
RECORD_ID = re.compile(r"\b[dis]-[0-9a-f]{6}-[0-9a-f]{6}\b")
# The first scheme ended in a sequence number (`d-abcdef-017`). Ids written under it stay valid as
# written and are never rewritten, so they are recognised, not reported as malformed.
LEGACY_RECORD_ID = re.compile(r"\b[dis]-[0-9a-f]{6}-\d{3}\b")
# What looks like an attempt at one: the kind letter, two parts, a digit somewhere. `d-abcdef-12345`
# (a digit dropped) and `D-ABCDEF-123456` (a case changed) are ids somebody meant, and a check that
# only reads well-formed ids never sees the ones that went wrong.
RECORD_ID_ATTEMPT = re.compile(r"(?<![\w-])[disDIS]-([0-9A-Za-z]{2,12})-([0-9A-Za-z]{2,12})(?![\w-])")
# Three shapes define a record: a table row whose first cell is the id (a decisions log), a heading that
# ends in one (a session entry), and a list item that opens with one (a roadmap whose items are bullets —
# 0.0.32: without this shape every such item read as a citation of an id defined nowhere, which is what
# the new undefined-citation warning measured, 95 of them in this home alone).
RECORD_DEFINITION = re.compile(r"^\s*\|\s*([dis]-[0-9a-f]{6}-[0-9a-f]{3,6})\s*\|"
                              r"|^#{1,6}\s.*·\s*([dis]-[0-9a-f]{6}-[0-9a-f]{3,6})\b"
                              r"|^\s*[-*]\s+\**`([dis]-[0-9a-f]{6}-[0-9a-f]{3,6})`\**\s*·")


RETIRED_DECISIONS = "archive/decisions-retired.md"


def retired_decisions(log: Path) -> Path | None:
    """The archive of decisions retired from `log` (`archive/decisions-retired.md` beside it), if it exists.

    `d-5ed7e8-cc81a0`: a row that leaves a decisions log keeps one line there, so every citation of it still
    resolves; the archive is read whenever its log is, by `ids`, `decisions` and `close`."""
    path = log.parent / RETIRED_DECISIONS
    return path if log.name == "decisions.md" and path.is_file() else None


def retired_decision_ids(log: Path) -> dict[str, str]:
    """{id: where} for every row of `log`'s retired archive, or {} when it keeps none."""
    archive = retired_decisions(log)
    if archive is None:
        return {}
    found = {}
    for number, line in enumerate(archive.read_text(encoding="utf-8", errors="replace").split("\n"), 1):
        definition = RECORD_DEFINITION.match(line)
        if definition and definition.group(1) and definition.group(1).startswith("d-"):
            found.setdefault(definition.group(1), f"{archive}:{number}")
    return found


def record_id_check(files: list[Path], carrier: str | None) -> tuple[list[str], list[str], dict[str, int]]:
    """The record ids of some files: what is wrong with them, what is suspect, and how many there are.

    An id is minted once and frozen, so an audit checks its form, its prefix and its uniqueness, never
    its hash against the text (`record_id`). Uniqueness is across every file given: the same record
    written down twice is two records that will be cited as one.

    The prefix is only a warning. A record this carrier writes carries this carrier's id, but the tool
    cannot tell this carrier's own records from a file that keeps another carrier's, so a definition
    under another prefix is named, with its file, and left to the reader.

    Args:
        files: The documents to read.
        carrier: This carrier's id (`r-...`), or None when it has none: then no prefix is checked.

    A line carrying `ids-allow: <reason>` outside inline code is left to its reason, and the allowance is
    listed among the warnings so that none is silent: it is written for an append-only record that quotes
    an id-shaped placeholder, which policy forbids rewriting.

    A citation of **a decision** of this carrier's own prefix that is defined in none of the files read is a
    warning: a well-formed id written from memory passes every other check and the reader who follows it
    finds nothing. Only decisions, because only their records are never removed. Measured in this home
    before it was narrowed: over the records, 23 roadmap items and 2 session entries were cited and not
    defined — the items because the method removes a *Done* item one release after it ships, the entries
    because they are defined in the log; neither is a defect, and reporting them would have added 25 lines
    to every close. A dangling citation of a removed item is a separate question, not this one. A decisions log
    among the files brings its retired archive (`retired_decisions`), so a decision that left the log still
    resolves, and a live row reusing a retired id is a definition written twice.

    Returns:
        (errors: duplicates and malformed ids, warnings: another carrier's prefix, an undefined citation of
        this carrier's own prefix, and each allowance, counts).
    """
    errors: list[str] = []
    warnings: list[str] = []
    counts = {"ids": 0, "definitions": 0, "citations": 0, "legacy": 0}
    defined: dict[str, str] = {}
    cited: dict[str, str] = {}
    own = carrier.removeprefix("r-") if carrier else None
    given = {p.resolve() for p in files}
    archives = [a for a in dict.fromkeys(retired_decisions(p) for p in files) if a and a.resolve() not in given]
    for path in [*files, *archives]:
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
        for number, (line, prose) in enumerate(zip(lines, _prose(lines)), 1):
            if not prose:
                continue
            where = f"{path}:{number}"
            code = [m.span() for m in INLINE_CODE.finditer(line)]
            allow = next((m for m in IDS_ALLOW.finditer(line)
                          if not any(a <= m.start() < b for a, b in code)), None)
            reason = allow.group(1).strip() if allow else ""
            if allow and reason and not PLACEHOLDER_REASON.match(reason):
                # The allowance covers the whole line, so it can hide a second mistake made on it (found by
                # review before 0.0.32): say how many id-shaped tokens it excused, so the reader sees the count.
                covered = sum(1 for m in RECORD_ID_ATTEMPT.finditer(line)
                              if any(c.isdigit() for c in m.group(1) + m.group(2)))
                warnings.append(f"{where}: allowed (ids-allow): {reason}"
                                + (f" — it excuses {covered} id-shaped tokens on this line" if covered != 1 else ""))
                continue
            found_here = sorted([*RECORD_ID.finditer(line), *LEGACY_RECORD_ID.finditer(line)], key=lambda m: m.start())
            well_formed = {m.group(0) for m in found_here}
            for m in RECORD_ID_ATTEMPT.finditer(line):
                if m.group(0) not in well_formed and any(c.isdigit() for c in m.group(1) + m.group(2)):
                    errors.append(f"{where}: malformed record id {m.group(0)!r} (expected <d|i|s>-<6 hex>-<6 hex>)")
            definition = RECORD_DEFINITION.match(line)
            name = definition and (definition.group(1) or definition.group(2) or definition.group(3))
            if name and name not in well_formed:
                name = None  # a malformed id in a definition slot, reported above
            for index, occurrence in enumerate(found_here):
                found = occurrence.group(0)
                counts["ids"] += 1
                counts["legacy"] += bool(LEGACY_RECORD_ID.fullmatch(found))
                if found != name or index != [m.group(0) for m in found_here].index(name):
                    counts["citations"] += 1
                    cited.setdefault(found, where)
                    continue
                counts["definitions"] += 1
                if found in defined:
                    errors.append(f"{where}: {found} defined twice (first at {defined[found]})")
                else:
                    defined[found] = where
                if own and found.split("-")[1] != own:
                    warnings.append(f"{where}: {found} is defined here under r-{found.split('-')[1]}, "
                                    f"not this carrier's {carrier}; fine only if this file keeps another carrier's records")
    warnings += [f"{at}: the decision {found} is cited here and defined in none of the files read; "
                 "an id is minted, never written from memory (`bundle.py id`)"
                 for found, at in sorted(cited.items())
                 if found not in defined and own and found.startswith("d-") and found.split("-")[1] == own]
    # An item, unlike a decision, leaves the roadmap one release after it ships, so a missing row proves nothing
    # alone (23 of them, measured, were such removals): it is a defect only when no row of it was ever written.
    missing = {found: at for found, at in cited.items()
               if found not in defined and own and found.startswith("i-") and found.split("-")[1] == own}
    if missing:
        once = _rows_ever_defined(files, own)
        warnings += [f"{at}: the item {found} is cited here, and no row of the files read defines it now or ever did "
                     "(a removed item keeps its row in the history); an id is minted, never written from memory (`bundle.py id`)"
                     for found, at in sorted(missing.items()) if found not in once]
    return errors, warnings, counts


def _rows_ever_defined(files: list[Path], own: str) -> set[str]:
    """The ids of this carrier a row of `files` (or of an `archive/` beside one) defined in any commit of their
    repository: what a removed roadmap item left behind. Empty outside a repository, where nothing excuses a citation."""
    found: set[str] = set()
    roots: dict[Path, set[str]] = {}
    for path in files:
        try:
            top = Path(git(path.parent, "rev-parse", "--show-toplevel").strip()).resolve()
            here = path.resolve().relative_to(top)
        except Exception:  # noqa: BLE001 - not in a repository, or a file outside it (a machine's own log)
            continue
        roots.setdefault(top, set()).update({str(here), str(here.parent / "archive")})
    for top, paths in roots.items():
        try:
            patch = git(top, "log", "-p", "--format=", "-G", rf"i-{own}-[0-9a-f]{{6}}", "--", *sorted(paths))
        except Exception:  # noqa: BLE001 - no commit yet
            continue
        for line in str(patch).splitlines():
            if line.startswith("+") and (m := RECORD_DEFINITION.match(line[1:])):
                name = m.group(1) or m.group(2) or m.group(3)
                if name.startswith("i-"):
                    found.add(name)
    return found


# --- the decisions log ------------------------------------------------------------------------------
# Artifact 6 is a table a tool reads: `| Id | Status | Decision | Why | Enforced in |`. The Status cell is
# `<state> <date> · <decider>`, in fixed English keywords whatever language the log is written in, read by
# column position so a log keeps its own headings. The decider is a person's stable alias (`h1`), an agent's
# session (`agent s-...`) or `found` (read from the code); blank, on a migrated row, it counts as a person.
# Only a person accepts: an agent that would change a person's decision writes a `proposed` row. The table
# under *Looks deliberate, is not* is known debt, with columns of its own. Fenced blocks are examples.
# Ids of the first schemes (`D-001`, `d-abcdef-017`) stay valid as written, so they are rows too, and so is a
# legacy id a log split with a letter (`D-022b`): read as anything else, its row was skipped in silence (0.0.34).
_DECISION_ID = r"(?:d-[0-9a-f]{6}-[0-9a-f]{3,6}|D-\d{3,4}[a-z]?)"
DECISION_STATUS = re.compile(
    rf"^(?P<state>proposed|accepted|declined|deprecated|superseded by (?P<by>{_DECISION_ID}))"
    r"\s+(?P<recorded>recorded\s+)?(?P<date>\d{4}-\d{2}-\d{2})"
    rf"(?:\s*·\s*(?P<decider>h\d+|agent\s+s-[0-9a-f]{{6}}-[0-9a-f]{{3,6}}|found))?"
    r"(?:\s*·\s*decides:\s*(?P<decides>h\d+))?$")
SUPERSEDES = re.compile(rf"\bsupersedes\s+({_DECISION_ID})\b")
# Words by which a newer row replaces an older one without the `supersedes` the check reads both ways.
IMPLICIT_SUPERSEDES = re.compile(rf"\b(?:replaces|replaced|replacing|reverses|reversed|overrides|overridden|instead of|no longer|drops)\b[^|.;]{{0,40}}?"
                                 rf"`?(?P<id>{_DECISION_ID})", re.IGNORECASE)
DEBT_HEADING = "looks deliberate, is not"
DECISION_COLUMNS = ("Id", "Status", "Decision", "Why", "Enforced in")
TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
_PATHLIKE = re.compile(r"^[\w./-]*(/[\w.-]+|\w\.(?:py|pyi|md|mdc|json|jsonc|ya?ml|toml|ini|cfg|sh|bash|js|mjs|cjs|ts|tsx|jsx|rs|go|java|kt|swift|rb|php|cs|c|h|cc|cpp|hpp|sql|html|css|txt|lock|gradle|xml|ps1|bat))$")
# A dotted name with no such extension (`permissions.deny`, `Stores.start`) is a key or a symbol, not a file.


def table_cells(line: str, code_spans: bool = True) -> list[str]:
    """The cells of a markdown table row; a `|` escaped (`\\|`) is part of its cell.

    With `code_spans`, a `|` inside a code span is part of its cell too: a span opens with a run of backticks
    and closes with the next run of the same length (CommonMark), so ```` ``` ```` is one span holding a fence;
    a run never closed is literal text. Without it, only the escape protects a pipe (the tracking tables).
    A row's closing pipe opens no cell; without a closing pipe, the text after the last one is a cell (an empty
    one only without `code_spans`).
    """
    cells, cell, i = [], [], 0
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    closed = body.endswith("|") and not body.endswith("\\|")
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            cell.append("|")
            i += 2
            continue
        if ch == "`" and code_spans:
            run = len(body[i:]) - len(body[i:].lstrip("`"))
            close = re.compile(rf"(?<!`)`{{{run}}}(?!`)").search(body, i + run)
            end = close.end() if close else i + run
            cell.append(body[i:end])
            i = end
            continue
        if ch == "|":
            cells.append("".join(cell).strip())
            cell = []
        else:
            cell.append(ch)
        i += 1
    if not closed and ("".join(cell).strip() or not code_spans):
        cells.append("".join(cell).strip())
    return cells


@dataclass
class DecisionRow:
    """One row of a decisions log, its Status read (None where it does not parse)."""

    id: str
    where: str
    status: re.Match | None
    why: str
    enforced: str

    @property
    def state(self) -> str:
        return self.status.group("state").split()[0] if self.status else ""

    @property
    def decider(self) -> str:
        return (self.status.group("decider") or "") if self.status else ""

    def by_person(self) -> bool:
        """Decided by a person: an alias, or no decider written (a migrated row), so an agent may not override it."""
        return not self.decider or bool(re.fullmatch(r"h\d+", self.decider))


def _decision_tables(path: Path) -> list[tuple[bool, list[tuple[int, str]]]]:
    """Every table of a markdown file outside fences: (under the known-debt heading, its lines with numbers)."""
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    tables: list[tuple[bool, list[tuple[int, str]]]] = []
    current: list[tuple[int, str]] = []
    debt = False
    for number, (line, prose) in enumerate(zip(lines, _prose(lines)), 1):
        heading = HEADING.match(line) if prose else None
        if heading:
            debt = heading.group(2).strip("*_ ").lower().startswith(DEBT_HEADING)
        if prose and line.lstrip().startswith("|"):
            if not current:
                tables.append((debt, current))
            current.append((number, line))
        else:
            current = []
    return tables


def _git_files(root: Path) -> set[str] | None:
    try:
        listed = git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
    except (subprocess.CalledProcessError, OSError):
        return None
    return {p for p in listed.split("\0") if p}


def _repo_root(path: Path) -> Path:
    try:
        return Path(git(path.parent, "rev-parse", "--show-toplevel").strip())
    except (subprocess.CalledProcessError, OSError):
        return path.parent


def decision_check(files: list[Path], today: datetime.date | None = None) -> tuple[list[str], list[str], dict[str, int]]:
    """What is wrong with some decisions logs, what waits on a person, and how many rows there are.

    Fails on a Status that does not read as `<state> <date> · <decider>`, a row that is not five columns,
    a row written twice, a supersession not written both ways or naming a row the log does not hold, and an
    agent's acceptance that supersedes a row a person decided (or one with no decider). Warns on every
    proposed row, every reason marked `unconfirmed:`, and a backticked path in Enforced in that names no file:
    a name cited enforces nothing.

    Returns:
        (errors, warnings, counts: rows, proposed, unconfirmed, unconfirmed_agent, debt). `unconfirmed` counts
        live rows a person accepted whose reason no person gave; superseded and deprecated rows are skipped, and
        an agent's own rows are counted apart in `unconfirmed_agent`.
    """
    today = today or datetime.date.today()
    errors: list[str] = []
    warnings: list[str] = []
    counts = {"rows": 0, "proposed": 0, "unconfirmed": 0, "unconfirmed_agent": 0, "debt": 0,
              "awaiting_reversal": 0}
    for path in files:
        if not path.is_file():
            raise RefusedError(f"{path}: no such file; give the decisions log this repository keeps (its root file's map names it)")
        rows: dict[str, DecisionRow] = {}
        retired = retired_decision_ids(path)  # rows that left the log, one line each (`d-5ed7e8-cc81a0`)
        texts: dict[str, str] = {}  # each row's Decision and Why, read for words that replace an older row
        root = _repo_root(path)
        known = None
        for debt, table in _decision_tables(path):
            for number, line in table:
                cells = table_cells(line)
                if not cells or not re.fullmatch(_DECISION_ID, cells[0]):
                    continue
                where = f"{path}:{number}"
                if debt:
                    counts["debt"] += 1
                    continue
                if len(cells) != len(DECISION_COLUMNS):
                    errors.append(f"{where}: {cells[0]} has {len(cells)} columns; a decision row has five, "
                                  f"{' | '.join(DECISION_COLUMNS)} (a four-column log: `bundle.py decisions FILE --migrate`)")
                    continue
                if cells[0] in rows:
                    errors.append(f"{where}: {cells[0]} written twice (first at {rows[cells[0]].where})")
                    continue
                if cells[0] in retired:
                    errors.append(f"{where}: {cells[0]} is retired ({retired[cells[0]]}); an id is frozen and never "
                                  "reused: mint a new one (`bundle.py id d`)")
                status = DECISION_STATUS.match(re.sub(r"[`*]", "", cells[1]).strip())
                row = DecisionRow(cells[0], where, status, cells[3], cells[4])
                rows[row.id] = row
                texts[row.id] = cells[2] + " " + cells[3]
                counts["rows"] += 1
                if status is None:
                    errors.append(f"{where}: {row.id}: status {cells[1]!r} does not read as `<state> <date> · <decider>` "
                                  "(proposed, accepted, declined, deprecated or superseded by d-...; a date; h<n>, "
                                  "agent s-... or found)")
                    continue
                try:
                    decided = datetime.date.fromisoformat(status.group("date"))
                except ValueError:
                    errors.append(f"{where}: {row.id}: {status.group('date')} is not a date")
                    continue
                if status.group("decides") and row.state != "proposed":
                    errors.append(f"{where}: {row.id}: only a proposed row waits on someone (`decides:`)")
                if row.state == "proposed":
                    counts["proposed"] += 1
                    warnings.append(f"{where}: {row.id}: proposed since {decided} ({(today - decided).days} days); "
                                    f"only a person accepts it; waits on {status.group('decides') or 'a person'}")
                if (re.sub(r"^[\s*_`]+", "", row.why).lower().startswith("unconfirmed:")
                        and not row.state.startswith(("superseded", "deprecated"))):
                    # a superseded or deprecated reason is history: nobody will give it. An agent's own row can
                    # never be cleared either, its reason being an agent's by definition: counted apart
                    if (status.group("decider") or "").startswith("agent"):
                        counts["unconfirmed_agent"] += 1
                    else:
                        counts["unconfirmed"] += 1
                        warnings.append(f"{where}: {row.id}: why unconfirmed; a person confirms it or gives the reason")
                # A row an agent took *because it was reversible* offers the owner that reversal, and the
                # offer used to live only in the message that made it: four were found open with no marker
                # at all (2026-11-27). `reverse: <what undoing it takes>` in the Why makes the offer part
                # of the record, and it is counted until a person is the decider.
                if "reverse:" in row.why.lower() and (status.group("decider") or "").startswith("agent"):
                    counts["awaiting_reversal"] += 1
                # A superseded or deprecated row's enforcer is history, like its reason above: the row that
                # replaced it has often deleted the very file it names, and asking a reader to repair that
                # asks them to rewrite what used to be true. A live row is still checked, since one naming a
                # file that does not exist reads as rung 3 and behaves as rung 0.
                enforced = "" if row.state.startswith(("superseded", "deprecated")) else row.enforced
                for token in re.findall(r"`([^`\s]+)`", enforced):
                    if any(c in token for c in "*?[") or not _PATHLIKE.match(token):
                        continue
                    if (root / token).exists():
                        continue
                    known = _git_files(root) if known is None else known
                    if "/" not in token and known is not None and any(Path(p).name == token for p in known):
                        continue
                    warnings.append(f"{where}: {row.id}: Enforced in names `{token}`, which is no file here")
        for row in rows.values():
            if not row.status:
                continue
            by = row.status.group("by")
            if by:
                if by in retired and by not in rows:
                    pass  # its successor left the log too; the archive's line resolves it
                elif by not in rows:
                    errors.append(f"{row.where}: {row.id}: superseded by {by}, which this log does not hold")
                elif f"supersedes {row.id}" not in rows[by].why:
                    errors.append(f"{rows[by].where}: {by}: {row.id} says it is superseded by {by}, "
                                  f"but {by}'s Why does not say `supersedes {row.id}`")
            for old_id in SUPERSEDES.findall(row.why):
                old = rows.get(old_id)
                if old is None and (f"supersedes {old_id} (removed:" in row.why or old_id in retired):
                    continue  # pruned, its one line kept here (`d-5ed7e8-93ce92`) or in the archive (`d-5ed7e8-cc81a0`)
                if old is None:
                    errors.append(f"{row.where}: {row.id}: supersedes {old_id}, which this log does not hold")
                    continue
                if not old.status:
                    continue
                taken = row.state in ("accepted", "deprecated", "superseded")
                if taken and old.status.group("by") != row.id:
                    errors.append(f"{old.where}: {old_id}: {row.id} supersedes it, but its status does not say "
                                  f"`superseded by {row.id}`")
                if not taken and old.status.group("by") == row.id:
                    errors.append(f"{old.where}: {old_id}: superseded by {row.id}, which is only {row.state}")
                if row.state == "accepted" and row.decider.startswith("agent") and old.by_person():
                    errors.append(f"{row.where}: {row.id}: an agent accepted a change to {old_id}, which a person "
                                  f"decided; write it as proposed, for a person to accept")
        # Two live rows that disagree, neither saying so: a newer accepted row says in words that it replaces an
        # older accepted one (the review of 2026-12-08 found fourteen such rows still `accepted`). Warned, never
        # failed: the words are a sign, and the older row may still hold a clause the newer one leaves alone.
        order = list(rows)
        for row in rows.values():
            if row.state != "accepted":
                continue
            for found in IMPLICIT_SUPERSEDES.finditer(texts.get(row.id, "")):
                old = rows.get(found.group("id"))
                if old is None or old.state != "accepted" or order.index(old.id) >= order.index(row.id):
                    continue
                if f"superseded in part by {row.id}" in old.why or f"supersedes {old.id}" in row.why:
                    continue
                warnings.append(f"{old.where}: {old.id}: {row.id} may replace it (\"{found.group(0).strip()}\"), and "
                                f"both read accepted: mark it `superseded by {row.id}`, or `superseded in part by "
                                f"{row.id}: <the clause>` in its Why")
    return errors, warnings, counts


def _first_dates(path: Path) -> dict[str, str]:
    """The author date of the first commit that wrote each decision id into this log, following renames.

    The author date, because a history rewrite gives every commit a new committer date and keeps the author's."""
    try:
        log = git(path.parent, "log", "--reverse", "--follow", "--format=%x00%as", "-p", "-U0", "--", path.name)
    except (subprocess.CalledProcessError, OSError):
        return {}
    dates: dict[str, str] = {}
    date = ""
    for line in log.split("\n"):
        if line.startswith("\0"):
            date = line[1:].strip()
        elif line.startswith("+") and not line.startswith("+++"):
            for found in re.findall(_DECISION_ID, line):
                dates.setdefault(found, date)
    return dates


def migrate_decisions(path: Path, today: datetime.date | None = None) -> tuple[str, list[tuple[str, str]], list[str]]:
    """A four-column decisions log with the Status column added: each row `accepted recorded <date>`.

    The date is that of the first commit that wrote the row's id into the log (`recorded`, because a bulk
    conversion would otherwise date many rows to one day), or today for a row not yet committed; the decider
    is left blank, which counts as a person. A table already in five columns, and the known-debt table,
    are left as they are, so a second run changes nothing. Supersessions written in prose are not read:
    mapping them is the update session's reading.

    A four-column table under another header than the log's own — the commonest one among its tables of
    decisions — is left as it is and named: an open, half-decided section holds rows that are `proposed`,
    whatever its columns say, and only a person maps them.

    Returns:
        (the new text, [(id, date) for each row given a Status], [each table left as it is, with its line]).
    """
    if not path.is_file():
        raise RefusedError(f"{path}: no such file; give the decisions log this repository keeps (its root file's map names it)")
    today = today or datetime.date.today()
    lines = path.read_text(encoding="utf-8").split("\n")
    dates = None
    migrated: list[tuple[str, str]] = []
    left: list[str] = []
    candidates = []
    for debt, table in _decision_tables(path):
        rows = [(n, table_cells(line)) for n, line in table]
        ids = [c[0] for _, c in rows if c and re.fullmatch(_DECISION_ID, c[0])]
        if debt or not ids or len(rows) < 2 or not TABLE_SEPARATOR.match(table[1][1]):
            continue
        if any(len(c) != 4 for _, c in rows):
            continue
        candidates.append((table, rows))
    headers = Counter(tuple(c.lower() for c in rows[0][1]) for _, rows in candidates)
    own = headers.most_common(1)[0][0] if headers else None  # the commonest header; a tie goes to the first one
    for table, rows in candidates:
        if tuple(c.lower() for c in rows[0][1]) != own:
            left.append(f"line {table[0][0]}: | {' | '.join(rows[0][1])} | ({len(rows) - 2} rows)")
            continue
        dates = _first_dates(path) if dates is None else dates
        for index, (number, cells) in enumerate(rows):
            if index == 0:
                cells = [cells[0], "Status", *cells[1:]]
            elif index == 1:
                cells = [cells[0], "---", *cells[1:]]
            elif re.fullmatch(_DECISION_ID, cells[0]):
                date = dates.get(cells[0]) or today.isoformat()
                cells = [cells[0], f"accepted recorded {date}", *cells[1:]]
                migrated.append((cells[0], date))
            else:
                cells = [cells[0], "", *cells[1:]]
            lines[number - 1] = "| " + " | ".join(c.replace("|", "\\|") if "`" not in c else c for c in cells) + " |"
    return "\n".join(lines), migrated, left

# --- formats: frontmatter, carrier file, checksums, versions -----------------------------------------
# Every format here is an industry one, read by a documented subset so the tool stays standard library
# only: YAML frontmatter, TOML (`tomllib` reads it; a small writer writes the one file the tool owns),
# the `SHA256SUMS` file of GNU coreutils (`sha256sum -c` / `shasum -a 256 -c` verify it without this
# tool), Semantic Versioning 2.0.0 and Keep a Changelog 1.1.0.


class FrontmatterError(ValueError):
    """Frontmatter outside the YAML subset the tool reads: refused rather than guessed at."""


FRONT_KEY = re.compile(r"^([A-Za-z_][\w-]*):(?: +|$)")
# A plain (unquoted) scalar is kept only when every YAML parser reads it as this same string: no `: ` or
# trailing `:`, no tab or control character, no line separator, and not a word or number YAML types.
PLAIN_REFUSED = re.compile(r":\s|:$|[\t\x00-\x08\x0b-\x1f\x7f\x85\u2028\u2029]| #")
PLAIN_TYPED = re.compile(  # PyYAML's implicit resolvers (bool, int, float, null, timestamp, merge, value), and y/n
    r"(?i)y|n|yes|no|on|off|true|false|null|~|<<|="
    r"|[-+]?0b[0-1_]+|[-+]?0[0-7_]+|[-+]?(?:0|[1-9][0-9_]*)|[-+]?0x[0-9a-f_]+|[-+]?[1-9][0-9_]*(?::[0-5]?[0-9])+"
    r"|[-+]?(?:[0-9][0-9_]*)\.[0-9_]*(?:e[-+][0-9]+)?|\.[0-9_]+(?:e[-+][0-9]+)?|[-+]?[0-9][0-9_]*(?::[0-5]?[0-9])+\.[0-9_]*"
    r"|[-+]?\.inf|\.nan|[-+]?[0-9_]+(?:\.[0-9_]*)?(?:e[-+]?[0-9]+)?"
    r"|[0-9]{4}-[0-9]{2}-[0-9]{2}"
    r"|[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}(?:t|[ \t]+)[0-9]{1,2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]*)?(?:[ \t]*(?:z|[-+][0-9]{1,2}(?::[0-9]{2})?))?")
_DQ_ESCAPES = {"\\": "\\", '"': '"', "/": "/", "n": "\n", "t": "\t", "r": "\r", "0": "\0", " ": " "}


class _Scanner:
    """Reads YAML scalars and flow collections from one frontmatter block, position by position."""

    def __init__(self, text: str, where: str) -> None:
        self.text, self.at, self.where = text, 0, where

    def fail(self, message: str) -> FrontmatterError:
        line = self.text.count("\n", 0, self.at) + 1
        return FrontmatterError(f"{self.where}: frontmatter line {line}: {message}")

    def peek(self) -> str:
        return self.text[self.at] if self.at < len(self.text) else ""

    def skip_spaces(self, newlines: bool = False) -> None:
        while self.peek() in (" \t\n" if newlines else " \t") and self.peek():
            self.at += 1

    def quoted(self) -> str:
        quote = self.text[self.at]
        self.at += 1
        out: list[str] = []
        while True:
            if self.at >= len(self.text):
                raise self.fail("unterminated quoted string")
            ch = self.text[self.at]
            if ch == quote:
                if quote == "'" and self.text[self.at + 1 : self.at + 2] == "'":
                    out.append("'")
                    self.at += 2
                    continue
                self.at += 1
                return "".join(out)
            if ch == "\\" and quote == '"':
                code = self.text[self.at + 1 : self.at + 2]
                if code in _DQ_ESCAPES:
                    out.append(_DQ_ESCAPES[code])
                    self.at += 2
                elif code in ("u", "U", "x"):
                    width = {"u": 4, "U": 8, "x": 2}[code]
                    digits = self.text[self.at + 2 : self.at + 2 + width]
                    if not re.fullmatch(r"[0-9A-Fa-f]+", digits) or len(digits) != width:
                        raise self.fail(f"bad \\{code} escape")
                    out.append(chr(int(digits, 16)))
                    self.at += 2 + width
                else:
                    raise self.fail(f"unknown escape \\{code}")
                continue
            if ch == "\n":
                # A line break inside a quoted scalar folds: to a space, or to one newline per empty line.
                while out and out[-1] in " \t":
                    out.pop()
                breaks = 0
                while self.at < len(self.text) and self.text[self.at] in " \t\n":
                    breaks += self.text[self.at] == "\n"
                    self.at += 1
                out.append(" " if breaks == 1 else "\n" * (breaks - 1))
                continue
            out.append(ch)
            self.at += 1

    def plain(self, flow: bool) -> str | None:
        start = self.at
        stops = ",]}" if flow else ""
        while self.at < len(self.text):
            ch = self.text[self.at]
            if ch == "\n" or ch in stops or (ch == "#" and self.text[self.at - 1] in " \t"):
                break
            self.at += 1
        value = self.text[start : self.at].strip(" ")
        if value in ("", "~", "null"):
            return None
        # A plain decimal integer and true or false read alike in every YAML parser: a subagent's maxTurns and
        # omitClaudeMd need them (0.0.30). Everything else that YAML would type stays refused.
        if re.fullmatch(r"(?:0|[1-9][0-9]*)", value):
            return int(value)
        if value in ("true", "false"):
            return value == "true"
        if value[:1] in "&*!|>@`%-?:,=<[]{}#'\"" or PLAIN_REFUSED.search(value) or PLAIN_TYPED.fullmatch(value):
            raise self.fail(f"the plain scalar {value[:30]!r} is read differently by YAML parsers; quote it")
        return value

    def value(self, flow: bool = False) -> object:
        self.skip_spaces(newlines=flow)
        ch = self.peek()
        if ch in ('"', "'"):
            return self.quoted()
        if ch == "[":
            return self.sequence()
        if ch == "{":
            return self.mapping()
        return self.plain(flow)

    def sequence(self) -> list:
        self.at += 1
        items: list = []
        while True:
            self.skip_spaces(newlines=True)
            if self.peek() == "]":
                self.at += 1
                return items
            if self.peek() == ",":
                raise self.fail("an empty item in a flow sequence")
            items.append(self.value(flow=True))
            self.skip_spaces(newlines=True)
            if self.peek() == ",":
                self.at += 1
            elif self.peek() != "]":
                raise self.fail("expected `,` or `]` in a flow sequence")

    def mapping(self) -> dict:
        self.at += 1
        items: dict = {}
        while True:
            self.skip_spaces(newlines=True)
            if self.peek() == "}":
                self.at += 1
                return items
            key = re.match(r"[A-Za-z_][\w-]*", self.text[self.at :])
            if not key or self.text[self.at + key.end() : self.at + key.end() + 1] != ":":
                raise self.fail("expected `key:` in a flow mapping")
            self.at += key.end() + 1
            items[key.group(0)] = self.value(flow=True)
            self.skip_spaces(newlines=True)
            if self.peek() == ",":
                self.at += 1
            elif self.peek() != "}":
                raise self.fail("expected `,` or `}` in a flow mapping")

    def rest_of_line(self) -> None:
        self.skip_spaces()
        if self.peek() == "#":
            while self.peek() and self.peek() != "\n":
                self.at += 1
        if self.peek() not in ("\n", ""):
            raise self.fail(f"unexpected {self.text[self.at:self.at + 20]!r} after a value")
        if self.peek() == "\n":
            self.at += 1


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """(frontmatter block without its fences, body), or (None, text) when the file has none."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 3)
    if end == -1:
        return None, text
    return text[4 : end + 1], text[end + 5 :]


def parse_frontmatter(block: str, where: str = "frontmatter") -> dict:
    """Reads the YAML subset the bundle writes, and refuses the rest.

    Top-level `key: value` pairs, where a value is a double- or single-quoted scalar (folded across
    lines as YAML folds it), a plain scalar (a string; `null`, `~` and nothing are None), a flow
    sequence `[a, "b"]`, a flow mapping `{k: "v"}`, or, after an empty `key:`, a block sequence of
    `  - value` items. Comments and blank lines are skipped. Anchors, tags, block scalars and nested
    block collections are outside the subset and refused: a reader that guessed at them would read
    something else than the YAML parser a carrier's own tooling uses.
    """
    scan = _Scanner(block, where)
    data: dict = {}
    while scan.at < len(block):
        line_end = block.find("\n", scan.at)
        line = block[scan.at : line_end if line_end != -1 else len(block)]
        if not line.strip() or line.lstrip().startswith("#"):
            scan.at += len(line) + 1
            continue
        key = FRONT_KEY.match(line)
        if not key:
            raise scan.fail(f"expected a top-level `key:`, got {line[:40]!r}")
        if key.group(1) in data:
            raise scan.fail(f"`{key.group(1)}` is given twice")
        scan.at += key.end()
        scan.skip_spaces()
        if scan.peek() in ("\n", "#", ""):
            scan.rest_of_line()
            items = []
            indent = "  - " if block.startswith("  - ", scan.at) else "- "
            while block.startswith(indent, scan.at):
                scan.at += len(indent)
                items.append(scan.value())
                scan.rest_of_line()
            if block.startswith(("  -", "- ", "    -"), scan.at):
                raise scan.fail("a block sequence item at another indentation")
            data[key.group(1)] = items if items else None
            continue
        data[key.group(1)] = scan.value()
        scan.rest_of_line()
    return data


def read_frontmatter(text: str, where: str = "frontmatter") -> tuple[dict, str]:
    """(fields, body) of a document; ({}, text) when it has no frontmatter."""
    block, body_text = split_frontmatter(text)
    return ({} if block is None else parse_frontmatter(block, where)), body_text


def _yaml_str(value: str) -> str:
    out = ['"']
    for ch in value:
        if ch in '"\\':
            out.append("\\" + ch)
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\t":
            out.append("\\t")
        elif ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F or ch in "\u2028\u2029" or unicodedata.category(ch) in ("Cf", "Cs"):
            # Control characters, the C1 range (NEL among them), line separators and format characters are
            # escaped: YAML refuses some raw and folds others, so they would not read back as written.
            out.append(f"\\u{ord(ch):04x}" if ord(ch) <= 0xFFFF else f"\\U{ord(ch):08x}")
        else:
            out.append(ch)
    return "".join(out) + '"'


def _yaml_flow(value: object) -> str:
    if isinstance(value, str):
        return _yaml_str(value)
    if isinstance(value, list):
        return "[" + ", ".join(_yaml_flow(v) for v in value) + "]"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{k}: {_yaml_flow(v)}" for k, v in value.items()) + "}"
    raise FrontmatterError(f"cannot write {type(value).__name__} in the frontmatter subset")


def _plain_safe(value: str) -> bool:
    """Whether a string reads back as itself unquoted, by this reader and by every YAML parser."""
    return bool(value) and value == value.strip() and value.isprintable() and not (
        value[:1] in "&*!|>@`%-?:,=<[]{}#'\"" or PLAIN_REFUSED.search(value) or PLAIN_TYPED.fullmatch(value))


def dump_frontmatter(data: dict, comment: str | None = None, plain: bool = False) -> str:
    """The frontmatter block for `data`, fences included, every string double-quoted.

    With `plain`, a top-level string that reads back as itself unquoted is written unquoted: what a
    person reads in a proposal's header is its value, not YAML's quoting of it.

    A list of mappings is written as a block sequence, one flow mapping per line; any other list as a
    flow sequence. Keys keep the order they have in `data`, and None values are left out.
    """
    lines = ["---"] + ([f"# {comment}"] if comment else [])
    for key, value in data.items():
        if value is None:
            continue
        if isinstance(value, list) and value and all(isinstance(v, dict) for v in value):
            lines.append(f"{key}:")
            lines += [f"  - {_yaml_flow(v)}" for v in value]
        elif plain and isinstance(value, str) and _plain_safe(value):
            lines.append(f"{key}: {value}")
        else:
            lines.append(f"{key}: {_yaml_flow(value)}")
    return "\n".join(lines + ["---"]) + "\n"


# The carrier file: the one file of `.agents/` that belongs to the carrier and not to the bundle. It is
# never listed in `SHA256SUMS`, a release never writes it, and it holds everything that used to be the
# "repository's own fields" of several headers. TOML, read by `tomllib`.
CARRIER_FILE = "carrier.toml"
CARRIER_TABLES = ("skills", "red_check", "delegates", "language", "hooks")  # language: `documentation`, its documentation's tongue; skills: a role of the skill catalogue to the name installed here
# (method/skills/README.md); red_check: what `bundle.py red-check` reads as code, as tests, and runs them with
CARRIER_KEYS = ("carrier", "adopted", "upstream", "log", "skills", "surfaces", "harvested_through", "harvested_gaps",
               "adapted", "declined", "visibility", "private_folder", "own_terms", "lineage", "activated", "red_check",
               "delegates", "thin",
               "language", "hooks", "log_store")
VISIBILITIES = ("public", "private")
# A thin carrier (`d-5ed7e8-6a42f6`, 0.0.41): `thin = "yes"` in its carrier file. The knowledge, the method and the
# skills reach it through the plugin; it holds only what its gate needs without one: the version (README.md), the
# release's checksums, the tool, and the proposal ledger it prunes from.
THIN_FILES = ("README.md", "SHA256SUMS", "tools/bundle.py", "proposals/README.md", "proposals/RECEIVED.md",
              "incoming/README.md")


PLUGIN_ID = "ag-core@agent-guides"  # the core plugin as the host registers it: name @ marketplace


def release_tree(tree: Path, needs: str = "knowledge/INDEX.md") -> Path:
    """The tree that holds `needs`: `tree` itself, or else the installed core plugin's copy of the release.

    A thin carrier (`d-5ed7e8-6a42f6`) keeps the tool and not the knowledge, so a command reading the knowledge
    finds it in the plugin the host installed, listed in `plugins/installed_plugins.json` under the host's
    configuration folder (`$CLAUDE_CONFIG_DIR`, else `~/.claude`). The version the carrier holds wins over a newer
    one, so a carrier reads the release it adopted. With no plugin, `tree` comes back as it is.
    """
    if (tree / needs).is_file():
        return tree
    registry = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "plugins/installed_plugins.json"
    try:
        entries = json.loads(registry.read_text(encoding="utf-8")).get("plugins", {}).get(PLUGIN_ID, [])
    except (OSError, ValueError, AttributeError):
        return tree
    found = [(str(e.get("version", "")), Path(e["installPath"]) / "bundle") for e in entries
             if isinstance(e, dict) and e.get("installPath") and (Path(e["installPath"]) / "bundle" / needs).is_file()]
    if not found:
        return tree
    held = bundle_version(tree) if (tree / "README.md").is_file() else None
    same = [path for version, path in found if version == held]
    if same:
        return same[0]

    def key(version: str) -> tuple[int, ...]:
        return tuple(int(n) for n in version.split(".")) if SEMVER.match(version) else (-1,)

    return max(found, key=lambda pair: key(pair[0]))[1]


def is_thin(tree: Path) -> bool:
    """Whether the carrier declares the thin layout. A carrier file that does not read is not thin: `verify`
    reports the file itself."""
    try:
        return str((read_carrier(tree) or {}).get("thin", "")).strip().lower() == "yes"
    except RefusedError:
        return False
# A span, and after a colon the sources it did not read (`2026-10-15..2026-11-24: transcripts`, 0.0.34).
HARVEST_SPAN = re.compile(r"^(?P<span>\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})(?::\s*(?P<unread>\S.*))?$")


def _toml_str(value: str) -> str:
    out = ['"']
    for ch in value:
        if ch in '"\\':
            out.append("\\" + ch)
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\t":
            out.append("\\t")
        elif ord(ch) < 0x20 or ord(ch) == 0x7F or unicodedata.category(ch) == "Cf":
            out.append(f"\\u{ord(ch):04x}")
        else:
            out.append(ch)
    return "".join(out) + '"'


def _strings(value: object) -> bool:
    """A string, or a list of strings: what a carrier file's table may hold."""
    return isinstance(value, str) or (isinstance(value, list) and all(isinstance(i, str) for i in value))


# The keys of a carrier file's tables that hold a count, read as a plain TOML integer as well as a quoted one
# (`p-f7ea35d0ad`): `at_once = 3` is how a count is naturally written, and refusing it refused the whole file, so the
# delegate ceiling read 0 and the launch-time check did nothing. A count is a whole number, zero or more.
CARRIER_COUNTS = {("delegates", "at_once")}


def _table_value(table: str, key: str, value: object) -> bool:
    """What a carrier file's table may hold under `key`: strings, lists of strings, or a count where one is declared."""
    if (table, key) in CARRIER_COUNTS and isinstance(value, int) and not isinstance(value, bool):
        return value >= 0
    return _strings(value)


def dump_carrier(data: dict) -> str:
    """The carrier file's TOML: known keys first in their order, strings and arrays of strings only."""
    lines = ["# This repository's own fields. Carrier-owned: never listed in SHA256SUMS, never written by a release."]
    tables = {k: v for k, v in data.items() if k in CARRIER_TABLES and isinstance(v, dict)}
    for key in [*[k for k in CARRIER_KEYS if k in data], *sorted(k for k in data if k not in CARRIER_KEYS)]:
        value = data[key]
        if key in tables:
            continue
        if isinstance(value, str):
            lines.append(f"{key} = {_toml_str(value)}")
        elif isinstance(value, list) and all(isinstance(v, str) for v in value):
            lines.append(f"{key} = []" if not value else f"{key} = [\n" + "".join(f"  {_toml_str(v)},\n" for v in value) + "]")
        else:
            raise RefusedError(f"{CARRIER_FILE}: `{key}` must be a string or a list of strings")
    for key, table in tables.items():  # TOML tables come after every top-level key
        if not all(isinstance(k, str) and _table_value(key, k, v) for k, v in table.items()):
            raise RefusedError(f"{CARRIER_FILE}: `[{key}]` maps names to strings or lists of strings")
        lines += ["", f"[{key}]", *[f"{k} = {_toml_str(v)}" if isinstance(v, str) else f"{k} = {v}" if isinstance(v, int)
                                    else f"{k} = [" + ", ".join(_toml_str(i) for i in v) + "]" for k, v in table.items()]]
    return "\n".join(lines) + "\n"


def read_carrier(tree: Path) -> dict | None:
    """The carrier file of a bundle, or None when there is none."""
    path = tree / CARRIER_FILE
    if not path.is_file():
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        raise RefusedError(f"{path}: not valid TOML ({error})") from error
    bad = [k for k, v in data.items() if not (isinstance(v, str) or (isinstance(v, list) and all(isinstance(i, str) for i in v))
                                              or (k in CARRIER_TABLES and isinstance(v, dict)
                                                  and all(_table_value(k, n, i) for n, i in v.items())))]
    if bad:
        counts = ", ".join(f"[{t}] {n}" for t, n in sorted(CARRIER_COUNTS))
        raise RefusedError(f"{path}: {', '.join(bad)} must be strings or lists of strings (a count, {counts}, may be "
                           "a whole number: `at_once = 3`)")
    return data


def write_carrier(tree: Path, data: dict) -> None:
    (tree / CARRIER_FILE).write_text(dump_carrier(data), encoding="utf-8")


# What belongs to the carrier and not to the bundle: its carrier file, its proposals, whatever is offered
# in `incoming/`, and evaluation reports. None of it is in `SHA256SUMS`, and a release neither writes it
# nor removes it. The two READMEs and the list of proposals received are the release's.
CHECKSUMS = "SHA256SUMS"
PROPOSALS = "proposals"
RECEIVED = "proposals/RECEIVED.md"
PROPOSAL_MARK = ("bundle-proposal: a change this repository offers to the agent-guides bundle. Only the home "
                 "repository integrates it; nothing here is guidance.")
PROPOSAL_NAME = re.compile(r"^p-[0-9a-f]{10}$")
PROPOSAL_KINDS = {"knowledge": "K", "method": "M", "experiment": ""}
PROPOSAL_ACTIONS = ("new", "extends", "overlaps")
EXPERIMENT_VERDICTS = ("confirms", "moves the boundary", "falsifies")
PROPOSAL_KEYS = ("proposal", "bundle", "carrier", "base", "digest", "kind", "action", "target", "topic", "lacks",
                 "verdict", "where", "seen")
# A slug: what `target` and the optional `topic` must be.
PROPOSAL_SLUG = re.compile(r"[a-z0-9][\w.-]*")
RECEIVED_HEADER = "| Proposal | Received at | Verdict |"
# The outbox of 0.0.22 and 0.0.23: two tables, one row per learning. Read only to convert it into proposals.
OUTBOX = ("tracking/candidates.md", "tracking/experiments.md")
OUTBOX_COLUMNS = {
    "tracking/candidates.md": "| Candidate | Kind | Lacks | Evidence | First seen |",
    "tracking/experiments.md": "| Date | Note | Where | What was run | Result | Verdict |",
}


def is_carrier_owned(rel: str) -> bool:
    parts = rel.split("/")
    return (
        rel == CARRIER_FILE
        or parts[0] == "tracking"
        or (parts[0] == PROPOSALS and rel not in (f"{PROPOSALS}/README.md", RECEIVED))
        or (parts[0] == "incoming" and rel != "incoming/README.md")
        or (len(parts) == 1 and parts[0].startswith("evaluation-"))
    )


def split_row(line: str) -> list[str]:
    """The cells of one tracking-table row: only `\\|` is a pipe inside a cell (`table_cells` without code spans)."""
    return table_cells(line, code_spans=False)


def read_table(path: Path, header: str, prefix: bool = False) -> list[list[str]]:
    """The rows of the first table in `path` whose header row is (or, with `prefix`, starts with) `header`."""
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").split("\n")
    for i, line in enumerate(lines):
        if line == header or (prefix and line.startswith(header)):
            rows = []
            for row in lines[i + 2 :]:
                if not row.startswith("|"):
                    break
                rows.append(split_row(row))
            return rows
    return []


# --- proposals -------------------------------------------------------------------------------------
# One file per learning, `proposals/p-<hex10>.md`, written by the carrier's harvest with `propose` and
# never edited after: the pattern of news fragments (towncrier) and changesets. Its header says where it
# comes from and what it was written against, as `git format-patch --base` does for a patch: the carrier,
# the release it held (`base`) and that release's `SHA256SUMS` digest. Only the home integrates it; the
# release lists what the home received (`proposals/RECEIVED.md`), and the carrier removes those itself
# (`proposals --prune`). Nothing the home runs deletes a carrier's proposal.


@dataclass
class Proposal:
    kind: str
    target: str
    claim: str
    evidence: str
    seen: str
    action: str = "new"
    lacks: str = "nothing"
    verdict: str = ""
    where: str = ""
    carrier: str = ""
    base: str = ""
    digest: str = ""
    id: str = ""
    topic: str = ""  # optional (0.0.37, d-5ed7e8-9f14d5): which part of the target, so the intake groups by both

    @property
    def evidence_heading(self) -> str:
        return "Result" if self.kind == "experiment" else "Evidence"


def proposal_id(p: Proposal) -> str:
    """`p-` and ten hex of everything the proposal says, whitespace collapsed: its carrier, kind, action,
    target, date, what it lacks, a run's verdict and place, the claim and the evidence.

    The id seals the content: a proposal edited after it was written no longer matches its id, and
    `verify` names it. Two proposals differ in id whenever they differ in anything they say, and the id
    says nothing of the carrier to anyone who lacks the text. `base` and `digest` are left out: they say
    what it was written against, and a conversion made later must give a row the id a gather gave it.
    `topic` is sealed only when it is set, so a proposal written before the field keeps its id.
    """
    parts = [p.carrier, p.kind, p.action, p.target, *([p.topic] if p.topic else []), p.seen, p.lacks, p.verdict, p.where, p.claim, p.evidence]
    content = "\n".join(" ".join(part.split()) for part in parts)
    return "p-" + hashlib.sha256(content.encode()).hexdigest()[:10]


def release_digest(tree: Path) -> str:
    """Twelve hex of the release's `SHA256SUMS`: which files, byte for byte, a proposal was written against."""
    path = tree / CHECKSUMS
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12] if path.is_file() else ""


def render_proposal(p: Proposal) -> str:
    fields = {"proposal": p.id, "bundle": "agent-guides", "carrier": p.carrier, "base": p.base, "digest": p.digest,
              "kind": p.kind, "target": p.target, "seen": p.seen}
    if p.topic:
        fields["topic"] = p.topic
    if p.kind == "experiment":
        fields.update({"verdict": p.verdict, "where": p.where})
    else:
        fields.update({"action": p.action, "lacks": p.lacks})
    ordered = {k: fields[k] for k in PROPOSAL_KEYS if k in fields}
    # The body opens with its own title (0.0.32, d-5ed7e8-4d9d08): a carrier whose audit asks every document for
    # one top-level heading went red on freshly generated proposals, in two carriers independently, and the file
    # cannot be corrected there because its name is a hash of its content. A proposal written by an older release
    # has no title, and `parse_proposal` reads both.
    return (dump_frontmatter(ordered, comment=PROPOSAL_MARK, plain=True) + "\n" + f"# Proposal: {p.target}\n\n"
            + p.claim.strip() + "\n\n" + f"## {p.evidence_heading}\n\n" + p.evidence.strip() + "\n")


def parse_proposal(text: str, where: str) -> tuple[Proposal | None, list[str]]:
    """A proposal file read back, and every way it falls short of what the home can take in.

    A run's verdict is read as written (a row converted from an old outbox keeps its own words);
    `write_proposal` holds a new one to the three verdicts.
    """
    if not text.startswith(f"---\n# {PROPOSAL_MARK}\n"):
        return None, [f"{where}: does not open with the proposal mark (`# bundle-proposal: ...`); write it with `bundle.py propose`"]
    try:
        meta, body = read_frontmatter(text, where)
    except FrontmatterError as error:
        return None, [str(error)]
    problems = [f"{where}: unknown field `{k}`" for k in meta if k not in PROPOSAL_KEYS]
    values = {k: meta.get(k) for k in PROPOSAL_KEYS}
    problems += [f"{where}: `{k}` must be one line of text" for k, v in values.items() if v is not None
                 and (not isinstance(v, str) or "\n" in v)]
    if problems:
        return None, problems
    kind = values["kind"] or ""
    heading = "Result" if kind == "experiment" else "Evidence"
    claim, _, rest = body.partition(f"\n## {heading}\n")
    first, sep, after = claim.strip().partition("\n")
    if first.strip() == f"# Proposal: {values['target'] or ''}":  # the title written since 0.0.32; older ones have none
        claim = after if sep else ""
    p = Proposal(kind=kind, target=values["target"] or "", claim=claim.strip(), evidence=rest.strip(),
                 seen=values["seen"] or "", action=values["action"] or "", lacks=values["lacks"] or "",
                 verdict=values["verdict"] or "", where=values["where"] or "", carrier=values["carrier"] or "",
                 base=values["base"] or "", digest=values["digest"] or "", id=values["proposal"] or "",
                 topic=values["topic"] or "")
    if not PROPOSAL_NAME.match(p.id):
        problems.append(f"{where}: `proposal` is not `p-` and ten hex")
    if values["bundle"] != "agent-guides":
        problems.append(f"{where}: `bundle` is not agent-guides")
    if not CARRIER_ID.match(p.carrier):
        problems.append(f"{where}: `carrier` is not `r-` and six hex")
    if kind not in PROPOSAL_KINDS:
        problems.append(f"{where}: `kind` is not one of {', '.join(PROPOSAL_KINDS)}")
    if not PROPOSAL_SLUG.fullmatch(p.target):
        problems.append(f"{where}: `target` is not a slug (the note, candidate or method file it concerns)")
    if p.topic and not PROPOSAL_SLUG.fullmatch(p.topic):
        problems.append(f"{where}: `topic` is not a slug (which part of the target it concerns)")
    if not (re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.seen) or p.seen == UNKNOWN_DATE):
        problems.append(f"{where}: `seen` is not a date, YYYY-MM-DD")
    if not p.claim:
        problems.append(f"{where}: no claim before `## {heading}`")
    if not p.evidence:
        problems.append(f"{where}: nothing under `## {heading}`")
    if kind == "experiment":
        if not p.verdict:
            problems.append(f"{where}: `verdict` is empty; one of {', '.join(EXPERIMENT_VERDICTS)}")
        if not p.where:
            problems.append(f"{where}: `where` is empty; name the repository by its mechanism, never by name")
    elif kind in PROPOSAL_KINDS:
        if p.action not in PROPOSAL_ACTIONS:
            problems.append(f"{where}: `action` is not one of {', '.join(PROPOSAL_ACTIONS)}")
        if not p.lacks:
            problems.append(f"{where}: `lacks` is empty; write `nothing`, what admission still needs, or `refused: <reason>`")
    if PROPOSAL_NAME.match(p.id) and p.id != proposal_id(p):
        problems.append(f"{where}: edited after it was written (its id no longer matches what it says); a proposal is "
                        "never edited: restore it from history, or delete it and propose again")
    return p, problems


def _proposal_files(tree: Path) -> list[Path]:
    """Every file of the carrier's in `proposals/`, at any depth; hidden ones are `stray_problems`'s to name."""
    folder = tree / PROPOSALS
    if not folder.is_dir():
        return []
    return sorted((p for p in folder.rglob("*") if p.is_file() and not _hidden(p.relative_to(tree).as_posix())
                   and not _finder_metadata(p) and is_carrier_owned(p.relative_to(tree).as_posix())),
                  key=lambda p: p.as_posix().encode())


def proposals_of(tree: Path) -> tuple[list[Proposal], list[str]]:
    """The carrier's proposals that read whole, and a problem for every file that does not."""
    found, problems = [], []
    for path in _proposal_files(tree):
        rel = path.relative_to(tree).as_posix()
        if not (path.parent == tree / PROPOSALS and path.suffix == ".md" and PROPOSAL_NAME.match(path.stem)):
            problems.append(f"{rel}: not a proposal file (`p-` and ten hex, `.md`); write proposals with `bundle.py propose`")
            continue
        p, issues = parse_proposal(path.read_text(encoding="utf-8", errors="replace"), rel)
        if p is not None and p.id != path.stem:
            issues.append(f"{rel}: its `proposal` field is {p.id}, not its file name")
        problems += issues
        if p is not None and not issues:
            found.append(p)
    return found, problems


def proposal_problems(tree: Path) -> list[str]:
    """Every proposal that is malformed or written under another carrier's id; and an outbox left from 0.0.23."""
    found, problems = proposals_of(tree)
    try:
        own = (read_carrier(tree) or {}).get(CARRIER_FIELD)
    except RefusedError:
        own = None
    problems += [f"{PROPOSALS}/{p.id}.md: written under carrier {p.carrier}, not this repository's {own}"
                 for p in found if own and p.carrier != own]
    problems += [f"{rel}: the outbox of 0.0.22 and 0.0.23; convert its rows with `bundle.py proposals --from-outbox`"
                 for rel in OUTBOX if (tree / rel).is_file()]
    return problems


def received(tree: Path) -> dict[str, str]:
    """{proposal id: the home's verdict} from the release's `proposals/RECEIVED.md`."""
    return {row[0].strip("`"): row[2] for row in read_table(tree / RECEIVED, RECEIVED_HEADER)
            if len(row) >= 3 and PROPOSAL_NAME.match(row[0].strip("`"))}


def write_proposal(tree: Path, p: Proposal) -> Path:
    """Writes one proposal under this carrier's id and release; refused when it would not read back whole."""
    carrier = read_carrier(tree) or {}
    if not CARRIER_ID.match(str(carrier.get(CARRIER_FIELD, ""))):
        raise RefusedError(f"{tree / CARRIER_FILE}: no carrier id; mint one with `bundle.py carrier-id --mint`")
    p.carrier = carrier[CARRIER_FIELD]
    p.base = p.base or (bundle_version(tree) or "")
    p.digest = p.digest or release_digest(tree)
    p.seen = p.seen or datetime.date.today().isoformat()
    if p.kind == "experiment" and not p.verdict.startswith(EXPERIMENT_VERDICTS):
        raise RefusedError(f"`verdict` must start with one of {', '.join(EXPERIMENT_VERDICTS)}")
    p.id = proposal_id(p)
    path = tree / PROPOSALS / f"{p.id}.md"
    if path.exists():
        raise RefusedError(f"{path}: this learning is already proposed; a proposal is never rewritten")
    text = render_proposal(p)
    _, problems = parse_proposal(text, f"{PROPOSALS}/{p.id}.md")
    if problems:
        raise RefusedError("; ".join(problems))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def prune_proposals(tree: Path) -> list[tuple[str, str]]:
    """Removes the proposals the release says the home received; (id, verdict) for each one removed.

    Only a proposal that still says what its id seals: one edited since, whatever its name, is kept for
    `verify` to name, since what it says now is not what the home received.
    """
    heard = received(tree)
    gone = []
    for path in _proposal_files(tree):
        if path.stem not in heard:
            continue
        p, problems = parse_proposal(path.read_text(encoding="utf-8", errors="replace"), path.name)
        if p is not None and not problems and p.id == path.stem:
            path.unlink()
            gone.append((path.stem, heard[path.stem]))
    return gone


UNKNOWN_DATE = "unknown"  # only a row converted from an old outbox that gave no date; `propose` always writes one
CANDIDATE_CELL = re.compile(r"^(?:(extends|overlaps)\s+)?([a-z0-9][\w.-]*)\s*(?:—|--|-|:)\s+(.*)$", re.DOTALL | re.IGNORECASE)
TABLE_SEPARATOR = re.compile(r"^\|[\s:|-]+\|?$")
# The two tables' text as every release that had them wrote it; anything else in the files is the carrier's.
OUTBOX_INTRO = {
    "tracking/candidates.md": (
        "# Candidates this repository offers\n\n"
        "What this repository's harvest learned since the last release, in the form admission needs "
        "(`../knowledge/README.md`, *What a candidate carries*). The home repository reads these rows at "
        "the next release and empties the table; nothing here is followed as guidance.\n"),
    "tracking/experiments.md": (
        "# Experiments run in this repository\n\n"
        "Each experiment this repository ran against a note since the last release, with its verdict. "
        "The queue of experiments waiting to be run is `../knowledge/OPEN.md`.\n"),
}


def _slug_from(text: str) -> str:
    words = re.findall(r"[a-z0-9]+", re.sub(r"[`*]", "", text).lower())
    return "-".join(words[:6]) or "unnamed"


def _note(p: Proposal, text: str) -> None:
    p.evidence = f"{p.evidence} ({text})".strip()


def row_proposal(rel: str, row: list[str], carrier: str, base: str = "", digest: str = "") -> Proposal:
    """One row of the outbox of 0.0.22 and 0.0.23 as the proposal it would have been; nothing dropped.

    Always a proposal that reads whole: a cell that does not fit its field keeps its words in the
    evidence, a missing value is said to be missing, and extra cells (a pipe the row did not escape)
    are joined back into the cell they split.
    """
    if rel == "tracking/experiments.md":
        cells = (row + [""] * 6)[:6] if len(row) <= 6 else [*row[:4], " | ".join(row[4:-1]), row[-1]]
        date, note, where, run, result, verdict = cells
        target = re.sub(r"[`*]", "", note).strip()
        p = Proposal(kind="experiment", target=target if re.fullmatch(r"[a-z0-9][\w.-]*", target) else _slug_from(note or run),
                     claim=run or note or "(the row names no run)", evidence=result or "(the row gives no result)",
                     seen=date, verdict=verdict or "not given in the row", where=where or "not given in the row",
                     action="", lacks="")
        if p.target != target:
            _note(p, f"Note: {note or 'not given'}")
    else:
        cells = (row + [""] * 5)[:5] if len(row) <= 5 else [*row[:3], " | ".join(row[3:-1]), row[-1]]
        cell, kind, lacks, evidence, seen = cells
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"[`*]", "", cell)).strip()
        m = CANDIDATE_CELL.match(plain)
        action, target, claim = (m.group(1) or "new", m.group(2).lower(), m.group(3)) if m else ("new", _slug_from(plain), plain)
        mapped = {"K": "knowledge", "M": "method"}.get(kind.strip("* ").upper())
        p = Proposal(kind=mapped or "knowledge", target=target, claim=claim.strip() or plain or "(the row states no claim)",
                     evidence=evidence or "(the row gives no evidence)", seen=seen, action=action.lower(),
                     lacks=lacks or "not given in the row")
        if mapped is None:
            _note(p, f"Kind: {kind or 'not given'}")
    # A date cell with more than a date ("2026-01-01 or earlier") keeps its first date, and what it said goes
    # into the evidence, word for word; a cell with no date at all is `unknown`, never the day of the
    # conversion: a gather and a conversion made on different days must give the row one id.
    date = re.search(r"\d{4}-\d{2}-\d{2}", p.seen)
    if not date or p.seen.strip() != date.group(0):
        _note(p, f"{'Date' if p.kind == 'experiment' else 'First seen'}: {p.seen.strip() or 'not given'}")
        p.seen = date.group(0) if date else UNKNOWN_DATE
    # A claim line that reads as a heading would split the body where the evidence begins: it is escaped.
    p.claim = re.sub(r"(?m)^(\s*)#", r"\1\\#", p.claim)
    p.carrier, p.base, p.digest = carrier, base, digest
    p.id = proposal_id(p)
    return p


def _cells_of(line: str) -> list[str]:
    return [c.strip().lower() for c in split_row(line)]


def outbox_table(path: Path, rel: str) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """(raw line, cells) of every row of one old outbox table, and every line of the file that is neither
    the table nor the text the release wrote around it: what a conversion must not remove unread.

    The header is found by its cells, however the columns were aligned; rows run to the end of the file,
    across blank lines.
    """
    if not path.is_file():
        return [], []
    try:
        lines = path.read_text(encoding="utf-8").split("\n")
    except UnicodeDecodeError:
        return [], ["(the file is not UTF-8: save it as UTF-8 first, or its characters would be replaced)"]
    expected = _cells_of(OUTBOX_COLUMNS[rel])
    at = next((i for i, line in enumerate(lines) if line.lstrip().startswith("|")
               and _cells_of(line.strip())[: len(expected)] == expected), None)
    if at is None:
        return [], [line for line in lines if line.strip()]
    intro = set(OUTBOX_INTRO[rel].split("\n"))
    leftover = [line for line in lines[:at] if line.strip() and line not in intro]
    rows = []
    for line in lines[at + 1 :]:
        stripped = line.strip()
        if not stripped or TABLE_SEPARATOR.match(stripped):
            continue
        if stripped.startswith("|"):
            rows.append((stripped, split_row(stripped)))
        else:
            leftover.append(line)
    return rows, leftover


def outbox_rows(tree: Path) -> list[tuple[str, list[str]]]:
    """(file, cells) for every row of the outbox of 0.0.22 and 0.0.23 in a bundle."""
    return [(rel, cells) for rel in OUTBOX for _, cells in outbox_table(tree / rel, rel)[0]]


def convert_outbox(tree: Path, rows: list[tuple[str, list[str]]] | None = None, carrier: str | None = None,
                   base: str | None = None) -> list[str]:
    """The outbox of 0.0.22 and 0.0.23 into one proposal per row, then its two tables removed.

    Refused, with nothing written, when a table file holds anything that is neither a row nor the text
    the release wrote around it: that text would be removed unread. Every row becomes a file before
    either table goes; two rows that say the same thing are one proposal. `rows` narrows it to the rows a
    carrier added over its release (the layout before 0.0.22, whose tables also held the home's; the
    caller has checked the rest). Returns the ids written.
    """
    carrier = carrier or str((read_carrier(tree) or {}).get(CARRIER_FIELD, ""))
    if not CARRIER_ID.match(carrier):
        raise RefusedError(f"{tree}: no carrier id to write proposals under; mint one first")
    if rows is None:
        leftover = [f"{rel}: {line.strip()[:60]!r}" for rel in OUTBOX for line in outbox_table(tree / rel, rel)[1]]
        if leftover:
            raise RefusedError(f"{len(leftover)} lines of the old outbox are not rows of its tables, and would be removed "
                               f"unread; move them into a row or elsewhere first: {'; '.join(leftover[:3])}")
        rows = outbox_rows(tree)
    written = []
    for rel, row in rows:
        p = row_proposal(rel, row, carrier, base if base is not None else (bundle_version(tree) or ""), release_digest(tree))
        path = tree / PROPOSALS / f"{p.id}.md"
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(render_proposal(p), encoding="utf-8")
            written.append(p.id)
    for rel in OUTBOX:
        if (tree / rel).is_file():
            (tree / rel).unlink()
    if (tree / "tracking").is_dir() and not any((tree / "tracking").iterdir()):
        (tree / "tracking").rmdir()
    return written


def pack_proposals(tree: Path, out: Path) -> list[str]:
    """This carrier's proposals in one tar file, for a home that cannot open this repository."""
    found, problems = proposals_of(tree)
    if problems:
        raise RefusedError(f"fix the proposals first: {problems[0]}")
    with tarfile.open(out, "w") as archive:
        for p in found:
            data = (tree / PROPOSALS / f"{p.id}.md").read_bytes()
            info = tarfile.TarInfo(f"{PROPOSALS}/{p.id}.md")
            info.size, info.mtime, info.mode = len(data), 0, 0o644
            archive.addfile(info, io.BytesIO(data))
    return [p.id for p in found]


def shipped(tree: Path) -> list[str]:
    """Every file a release ships, relative to the bundle, in byte order: what `SHA256SUMS` lists.

    Dotfiles, caches, the carrier's own files and the checksum file itself are not shipped.
    """
    return sorted(
        (
            rel
            for p in tree.rglob("*")
            if (p.is_file() or p.is_symlink())
            and "__pycache__" not in p.parts
            and not _hidden(rel := p.relative_to(tree).as_posix())
            and not is_carrier_owned(rel)
            and rel != CHECKSUMS
        ),
        key=str.encode,
    )


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


CHECKSUM_LINE = re.compile(r"^([0-9a-f]{64}) [ *](.+)$")


def read_checksums(tree: Path) -> dict[str, str]:
    """{path: hex} from a tree's `SHA256SUMS`; a malformed line is refused."""
    listed: dict[str, str] = {}
    for number, line in enumerate((tree / CHECKSUMS).read_text(encoding="utf-8").splitlines(), 1):
        m = CHECKSUM_LINE.match(line)
        if not m:
            raise RefusedError(f"{CHECKSUMS}:{number}: not `<64 hex>  <path>`")
        path = m.group(2)
        if path in listed:
            raise RefusedError(f"{CHECKSUMS}:{number}: {path} is listed twice")
        if path.startswith("/") or ".." in path.split("/"):
            raise RefusedError(f"{CHECKSUMS}:{number}: {path} is outside the bundle")
        if posixpath.normpath(path) != path or _hidden(path) or "__pycache__" in path.split("/"):
            raise RefusedError(f"{CHECKSUMS}:{number}: {path} is not a shipped path in normal form")
        listed[path] = m.group(1)
    return listed


def checksum_problems(tree: Path, thin: bool = False) -> list[str]:
    """Every shipped file that is missing, changed, or not listed; `sha256sum -c` sees only the first two.

    With `thin`, a listed file outside `THIN_FILES` may be absent: the plugin carries it. One present is still
    held to its checksum.

    A file that differs only by CRLF line endings gets a hint: a checkout that rewrote them changed the
    bytes, which is exactly what a checksum is for.
    """
    if not (tree / CHECKSUMS).is_file():
        return [f"{CHECKSUMS}: missing, so nothing in this bundle can be verified"]
    try:
        listed = read_checksums(tree)
    except RefusedError as error:
        return [str(error)]
    problems = []
    for rel, digest in listed.items():
        path = tree / rel
        if not path.is_file():
            if not (thin and rel not in THIN_FILES):
                problems.append(f"{rel}: listed in {CHECKSUMS} and missing")
        elif sha256_file(path) != digest:
            data = path.read_bytes()
            hint = " (CRLF line endings: check out with eol=lf)" if b"\r\n" in data and hashlib.sha256(
                data.replace(b"\r\n", b"\n")).hexdigest() == digest else ""
            problems.append(f"{rel}: changed since the release{hint}; the release writes it, not this carrier")
    problems += [f"{rel}: not in {CHECKSUMS}; a file only a release may add" for rel in shipped(tree) if rel not in listed]
    return problems


SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$")


def semver_key(version: str) -> tuple:
    """A sort key with Semantic Versioning 2.0.0 precedence; build metadata is ignored.

    Raises:
        RefusedError: If the string is not a SemVer version.
    """
    m = SEMVER.match(version.removeprefix("v"))
    if not m:
        raise RefusedError(f"{version!r} is not a Semantic Versioning 2.0.0 version (MAJOR.MINOR.PATCH)")
    core = tuple(int(g) for g in m.groups()[:3])
    if m.group(4) is None:
        return (*core, 1, ())
    ids = tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in m.group(4).split("."))
    return (*core, 0, ids)


CHANGELOG = "CHANGELOG.md"
CHANGELOG_SECTION = re.compile(r"^## \[([^\]]+)\](?: - (\d{4}-\d{2}-\d{2}))?\s*$", re.MULTILINE)


def changelog_since(tree: Path, since: str) -> str:
    """The sections of the bundle's Keep a Changelog file for every version newer than `since`."""
    if not (tree / CHANGELOG).is_file():
        raise RefusedError(f"{tree / CHANGELOG}: no such file; is the release where you said?")
    text = (tree / CHANGELOG).read_text(encoding="utf-8")
    heads = list(CHANGELOG_SECTION.finditer(text))
    floor = semver_key(since)
    out = []
    for i, m in enumerate(heads):
        if m.group(1) == "Unreleased" or semver_key(m.group(1)) <= floor:
            continue
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        out.append(text[m.start() : end].rstrip() + "\n")
    return "\n".join(out)


def changelog_oldest(tree: Path) -> str | None:
    """The oldest released version the changelog still keeps a section for, or None when it keeps none."""
    path = tree / CHANGELOG
    if not path.is_file():
        return None
    kept = [m.group(1) for m in CHANGELOG_SECTION.finditer(path.read_text(encoding="utf-8")) if m.group(1) != "Unreleased"]
    return min(kept, key=semver_key) if kept else None


def bundle_version(tree: Path) -> str | None:
    """The version a bundle declares in its README frontmatter, or None (a legacy or broken README)."""
    readme = tree / "README.md"
    if not readme.is_file():
        return None
    try:
        data, _ = read_frontmatter(readme.read_text(encoding="utf-8"), str(readme))
    except FrontmatterError:
        return None
    version = data.get("version")
    return version if isinstance(version, str) and SEMVER.match(version) else None


def bundle_origin(tree: Path) -> tuple[str | None, str | None]:
    """(home, parent) a release declares in its README frontmatter: the id of the home that built it and the
    tag it follows. Either is None when absent or unreadable."""
    readme = tree / "README.md"
    if not readme.is_file():
        return None, None
    try:
        data, _ = read_frontmatter(readme.read_text(encoding="utf-8"), str(readme))
    except FrontmatterError:
        return None, None
    home, parent = data.get("home"), data.get("parent")
    return (home if isinstance(home, str) and CARRIER_ID.match(home) else None,
            parent if isinstance(parent, str) and parent else None)


def record_lineage(tree: Path, today: str | None = None) -> bool:
    """Appends `VERSION HOME DATE` to the `lineage` of the carrier file when the bundle holds a release not yet
    recorded there; returns whether it wrote. Idempotent per version and home. Writes nothing without a carrier
    file, a version or a home id."""
    version, (home, _) = bundle_version(tree), bundle_origin(tree)
    data = read_carrier(tree)
    if data is None or version is None or home is None:
        return False
    lineage = list(data.get("lineage") or [])
    if any(entry.startswith(f"{version} {home} ") for entry in lineage):
        return False
    entry = f'  {_toml_str(f"{version} {home} {today or datetime.date.today().isoformat()}")},\n'
    path = tree / CARRIER_FILE
    text = path.read_text(encoding="utf-8")
    opened = re.search(r"^lineage[ \t]*=[ \t]*\[", text, re.MULTILINE)
    if opened:
        last, i, in_string = opened.end() - 1, opened.end(), ""
        while i < len(text):
            ch = text[i]
            if in_string:
                last = i
                if ch == "\\" and in_string == '"':
                    i += 1
                    last = i
                elif ch == in_string:
                    in_string = ""
            elif ch in "\"'":
                in_string, last = ch, i
            elif ch == "#":
                i = text.find("\n", i)
                i = len(text) if i < 0 else i
                continue
            elif ch == "]":
                break
            elif not ch.isspace():
                last = i
            i += 1
        else:
            print(f"  ! {path}: the lineage array does not close; lineage not recorded", file=sys.stderr)
            return False
        comma = "" if text[last] in ",[" else ","
        updated = text[: last + 1] + comma + "\n" + entry.rstrip("\n") + text[last + 1 :]
    else:
        table = re.search(r"^\[", text, re.MULTILINE)
        cut = table.start() if table else len(text)
        lead = "" if not cut or text[cut - 1] == "\n" else "\n"
        updated = text[:cut] + lead + "lineage = [\n" + entry + "]\n" + ("\n" if table else "") + text[cut:]
    try:
        tomllib.loads(updated)
    except tomllib.TOMLDecodeError as error:
        print(f"  ! {path}: appending to lineage would leave invalid TOML ({error}); lineage not recorded", file=sys.stderr)
        return False
    text = updated
    path.write_text(text, encoding="utf-8")
    return True


def home_report(tree: Path, last: int = 5) -> list[str]:
    """What this carrier knows of the home it takes releases from, from local files only."""
    home, parent = bundle_origin(tree)
    carrier = read_carrier(tree) or {}
    upstream = str(carrier.get("upstream") or "").strip()
    lineage = list(carrier.get("lineage") or [])
    waiting = len([p for p in _proposal_files(tree) if PROPOSAL_NAME.match(p.stem)])
    offered = [p for p in (tree / "incoming").rglob("*") if p.is_file()] if (tree / "incoming").is_dir() else []
    lines = [f"release: {bundle_version(tree) or 'unknown'}",
             f"home: {home or 'not named by this release'}",
             f"parent: {parent or 'not named by this release'}",
             f"upstream: {upstream or ('none (this is a home repository)' if (tree / CARRIER_FILE).is_file() else 'no carrier file')}"]
    if lineage:
        lines.append(f"lineage (last {min(last, len(lineage))} of {len(lineage)}):")
        lines += [f"  {entry}" for entry in lineage[-last:]]
    else:
        lines.append("lineage: none recorded")
    lines.append(f"proposals waiting: {waiting}")
    lines.append("incoming: " + ("only its README" if not [p for p in offered if p != tree / "incoming/README.md"]
                                 else "holds something besides its README"))
    # A meta-session pushes no carry (`d-5ed7e8-d66427`): this carrier takes the newest tagged release in its own
    # session, so it is told here where the home is and what to run, or that the home is not on this machine.
    where, homes = bundle_home(), bundle_homes()
    if where is None and len(homes) > 1:
        lines.append(f"the home on this machine: {len(homes)} of them, and homes do not know each other, so which "
                     "one this repository takes from is yours to say:")
        lines += [f"  {home}" for home in homes]
    elif where is None:
        lines.append("the home on this machine: not here; take a release through incoming/, or from a session on "
                     "the machine that holds it")
    else:
        lines.append(f"the home on this machine: {where}")
        lines.append(f"  to take the newest release, against its tag and never a working tree: python3 {where}/"
                     f"meta/tools/release.py splice --write --backup BACKUP {tree.parent.resolve()}")
    return lines


def is_legacy(tree: Path) -> bool:
    """A bundle from before 0.0.22: its README header names a `lineage`."""
    readme = tree / "README.md"
    return readme.is_file() and field(header(readme), "lineage") is not None


def invisible_characters(tree: Path, rels: list[str]) -> list[str]:
    """Every format character (Unicode category Cf) in the given files: zero-width, bidirectional, tags.

    They change what a reader sees, or the order in which a reviewer reads it, without changing what an
    agent is given: the published attack on instruction files (CVE-2021-42574 names the bidirectional
    form). The bundle needs none of them.
    """
    found = []
    for rel in rels:
        path = tree / rel
        if path.is_symlink() or not path.is_file():
            continue
        text = path.read_bytes().decode("utf-8", errors="replace")
        for number, line in enumerate(text.split("\n"), 1):
            for column, ch in enumerate(line, 1):
                if unicodedata.category(ch) == "Cf" or ch in INVISIBLE_OTHER:
                    found.append(f"{rel}:{number}:{column}: invisible U+{ord(ch):04X} {unicodedata.name(ch, 'format character')}")
    return found


# What may never arrive through `incoming/`: configuration a coding assistant or git would execute in
# the receiving repository, and scripts. The bundle's own tool is the one script a release carries.
INCOMING_REFUSED_NAMES = re.compile(
    r"(?i)(^|/)(settings[^/]*\.json|hooks|\.claude|\.git[^/]*|\.githooks|\.github|\.vscode|\.idea|\.cursor|\.mcp\.json|"
    r"\.envrc|\.env|makefile|gnumakefile|justfile|package\.json|\.pre-commit-config\.yaml|\.windsurfrules|"
    r"claude\.md|agents\.md|gemini\.md|\.cursorrules|copilot-instructions\.md)(/|$)")
INCOMING_SCRIPT = re.compile(r"(?i)\.(sh|bash|zsh|fish|py|pyc|pyw|pyz|js|jsx|mjs|cjs|ts|tsx|go|rs|rb|pl|php|ps1|psm1|bat|cmd|com|command|"
                             r"exe|dll|so|dylib|jar|app|vbs|scpt|applescript)$")
# The one script a release carries, at its place in the release: `tools/bundle.py`, or under one folder
# the release was exported into.
INCOMING_TOOL = re.compile(r"^(?:[^/]+/)?tools/bundle\.py$")
# Characters that render as nothing and are not format characters (Cf): fillers and a grapheme joiner.
INVISIBLE_OTHER = frozenset("\u034f\u115f\u1160\u3164\uffa0\u2800\u180e")


def material_problems(root: Path, shown: str = "") -> list[str]:
    """Everything under `root` a triage must not even open: invisible text, links, executables, config.

    Offered material is data. A symlink can point outside it, an executable bit or a settings file is
    run by whatever reads the folder next, an instruction file is loaded by an assistant on sight, and
    a format character hides text from the reviewer. The bundle's own tool, at `tools/bundle.py` (or
    under one folder the release was exported into), is the one script a release carries.
    """
    problems = []
    for path in sorted(root.rglob("*")):
        inner = path.relative_to(root).as_posix()
        rel = shown + inner
        if path.is_symlink():
            problems.append(f"{rel}: a symbolic link; offered material is copied, never linked")
            continue
        if any(unicodedata.category(ch) == "Cf" or ch in INVISIBLE_OTHER for ch in inner):
            problems.append(f"{rel!r}: an invisible character in the name")
        # Python writes `tools/__pycache__/*.pyc` the moment anything imports the shipped tool, so this
        # one path is an artifact of running the release, not a part of it: it is never in `SHA256SUMS`,
        # and failing on it means a release is judged broken by the act of using it. It sent a measured
        # update run into a dead end on 2026-11-30, firing a stop rule on a file the release never had.
        # A `__pycache__` anywhere else is still refused.
        if inner.split("/")[:1] == ["tools"] and "__pycache__" in inner.split("/"):
            continue
        if INCOMING_REFUSED_NAMES.search(inner) or "__pycache__" in inner.split("/"):
            problems.append(f"{rel}: assistant, git, editor or build configuration, or a cache, which would run or load here")
        if path.is_file():
            if os.stat(path).st_mode & 0o111:
                problems.append(f"{rel}: has an executable bit")
            if INCOMING_SCRIPT.search(inner) and not INCOMING_TOOL.match(inner):
                problems.append(f"{rel}: a script; the only one a release carries is tools/bundle.py")
            try:
                text = path.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                problems.append(f"{rel}: not UTF-8 text, so no check can read it")
                continue
            for number, line in enumerate(text.split("\n"), 1):
                hits = [ch for ch in line if unicodedata.category(ch) == "Cf" or ch in INVISIBLE_OTHER]
                if hits:
                    problems.append(f"{rel}:{number}: invisible U+{ord(hits[0]):04X} {unicodedata.name(hits[0], 'format character')}")
    return problems


def incoming_problems(tree: Path) -> list[str]:
    """What `incoming/` holds besides its README, checked as offered material."""
    folder = tree / "incoming"
    if not folder.is_dir():
        return []
    return [p for p in material_problems(folder, "incoming/") if not p.startswith("incoming/README.md")]


@dataclass(frozen=True)
class Scope:
    """The repositories this session works on, and where that list came from.

    The source is carried because the report about what was *left out* depends on it. A scope the
    session declared can be compared with what the machine knows, so `outside` names the carriers
    nobody is looking at. A scope taken from the manifest **is** what the machine knows, so that
    comparison is empty however wide the operation was — and an empty list reads exactly like a
    narrow scope carefully respected. Whoever prints it has to say which of the two it is.
    """

    repos: list[Path]
    source: str  # "argument", "environment" or "manifest"
    missing: tuple[Path, ...] = ()  # listed, but with no bundle on disk: named by a read, refused by a write

    @property
    def declared(self) -> bool:
        """Whether this session said what it works on, rather than inheriting every carrier."""
        return self.source != "manifest"

    def __iter__(self):  # noqa: ANN204 -- an iterator of Path; the annotation needs typing.Iterator
        return iter(self.repos)

    def __len__(self) -> int:
        return len(self.repos)


def workspace(args: list[str], manifest: Path | None = MANIFEST, *, writing: bool = False) -> Scope:
    """The repositories this session works on: the ones given, else `AGENT_WORKSPACE`, else the manifest.

    **A path with no bundle on disk** (a carrier whose bundle lives only on a branch) is refused when
    the command writes, so a mistyped path stops the session. A command that only reads goes on without
    it: the path comes back in `Scope.missing`, to be reported as not read. A read over paths none of
    which carries a bundle still stops.

    **A command that writes never falls back to the manifest.** The manifest is this machine's list
    of carriers; it says which repositories exist, never which ones a session may edit. Inferring
    the second from the first hands every carrier to whoever forgot the argument, and the guard
    that would have named the ones left out is derived from the same list, so it stays silent.

    Raises:
        NotACarrierError: If a path holds no `.agents` folder.
        UndeclaredScopeError: If a writing command was given no scope at all.
    """
    if args:
        given, source = args, "argument"
    elif environment := [p for p in os.environ.get(WORKSPACE_ENV, "").split(os.pathsep) if p]:
        given, source = environment, "environment"
    elif writing:
        raise UndeclaredScopeError(
            f"no repositories given and no {WORKSPACE_ENV}: the manifest lists this machine's carriers, "
            "it does not say which ones this session may write. Name the repositories this session has open.")
    elif manifest is None or not manifest.exists():
        sys.exit(f"no repositories given, no {WORKSPACE_ENV}, and no manifest at {manifest}")
    else:
        given, source = manifest_carriers(manifest), "manifest"
    listed = [Path(p).expanduser().resolve() for p in given]
    repos = [r for r in listed if (r / ".agents").is_dir()]
    missing = tuple(r for r in listed if r not in repos)
    if missing and (writing or not repos):
        raise NotACarrierError(f"no bundle in {[str(m) for m in missing]}")
    if not repos:
        # A manifest with `carriers = []` gave an empty scope, and every command then failed on its
        # first carrier: `repos[0]` in gather, `next(iter(...))` in align.
        raise RefusedError(f"the scope is empty (from the {source}): name the carriers this session has open")
    return Scope(repos, source, missing)


def manifest_carriers(manifest: Path) -> list[str]:
    """The `carriers` list of the local manifest (TOML)."""
    return list(tomllib.loads(manifest.read_text(encoding="utf-8")).get("carriers", []))


def outside(scope: Scope, manifest: Path | None = MANIFEST) -> list[str]:
    """The carriers this machine knows that the scope does not hold: never written, always named.

    Empty for a scope that came from the manifest, because there the two lists are the same one.
    `Scope.declared` is what tells the caller whether an empty answer means anything.
    """
    if not scope.declared or manifest is None or not manifest.exists():
        return []
    listed = [Path(p).expanduser().resolve() for p in manifest_carriers(manifest)]
    return [str(p) for p in listed if p not in scope.repos and p not in scope.missing]


def _scope_report(scope: Scope, verb: str) -> list[str]:
    """One line per carrier this session leaves alone — or one line saying why it can name none."""
    unread = [f"  . not read: no bundle on disk: {path.name}" for path in scope.missing]
    if not scope.declared:
        return [*unread, f"  . scope taken from the manifest: every carrier this machine knows is in it, so none is named as {verb}"]
    return [*unread, *[f"  . outside this workspace, not {verb}: {name}" for name in outside(scope)]]


# --- verify ----------------------------------------------------------------------------------------


def private_folder(repo: Path, carrier: dict | None = None) -> str:
    """The repository's private folder, relative to its root: `private_folder` in its carrier file, else the default."""
    if carrier is None:
        try:
            carrier = read_carrier(repo / ".agents") or {}
        except RefusedError:
            carrier = {}
    return str(carrier.get("private_folder") or PRIVATE_FOLDER).strip("/")


def private_folder_problems(repo: Path, carrier: dict) -> list[str]:
    """The private-folder fields read, and a public carrier's private folder kept out of git."""
    problems = []
    visibility = carrier.get("visibility", "")
    if visibility and visibility not in VISIBILITIES:
        problems.append(f"{CARRIER_FILE}: `visibility` is {visibility!r}; it is `public` or `private`")
    if carrier.get("own_terms") and visibility != "private":
        problems.append(f"{CARRIER_FILE}: `own_terms` is read only where `visibility = \"private\"`; this carrier "
                        "file is committed, so declaring them here would publish the names they are meant to keep")
    folder = str(carrier.get("private_folder") or PRIVATE_FOLDER)
    if folder.startswith("/") or ".." in Path(folder).parts:
        problems.append(f"{CARRIER_FILE}: `private_folder` {folder!r} must be a path inside the repository")
        return problems
    if visibility == "public":
        try:
            tracked = [p for p in git(repo, "ls-files", "-z", "--", private_folder(repo, carrier)).split("\0") if p]
        except (subprocess.CalledProcessError, OSError):
            tracked = []
        if tracked:
            problems.append(f"{private_folder(repo, carrier)}/: this carrier is public and git tracks {len(tracked)} files "
                            "of its private folder; untrack them and keep the folder in .gitignore")
    return problems


def verify_problems(tree: Path, privacy: PrivacyReport | None = None, release: bool = False) -> list[str]:
    """Everything a carrier's gate fails on: the copy is the release, it links and routes, it leaks nothing.

    Privacy warnings are advisory and printed by the caller, not failed on. A bundle from before 0.0.22
    fails with one line that says how to update it, instead of every check failing on the old layout.
    With `release`, the tree is a release as it arrives (in `incoming/`, say): it has no carrier file and
    no proposals, and holding either would be another repository's own files.
    """
    _a_bundle(tree)
    if is_legacy(tree):
        return [f"{tree}: a bundle from before 0.0.22 (its README header names a `lineage`); update it with "
                "`method/prompt-update.md` from a release, whose layout this tool checks"]
    if release:
        unreadable = [p for p in material_problems(tree) if "not UTF-8" in p]
        if unreadable:
            return unreadable
    problems = [] if bundle_version(tree) else ["README.md: its frontmatter has no Semantic Versioning `version`"]
    thin = not release and is_thin(tree)
    if thin:  # the knowledge, the method and the skills are the plugin's, so only the checksums are this tree's
        problems += checksum_problems(tree, thin=True)
    else:
        sessions = session_problems(tree)
        problems += checksum_problems(tree) + link_problems(tree) + reachability_problems(tree) + topic_problems(tree) + router_problems(tree) + sessions
    privacy = privacy if privacy is not None else privacy_check(tree)
    problems += [f"privacy: {f.where} {f.rule}: {f.match}" for f in privacy.failures]
    problems += [f"privacy: {f.where} {f.rule}: {f.match} — a warning in a proposal, which the home's intake holds "
                 "back until it is generalised or answered on its line with a reason"
                 for f in held_proposal_warnings(privacy)]
    problems += invisible_characters(tree, [r for r in all_files(tree) if not r.startswith("incoming/")])
    problems += stray_problems(tree) if not release else [p for p in stray_problems(tree) if "hidden" in p]
    if release:
        foreign = [r for r in all_files(tree) if is_carrier_owned(r)]
        return problems + [f"{r}: another repository's own file, which a release never carries" for r in foreign] \
            + material_problems(tree)
    problems += proposal_problems(tree)
    try:
        carrier = read_carrier(tree)
    except RefusedError as error:
        carrier, problems = {}, [*problems, str(error)]
    if carrier is None:
        problems.append(f"{CARRIER_FILE}: missing; this repository's own fields live there (`bundle.py carrier-id --mint`)")
    else:
        if not CARRIER_ID.match(str(carrier.get(CARRIER_FIELD, ""))):
            problems.append(f"{CARRIER_FILE}: `{CARRIER_FIELD}` is missing or not `r-` and six hex (`bundle.py carrier-id --mint`)")
        problems += [f"{CARRIER_FILE}: unknown key `{k}`" for k in carrier if k not in CARRIER_KEYS]
        problems += [f"{CARRIER_FILE}: `{k}` must be a list of strings" for k in ("adapted", "declined", "harvested_gaps")
                     if k in carrier and not isinstance(carrier[k], list)]
        # `harvested_gaps` (0.0.32, d-5ed7e8-f4aef3): the spans before `harvested_through` a harvest has not read,
        # because the human narrowed its period. The frontier stays the frontier, and the gaps say what it does not
        # cover; a harvest reads them before fixing its own period, and the home's gather reports them.
        problems += harvest_gap_problems(carrier.get("harvested_gaps"), carrier.get("harvested_through"))
        if LOG_STORE_FIELD in carrier and carrier[LOG_STORE_FIELD] != LOG_STORE_MACHINE:  # a typo would keep the log in git, silently
            problems.append(f"{CARRIER_FILE}: `{LOG_STORE_FIELD} = {carrier[LOG_STORE_FIELD]!r}`; the one value is "
                            f"`\"{LOG_STORE_MACHINE}\"`, or leave the field out to keep the session log in the repository")
        if not str(carrier.get("upstream") or "").strip() and not (tree.parent / "sources/bundle").is_dir():  # a home writes releases from there
            problems.append(f"{CARRIER_FILE}: `upstream` is empty, which marks the home repository; set it to the id of "
                            "the repository this one takes releases from (the release names it as `home` in README.md)")
        problems += installed_catalogue_problems(tree.parent, carrier.get("skills"))
        problems += carrier_surface_problems(tree.parent, carrier.get("surfaces"))
        if (tree.parent / DOCS_MAP).is_file():  # the map and its documents' references (docs-drift --map, --refs)
            problems += docs_map_problems(tree.parent) + docs_ref_problems(tree.parent)
        problems += private_folder_problems(tree.parent, carrier)
    problems += usage_file_problems(tree.parent)
    return problems + incoming_problems(tree) + ([] if thin else installed_skill_problems(tree.parent, tree))


def usage_file_problems(repo: Path) -> list[str]:
    """Tracked or staged files whose first line is usage data's, in the working copy or the staged one; outside a git
    tree, none."""
    try:
        listed = [p for p in git(repo, "ls-files", "-z").split("\0") if p]
    except (subprocess.CalledProcessError, OSError):
        return []
    hits = set()
    for rel in listed:
        path = repo / rel
        if path.is_symlink() or not path.is_file():
            continue
        with path.open("rb") as handle:
            first = handle.readline(512).decode("utf-8", errors="replace")
        if _usage_records(first):
            hits.add(rel)
    # The staged copy may differ from the working one: one grep of the index, then the first line of each match.
    try:
        staged = git(repo, "grep", "--cached", "-l", "-z", "-I", "-F", "-e", "agent-guides-usage", "-e", CONSENT_FIRST)
    except (subprocess.CalledProcessError, OSError):
        staged = ""
    for rel in (p for p in staged.split("\0") if p and p not in hits):
        try:
            first = git(repo, "show", f":{rel}").split("\n", 1)[0]
        except (subprocess.CalledProcessError, OSError):
            continue
        if _usage_records(first):
            hits.add(rel)
    return [f"{rel}: begins like usage data, which never belongs in a repository; untrack it" for rel in sorted(hits)]


def installed_catalogue_problems(repo: Path, skills: object) -> list[str]:
    """The catalogue's roles a carrier says it has: each name must be installed in the repository's skill folder,
    so the catalogue never offers a skill this machine lacks. A plugin's or a user's skill (`plugin:name`,
    `user:name`) lives outside the repository and is listed, not checked."""
    if skills is None:
        return []
    if not isinstance(skills, dict):
        return [f"{CARRIER_FILE}: `skills` must be a table from a role to an installed skill's name (`[skills]`)"]
    return [f"{CARRIER_FILE}: `skills.{role}` names `{name}`, which is not installed in .claude/skills/"
            for role, name in skills.items()
            if ":" not in name and not (repo / ".claude/skills" / name / "SKILL.md").is_file()]


def plugin_ref_warnings(repo: Path) -> list[str]:
    """`p-cece228498`: the release a marketplace ref pins the bundle's plugins to, where it is not the one this carrier
    holds. A ref is read from this machine's marketplace list (`plugins/known_marketplaces.json` under the host's
    configuration folder) and from each settings layer's `extraKnownMarketplaces`; one that names no release (a
    branch, or none) follows the latest tag and is not compared. Nothing is said when no plugin of the bundle is
    installed, in the home, or when a file does not read."""
    if _plugin_version() is None:
        return []
    tree = repo / ".agents"
    held = bundle_version(tree) if (tree / "README.md").is_file() else None
    try:
        carrier = read_carrier(tree)
    except RefusedError:
        carrier = None
    if not held or (carrier is not None and _is_home(tree, carrier)):
        return []
    known = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "plugins/known_marketplaces.json"
    try:
        machine = _as_dict(json.loads(known.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        machine = {}
    pins = [("this machine's marketplace list", machine.get(SCHEDULE_MARKETPLACE))]
    pins += [(shown, _as_dict(data.get("extraKnownMarketplaces")).get(SCHEDULE_MARKETPLACE))
             for shown, data in _settings_files(repo)]
    out = []
    for shown, entry in pins:
        ref = str(_as_dict(_as_dict(entry).get("source")).get("ref") or "")
        version = ref[1:] if ref.startswith("v") else ref
        if SEMVER.match(version) and version != held:
            out.append(f"the {SCHEDULE_MARKETPLACE} marketplace is pinned to `{ref}` in {shown}, and this repository "
                       f"holds {held}: the plugins run another release than the carrier's; move the ref with the "
                       f"update, then `claude plugin marketplace update {SCHEDULE_MARKETPLACE}`")
    return out


def check_local(repo: Path) -> list[str]:
    """Every change to a carrier's bundle that the carrier itself may not make.

    `incoming/` is read as it is offered: a release copied in for an update is not a change of ours.

    Read from the checksums, not from git: a note edited and committed in a carrier is as much a fork of
    the release as one left uncommitted, and git status saw only the second. The carrier's own files
    (its carrier file, its proposals, `incoming/`, evaluation reports) are never in the checksums.
    """
    tree = repo / ".agents"
    return [p for p in checksum_problems(tree, thin=is_thin(tree)) if not p.startswith("incoming/")]


def check_local_all(repos: list[Path]) -> list[tuple[str, list[str]]]:
    """The local-step check over every repository of the workspace, keeping only the ones with problems."""
    return [(repo.name, problems) for repo in repos if (problems := check_local(repo))]


# --- commit messages ---------------------------------------------------------------------------------

# Who an attribution line names when it credits an assistant rather than a person. A person's trailer
# passes: the rule this enforces is that the user is the sole author, and a tool adds these lines by default.
ASSISTANT_NAME = r"\b(?:claude|anthropic|copilot|chatgpt|openai|gpt|codex|gemini|cursor|devin|aider|windsurf|codeium|tabnine|codewhisperer)\b"
# - any `Key-by: value` trailer at a line's start whose value names one (Co-authored-by, Assisted-by,
#   Generated-by, Co-developed-by, ...): a `-by:` key at a line's start is never prose;
# - a "Generated with" line naming one anywhere after it (the tools' default footer);
# - a "Generated by" line only when the name follows at once: "Generated by release.py; refreshes the gpt
#   notes" is a sentence about a file, not a credit.
ATTRIBUTION = (re.compile(r"^\s*[A-Za-z][\w-]*-by:.*" + ASSISTANT_NAME, re.IGNORECASE),
               re.compile(r"^\W*generated with\b.*" + ASSISTANT_NAME, re.IGNORECASE),
               re.compile(r"^\W*generated by:?\s+[\[\"'`@]?" + ASSISTANT_NAME, re.IGNORECASE))


def attribution_lines(message: str) -> list[str]:
    """The lines of a commit or tag message that credit an assistant (`ATTRIBUTION`), stripped."""
    return [line.strip() for line in message.split("\n") if any(rule.search(line) for rule in ATTRIBUTION)]
TRAILER_DEFAULT = 20  # commits read when the repository has no remote at all


def trailer_problems(repo: Path, rev_range: str | None = None) -> tuple[list[str], str, int]:
    """(problems, the range as read, commits read): each commit message line in the range that credits an
    assistant, as `SHA SUBJECT: LINE`. With no range, `@{u}..HEAD`; with no upstream, the commits of HEAD on
    no remote (`HEAD --not --remotes`), so a new branch is not charged with what was published before it;
    only in a repository with no remote at all, the last `TRAILER_DEFAULT` commits, and the range says so."""
    if rev_range is None:
        try:
            git(repo, "rev-parse", "--verify", "--quiet", "HEAD")
        except subprocess.CalledProcessError:
            return [], "no commit yet", 0
        try:
            git(repo, "rev-parse", "--verify", "--quiet", "@{u}")
            rev_range, args = "@{u}..HEAD", ["@{u}..HEAD"]
        except subprocess.CalledProcessError:
            if git(repo, "remote").strip():
                rev_range, args = "no upstream: the commits on no remote", ["HEAD", "--not", "--remotes"]
            else:
                rev_range, args = (f"no upstream and no remote: a fixed window, the last {TRAILER_DEFAULT} commits, "
                                   "pushed or not", ["-n", str(TRAILER_DEFAULT), "HEAD"])
    else:
        args = rev_range.split()
    try:
        log = git(repo, "log", "--reverse", "--format=%H%x1f%B%x1e", *args, "--")
    except subprocess.CalledProcessError as error:
        said = (error.stderr or "").strip().splitlines()
        raise RefusedError(f"trailers {rev_range}: not a range git reads here" + (f" ({said[-1]})" if said else "")) from None
    commits = [record.strip("\n").split("\x1f", 1) for record in log.split("\x1e") if record.strip()]
    problems = []
    for sha, message in commits:
        subject = message.strip().split("\n", 1)[0]
        problems += [f"{sha[:10]} {subject}: {line}" for line in attribution_lines(message)]
    return problems, rev_range, len(commits)


def published_on(repo: Path, sha: str) -> list[str]:
    """The remote-tracking branches that already hold a commit: where it is published, as far as this clone
    knows (its last fetch)."""
    try:
        refs = git(repo, "for-each-ref", "--contains", sha, "--format=%(refname:short)", "refs/remotes").split()
    except subprocess.CalledProcessError:
        return []
    return [ref for ref in refs if not ref.endswith("/HEAD")]


# --- the user's own assistant settings ---------------------------------------------------------------

# What is assumed about the host (Claude Code), read from its settings and permissions documentation:
# - User settings (`~/.claude/settings.json`) apply to every project. List keys such as
#   `permissions.deny` MERGE across the user, shared-project and local-project files instead of the
#   higher level replacing the lower, and rules are evaluated deny, then ask, then allow: a deny at any
#   level wins over an allow at any level. So a project cannot lift a deny its user wrote.
# - File rules are `Read(path)` and `Edit(path)`, gitignore syntax: `//p` is absolute, `~/p` is under the
#   home folder, `/p` is relative to the settings file's own folder (for user settings, `~/.claude/p`), and
#   `p` or `./p` is relative to the session's working directory, taken here to be the repository root. A
#   bare pattern without a slash, or a single directory and `/**` in a deny rule, matches at any depth; one
#   written `./p` names that path at the root and is not floated (`./.env` is not `sub/.env`). A Read
#   deny also blocks Edit and Write on that path. A `Write(path)` rule is accepted but never consulted.
# - They block the assistant's file tools and the file commands it runs in a shell, not a script that
#   opens files itself: a gate or hook still writes the file, while the session cannot edit it by hand.
# Not modelled: `!` carve-outs (a negated rule is skipped, so a warning may over-report), managed
# settings, and `CLAUDE_CONFIG_DIR` beyond where the user file is looked for.
USER_SETTINGS_ENV = "AGENT_GUIDES_USER_SETTINGS"
FILE_RULE = re.compile(r"^(Read|Edit|Write)(?:\((.*)\))?$", re.DOTALL)


def user_settings_path() -> Path:
    """The user-level assistant settings: `$AGENT_GUIDES_USER_SETTINGS`, else under `$CLAUDE_CONFIG_DIR`,
    else `~/.claude/settings.json`."""
    if os.environ.get(USER_SETTINGS_ENV):
        return Path(os.environ[USER_SETTINGS_ENV])
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "settings.json"


def _glob_regex(pattern: str) -> str:
    """A gitignore-style glob as a regular expression over `/`-separated paths."""
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")
            i += 1
        elif pattern[i] == "[" and "]" in pattern[i + 2 :]:
            end = pattern.index("]", i + 2)
            body = pattern[i + 1 : end]
            out.append("[" + ("^" + body[1:] if body.startswith("!") else body).replace("\\", "\\\\") + "]")
            i = end + 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return "".join(out)


def deny_covers(rule_path: str, files: list[str], repo: Path, settings_dir: Path) -> list[str]:
    """The files (relative to `repo`) a deny rule's path pattern written in user settings matches."""
    if rule_path.startswith("!"):
        return []
    relative = False
    if rule_path.startswith("//"):
        anchor, pattern = Path("/"), rule_path[2:]
    elif rule_path.startswith("~/"):
        anchor, pattern = Path.home(), rule_path[2:]
    elif rule_path.startswith("/"):
        anchor, pattern = settings_dir, rule_path[1:]
    elif rule_path.startswith("./"):
        anchor, pattern = repo, rule_path[2:]  # a path the rule spells from the root: anchored there, never floated
    else:
        anchor, pattern, relative = repo, rule_path, True
    pattern = pattern.rstrip("/")
    if not pattern:
        return []
    # Only a relative pattern floats: an anchored one matches at its anchor and nowhere deeper.
    anywhere = relative and ("/" not in pattern or bool(re.fullmatch(r"[^/]+/\*\*", pattern)))
    rx = re.compile(("(?:.*/)?" if anywhere else "") + _glob_regex(pattern), re.DOTALL)
    anchor = Path(os.path.realpath(anchor))
    covered = []
    for rel in files:
        try:
            parts = (repo / rel).relative_to(anchor).parts
        except ValueError:
            continue
        if any(rx.fullmatch("/".join(parts[:n])) for n in range(1, len(parts) + 1)):
            covered.append(rel)
    return covered


def _hooks_path_is(repo: Path, path: str, folder: str) -> bool:
    """Whether `core.hooksPath` names `folder` of this repository or of the main checkout (a linked worktree
    shares the configuration), as a relative or an absolute path."""
    if not path:
        return False
    try:
        top = Path(git(repo, "rev-parse", "--show-toplevel").strip())
        common = Path(git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    except (subprocess.CalledProcessError, OSError):
        return path.rstrip("/") == folder
    given = Path(path)
    resolved = (given if given.is_absolute() else top / given).resolve()
    return resolved in {(top / folder).resolve(), (common.parent / folder).resolve()}


def attribution_warnings(repo: Path) -> list[str]:
    """Where a repository would let the host credit an assistant, or its own hooks do not run: warnings.

    The host adds an attribution line by default; only the committed `attribution` setting, with empty
    strings, turns it off wherever the repository is cloned. A repository that keeps git hooks in a folder
    of its own runs them only once `core.hooksPath` points there, which is set per clone. Neither is a failure:
    the repository may not use that host, and a fresh clone has not set the path yet; both are said.
    """
    out = []
    settings = repo / ".claude/settings.json"
    if settings.is_file():
        try:
            data = json.loads(settings.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            data = {}
        attribution = data.get("attribution") if isinstance(data, dict) else None
        if not (isinstance(attribution, dict) and attribution.get("commit") == "" and attribution.get("pr") == ""):
            out.append(f"{settings.relative_to(repo)}: no `attribution` setting with empty `commit` and `pr`, so the host "
                       "adds its attribution line to commits and pull requests (`prompt-context.md` §*The platform's own mechanics*)")
    for folder in (".githooks", ".hooks"):
        if (repo / folder).is_dir() and any((repo / folder).iterdir()):
            try:
                path = git(repo, "config", "--get", "core.hooksPath").strip()
            except (subprocess.CalledProcessError, OSError):
                path = ""
            if not _hooks_path_is(repo, path, folder):
                out.append(f"{folder}/ holds git hooks and core.hooksPath is {path or 'unset'}, so they do not run: "
                           f"git config core.hooksPath {folder}")
            break
    return out


# A rule a carrier kept from an older release narrows what the agent may do without asking, so the sessions there
# ask what the bundle no longer asks (`d-5ed7e8-d0c281`, the review of 2026-12-08). The phrasings below are the ones
# that review found, in English and in Spanish; a rule the repository keeps on purpose says so on its line.
STALE_RULES = (
    (re.compile(r"nothing is committed unless|commit only when|commits? (?:only )?when the user asks|"
                r"commitea(?:r)? solo cuando|solo cuando (?:el usuario|el dueño) lo pida|"
                # Spanish, as carriers write it: "no hagas commit sin...", "no commitees sin...", "solo commitear
                # cuando lo pida", "pregunta antes de commitear" (the review of 2026-12-09)
                r"\bno (?:hagas|hacer|haga|hagan) (?:un |ningún |ningun |el )?commits?\b[^.\n]{0,40}\bsin\b|"
                r"\bno commite(?:es|ar|e|en)\b[^.\n]{0,40}\bsin\b|"
                r"\b(?:solo|sólo|únicamente) (?:haz |hacer |hagas )?(?:commits?|commite(?:a|ar|as))\b[^.\n]{0,40}"
                r"\bcuando\b[^.\n]{0,40}\b(?:pida|diga|indique|solicite|autorice)|"
                r"\b(?:pregunta|preguntar|pide permiso|pedir permiso|consulta) antes de (?:hacer (?:un |el |cada |cualquier )?)?"
                r"(?:commits?|commitear)\b", re.IGNORECASE),
     "commits wait for the owner's word; the bundle commits on a branch without asking"),
    (re.compile(r"(?:merge|push)\b[^.\n]{0,60}\bonly when (?:the (?:user|owner) asks|asked)|"
                r"(?:merge|push)\b[^.\n]{0,60}solo cuando (?:el usuario|el dueño) lo pida|"
                # a forced push stays the owner's, so "no hagas push --force" is a current rule, not a stale one
                r"\bno (?:hagas|hacer|haga|hagan) (?:un |ningún |ningun |el )?(?:push|merge)\b(?![^.\n]{0,20}(?:--force|-f\b|forzad))|"
                r"\b(?:pregunta|preguntar|pide permiso|pedir permiso|consulta) antes de (?:hacer (?:un |el |cada |cualquier )?)?"
                r"(?:push|merge|pushear|mergear)\b", re.IGNORECASE),
     "the merge or the push of main waits for the owner's word; the bundle merges after the gate and a review, and "
     "pushes (`push_main = \"owner\"` keeps the push per machine)"),
    (re.compile(r"only (?:through|by|via) [`']?prompt-update\.md|solo (?:con|por|mediante) [`']?prompt-update\.md",
                re.IGNORECASE),
     "an update by pasting `prompt-update.md`; a release is now activated on offer (`activate`)"),
    (re.compile(r"ask before (?:any |each |every )?structural change|pregunta antes de (?:cualquier |cada |todo )?"
                r"cambios? estructural", re.IGNORECASE),
     "every structural change asked first; the bundle asks before what cannot be undone, and decides what can"),
)
STALE_FILES = ("CLAUDE.md", "AGENTS.md", "docs/decisions.md", "docs/decisiones.md")


# --- a carrier prunes its own records -------------------------------------------------------------------
# The home's records grew more than its release, and the rule that nothing is deleted was dropped
# (`d-5ed7e8-9b6493`); its pruning lists candidates by rule and the agent judges each (`d-5ed7e8-8b1320`). A carrier's
# records grow the same way, so the same listing runs there (`d-5ed7e8-2cf493`). It lists; it never deletes.

RECORD_BUDGET_LINES = 600
CARRIER_RECORDS = ("docs/roadmap.md", "docs/decisions.md", "docs/decisiones.md")
DONE_AGE_DAYS = 60  # a carrier has no release tags to measure by; two months is about two of the home's releases
_DONE_HEADING = re.compile(r"^## (?:Done|Hecho|Terminado)[ \t]*\n(.*?)(?=^## |\Z)", re.S | re.M)


@dataclass(frozen=True)
class PruneCandidate:
    rule: str
    path: str
    item: str
    why: str


def carrier_prune(repo: Path, today: datetime.date | None = None) -> list[PruneCandidate]:
    """What a carrier's records no longer need, by rule: *Done* entries older than `DONE_AGE_DAYS`, superseded or
    declined decisions no other tracked file cites, and records over `RECORD_BUDGET_LINES`."""
    today = today or datetime.date.today()
    cutoff = (today - datetime.timedelta(days=DONE_AGE_DAYS)).isoformat()
    logs = carrier_logs(repo) if (repo / ".agents" / CARRIER_FILE).is_file() else []
    files = [repo / rel for rel in CARRIER_RECORDS] + logs
    found: list[PruneCandidate] = []
    roadmap = repo / "docs/roadmap.md"
    if roadmap.is_file():
        done = _DONE_HEADING.search(roadmap.read_text(encoding="utf-8", errors="replace"))
        for m in re.finditer(r"^- \*\*((\d{4}-\d{2}-\d{2})[^*]*?)\*\*", done.group(1) if done else "", re.M):
            if m.group(2) < cutoff:
                found.append(PruneCandidate("done-long-ago", "docs/roadmap.md", m.group(1).strip(),
                                            f"done before {cutoff}, {DONE_AGE_DAYS} days ago"))
    for rel in ("docs/decisions.md", "docs/decisiones.md"):
        path = repo / rel
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            cells = table_cells(line)
            if len(cells) < 2 or not re.fullmatch(_DECISION_ID, cells[0]) or not cells[1].startswith(("superseded", "declined")):
                continue
            try:
                cited = [p for p in str(git(repo, "grep", "-l", "-F", cells[0])).split() if p != rel]
            except subprocess.CalledProcessError:
                cited = []
            if not cited:
                found.append(PruneCandidate("decision-cited-by-nothing", rel, cells[0],
                                            f"{cells[1].split(' ')[0]}, and no other file cites it"))
    for path in files:
        if path.is_file() and (lines := path.read_text(encoding="utf-8", errors="replace").count("\n")) > RECORD_BUDGET_LINES:
            # this machine's log store lives outside the repository: named by its own path, never made relative
            rel = path.relative_to(repo).as_posix() if path.is_relative_to(repo) else str(path)
            found.append(PruneCandidate("record-over-budget", rel, rel, f"{lines} lines, over the budget of {RECORD_BUDGET_LINES}"))
    return found


def note_disagreements(repo: Path, rev: str) -> list[str]:
    """A note this repository adapted or declined within `rev`: where a carrier wins over a note, the note's limit is
    incomplete, and that is a proposal to the home (the introduction's pending item, `d-5ed7e8-ffd8c0`)."""
    try:
        diff = str(git(repo, "diff", rev, "--", f".agents/{CARRIER_FILE}"))
    except (subprocess.CalledProcessError, OSError):
        return []
    slugs = {p.stem for p in (repo / ".agents/knowledge/notes").glob("*/*.md")} | \
            {p.stem for p in (repo / ".agents/knowledge/cards").glob("*.md")}
    out = []
    for line in diff.splitlines():
        if not line.startswith("+") or line.startswith("+++"):
            continue
        for slug in sorted(s for s in slugs if s in line):
            out.append(f"{slug}: adapted or declined here this session; if the note's limit missed this repository's "
                       f"case, draft it as a proposal (`bundle.py propose`, kind knowledge, on `{slug}`)")
    return out


def red_check_warnings(repo: Path) -> list[str]:
    """A gate whose new tests are never seen to fail proves less than it seems: `red-check` runs them on the parent
    of each fix, and needs the repository's test command in `[red_check]`."""
    carrier = read_carrier(repo / ".agents") or {}
    if _is_home(repo / ".agents", carrier) or carrier.get("red_check"):
        return []
    return ["no `[red_check]` in .agents/carrier.toml, so no fix's new test is seen to fail before it passes: "
            "name the test command there (`bundle.py red-check`)"]


def main_protection(repo: Path, branch: str = "main") -> str:
    """Whether the forge refuses a forced push and a deletion of `branch`: the firm backstop behind the guard, which is
    a parser (`i-5ed7e8-b14c1a`). Asked of the forge through `gh`, read-only; said, never failed."""
    if shutil.which("gh") is None:
        return f"{branch}'s protection not asked: no `gh` here"
    try:
        done = subprocess.run(["gh", "api", f"repos/{{owner}}/{{repo}}/branches/{branch}/protection"], cwd=repo,
                              capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"{branch}'s protection not asked: {type(exc).__name__}"
    try:
        body = _as_dict(json.loads(done.stdout or "{}"))
    except ValueError:
        body = {}
    if done.returncode != 0:
        if "not protected" in str(body.get("message") or done.stdout + done.stderr).lower():
            return (f"{branch} is not protected on the forge: a forced push or a deletion there is held only by the "
                    "guard; protecting it is the owner's (`i-5ed7e8-b14c1a`)")
        return f"{branch}'s protection not asked: {str(body.get('message') or done.stderr).strip()[:80] or 'gh failed'}"
    force = _as_dict(body.get("allow_force_pushes")).get("enabled")
    delete = _as_dict(body.get("allow_deletions")).get("enabled")
    if force is False and delete is False:
        return f"{branch} is protected: the forge refuses a forced push and a deletion"
    return f"{branch} is protected, but the forge allows " + " and ".join(
        w for w, on in (("a forced push", force), ("a deletion", delete)) if on is not False)


# Words by which a newer decision row takes over all or part of an older one, beside the `supersedes` the
# decisions check reads both ways: a row a newer one narrows keeps its words as history, not as a live rule.
_NARROWS = re.compile(rf"\b(?:supersedes|supersedes in part|narrows|narrowing|narrowed)\s+`?({_DECISION_ID})", re.IGNORECASE)


def _replaced_decisions(lines: list[str]) -> set[str]:
    """The ids of decision rows that are history: superseded, deprecated or declined by their Status, superseded in
    part by their own Why, or superseded or narrowed by another row of the same log."""
    out: set[str] = set()
    for line in lines:
        cells = table_cells(line) if line.lstrip().startswith("|") else []
        if len(cells) < 2 or not re.fullmatch(_DECISION_ID, cells[0]):
            continue
        status = re.sub(r"[`*]", "", cells[1]).strip().lower()
        if status.startswith(("superseded", "deprecated", "declined")) or "superseded in part" in line.lower():
            out.add(cells[0])
        out.update(i for i in _NARROWS.findall(" ".join(cells[2:])) if i != cells[0])
    return out


def stale_rule_warnings(repo: Path) -> list[str]:
    """Lines of the repository's instruction files and decision log that keep a rule from an older release, each
    with what the bundle says now; a line holding `stale-allow:` is a rule kept on purpose."""
    files = [repo / rel for rel in STALE_FILES] + sorted((repo / ".claude/rules").glob("*.md"))
    out = []
    for path in files:
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        replaced = _replaced_decisions(lines)
        for number, line in enumerate(lines, 1):
            if "stale-allow:" in line:
                continue
            cells = table_cells(line) if line.lstrip().startswith("|") else []
            if cells and re.fullmatch(_DECISION_ID, cells[0]) and cells[0] in replaced:
                continue
            # a superseding row quotes the rule it removed; the quote is history, not a rule
            line = re.sub(r"\(removed:[^)]*\)", "", line)
            for pattern, now in STALE_RULES:
                if pattern.search(line):
                    rel = path.relative_to(repo).as_posix()
                    fix = ("supersede the row with a new one (a decision is never rewritten)" if "decisi" in rel
                           else "rewrite it")
                    out.append(f"{rel}:{number}: an older release's rule, {now}: {fix}, or keep it with "
                               "`stale-allow: <reason>` on its line")
                    break
    return out


def hook_wiring_warnings(repo: Path) -> list[str]:
    """A carrier whose sessions do not start with the bundle's hook never hears of a release, a state or a check."""
    if _is_home(repo / ".agents", read_carrier(repo / ".agents") or {}) or hooks_declined(repo / ".agents"):
        return []
    if _session_start_wired(repo):
        return []
    return ["no session here starts with the bundle's hook, so nothing offers a release or says where the work "
            "stands: `bundle.py activate` writes the hooks into .claude/settings.json"]


def user_deny_warnings(repo: Path) -> list[str]:
    """Deny rules in the user's own settings that cover files committed in this repository: every committed
    file a rule matches, broader than the files a gate or hook writes, which the tool cannot tell apart.

    A warning, never a failure: the repository's gate and hooks may write those files, and a session here
    cannot lift a user deny (see the assumptions above). Empty when the repository is not a git work tree
    or there are no user settings."""
    settings = user_settings_path()
    if not settings.is_file():
        return []
    shown = str(settings).replace(str(Path.home()), "~", 1)
    try:
        denies = (json.loads(settings.read_text(encoding="utf-8")).get("permissions") or {}).get("deny") or []
    except (ValueError, AttributeError):
        return [f"{shown}: not readable as settings JSON, so its deny rules were not compared with this repository"]
    repo = Path(os.path.realpath(repo))
    try:
        files = [f for f in git(repo, "ls-files", "-z").split("\0") if f]
    except (subprocess.CalledProcessError, OSError):
        return []
    warnings = []
    for rule in denies:
        m = FILE_RULE.match(str(rule).strip())
        if not m:
            continue
        covered = files if m.group(2) is None else deny_covers(m.group(2).strip(), files, repo, settings.parent)
        if not covered:
            continue
        examples = ", ".join(covered[:3]) + (", ..." if len(covered) > 3 else "")
        inert = " (the host never consults a `Write(path)` rule; `Edit(path)` is the one that blocks)" \
            if m.group(1) == "Write" and m.group(2) is not None else ""
        warnings.append(f"user deny `{rule}` in {shown} covers {len(covered)} committed file{'s' if len(covered) > 1 else ''} "
                        f"here ({examples}; every committed file the rule matches is reported, not only those a gate or "
                        f"hook writes): user and project denies merge, and a deny at any level wins over every allow, "
                        f"so no setting in this repository lifts it and a session here cannot edit those files, nor what "
                        f"its gate or hooks write among them; narrow the rule (anchor it with `//` or `~/`) if that is "
                        f"not meant{inert}")
    return warnings


# Static budgets, in estimated tokens: what a coding session loads before its task, and the largest card
# it may read. They stand in for the cost caps (a normal session at most 1.5 times a session without the
# bundle, one that consults the knowledge at most twice), which only a measured run can check; a budget
# crossed is a release that grew what every session pays for. Set at 0.0.22 to the measured size plus a
# tenth. In the report's unit, characters over four, which runs about 1.4 times low for bundle text.
# `coding` dropped from its pre-cut figure to the measured read plus a tenth once the phase's lines landed
# (`d-5ed7e8-c4c830`, P7). Raising it again takes the owner's word. Left at the pre-cut figure it
# had about a third of slack, so the check would have reported nothing until a regression was
# larger than the whole saving the cut made.
BUDGETS = {"coding": 7_640, "card": 360, "review": 6_900}
def largest_card(tree: Path) -> tuple[str, int]:
    """(note, estimated tokens) of the largest card: what one lookup from the index costs."""
    best = ("", 0)
    for rel in _rels(tree, "knowledge/cards/*.md"):
        size = _tokens(len((tree / rel).read_text(encoding="utf-8")))
        if size > best[1]:
            best = (rel.rsplit("/", 1)[-1].removesuffix(".md"), size)
    return best


TOPICS_DIR = "method/topics"
# A topic document names its cards in a run of inline code spans after the marker below; the marker is
# part of the contract, so the check reads the document rather than a table kept beside it.
TOPIC_CARDS = re.compile(r"\*\*The cards\*\*.*?(?=\n\*\*|\n\n|\Z)", re.S)


def topic_documents(tree: Path) -> list[str]:
    """Every topic document, by its bundle-relative path."""
    return sorted(_rels(tree, f"{TOPICS_DIR}/*.md"), key=str.encode)


def _skill_topics(tree: Path) -> dict[str, list[str]]:
    """What each skill declares it loads at the moment of use, from its `topics:` field."""
    out: dict[str, list[str]] = {}
    for rel in sorted(_rels(tree, "method/skills/*/SKILL.md"), key=str.encode):
        try:
            fields, _ = read_frontmatter((tree / rel).read_text(encoding="utf-8"), rel)
        except FrontmatterError:
            continue
        named = fields.get("topics") or []
        out[rel] = [str(t) for t in named] if isinstance(named, list) else [str(named)]
    return out


def procedure_floor_problems(tree: Path, held: str) -> list[str]:
    """Whether a carrier holding `held` can run its own update procedure against this release.

    The asymmetry this answers (task 19): a carrier updates with the procedure it already holds, so a
    fix *to* the update procedure cannot help the run that installs it. Nothing in a release is made
    executable to close that — `incoming/` stays data, not instructions, and a release that could
    dictate one step could dictate any. Instead the release **declares** the oldest version whose own
    procedure can read it, in `min_procedure`, and a carrier below that stops and waits to be reached
    from the home. A release that declares no floor stops nobody.
    """
    readme = tree / "README.md"
    if not readme.is_file():
        return []
    try:
        front, _ = read_frontmatter(readme.read_text(encoding="utf-8"))
    except FrontmatterError:
        return []
    floor = front.get("min_procedure")
    if not floor or semver_key(held) >= semver_key(str(floor)):
        return []
    return [f"this copy holds {held}, and the release asks for {floor} or newer before a carrier runs its own "
            f"update procedure against it: stop here and be reached from the home, which updates it directly. "
            f"Nothing in the release will do it for you"]


def router_problems(tree: Path) -> list[str]:
    """The reviewer reaches its cards through the router, and keeps the index as the way back.

    Three things have to hold together, and each is worth nothing without the other two
    (`d-5ed7e8-3f3016`): the reviewer names `bundle.py lookup`; `knowledge/INDEX.md` is out of its
    `Reads:` list, which is where the saving actually lives; and the document still says what to do
    where the router declines, so a diff no card matches does not leave the reviewer with nothing.
    """
    rel = SESSION_SOURCES["review"][0]
    path = tree / rel
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    problems = []
    lists = reads_lists(text)
    if any(name.endswith("knowledge/INDEX.md") for name, _ in (lists[0] if lists else [])):
        problems.append(f"{rel}: knowledge/INDEX.md is in the reviewer's Reads list, so it is loaded before "
                        "every review and the router saves nothing (d-5ed7e8-3f3016)")
    # Not a substring: both clauses have to be *instructions*, not mentions. The reviewer's own first run
    # found that `"lookup" in text` passes on a document that only talks about the router, and `"declines"`
    # on any sentence containing the word. A check satisfied by a comment is rung 0 wearing rung 3's words.
    if not re.search(r"`[^`]*bundle\.py lookup[^`]*`", text):  # a code span may wrap across lines
        problems.append(f"{rel}: the reviewer never names `bundle.py lookup` as a command to run, so it has no "
                        "way to reach a card except the index it no longer loads (d-5ed7e8-3f3016)")
    if not re.search(r"declines?\b.{0,200}?INDEX\.md|INDEX\.md.{0,200}?\bdeclines?\b", text, re.S):
        problems.append(f"{rel}: the reviewer does not say what to do where the router declines; the index is "
                        "the way back, and the rule wants the two in one sentence, not the word `declines` "
                        "somewhere on the page (d-5ed7e8-8adf4d)")
    return problems


def topic_problems(tree: Path) -> list[str]:
    """The topic documents against their own contract (`d-5ed7e8-...`, the owner's round of 2026-11-30).

    Five rules. The fourth is the one the seam shipped without; the fifth was found by the reviewer on the
    router's own first run (2026-12-01): a topic document with no `Load it when` sentence passes every
    other rule — named by a skill, its cards present, reachable — and is silently skipped by the router,
    so it is verified and unreachable at the same time. `method/topics/environment.md` opens
    by stating that it is read **at the moment of use** and that nothing in it is loaded by default —
    a promise that nothing enforced, in a repository whose own rule is that a claim naming an enforcer
    which does not do the job reads as rung 3 and behaves as rung 0.
    """
    problems: list[str] = []
    docs = topic_documents(tree)
    names = {rel.rsplit("/", 1)[-1].removesuffix(".md") for rel in docs}
    declared = _skill_topics(tree)

    # 1. A skill may only name a topic document that is there.
    reached: set[str] = set()
    for rel, topics in declared.items():
        for name in topics:
            if name in names:
                reached.add(name)
            else:
                problems.append(f"{rel}: names the topic {name!r}, and {TOPICS_DIR}/{name}.md is not there")

    # 5. A topic document is returned by the router through its `Load it when` sentence; without one it is
    #    verified and unreachable at the same time.
    for rel in docs:
        text = (tree / rel).read_text(encoding="utf-8")
        if not re.search(r"^Load it when .+", text, re.M):
            problems.append(f"{rel}: no line starting `Load it when`, so the router skips it and nothing "
                            "returns this document (the reviewer's finding, 2026-12-01)")

    # 2. Every card a topic document names must exist, or it sends a session to nothing.
    for rel in docs:
        text = (tree / rel).read_text(encoding="utf-8")
        for block in TOPIC_CARDS.findall(text):
            for card in re.findall(r"`([a-z0-9][\w-]*\.md)`", block):
                if not (tree / "knowledge/cards" / card).is_file():
                    problems.append(f"{rel}: names the card {card}, which is not in knowledge/cards/")

    # 3. Reachability, the rule the cards have had since 0.0.22 and these did not: a document nothing
    # names is one nothing opens.
    method_text = "\n".join((tree / rel).read_text(encoding="utf-8")
                            for rel in _rels(tree, "method/*.md") if (tree / rel).is_file())
    for rel in docs:
        name = rel.rsplit("/", 1)[-1].removesuffix(".md")
        # Either spelling: a method file names the path from the tree's root, or writes the markdown
        # link it would really write from inside `method/` — `topics/x.md`. Demanding only the long
        # form made a correct link read as no link, and the only way to pass was a path wrong where it
        # stood (found installing the first guide, 2026-12-01).
        short = TOPICS_DIR.rsplit("/", 1)[-1]
        if (name not in reached and f"{TOPICS_DIR}/{name}.md" not in method_text
                and f"{short}/{name}.md" not in method_text):
            problems.append(f"{rel}: no skill names it and no method file links it; nothing can reach it")

    # 4. The contract itself: read at the moment of use, so never in a session's default load set.
    sessions, _ = sessions_of(tree)
    for session, parts in sessions.items():
        for path, _heading in parts:
            if path.startswith(f"{TOPICS_DIR}/"):
                problems.append(f"{path}: in the {session} session's Reads list, so it is loaded by "
                                f"default; a topic document is read at the moment of use")
    return sorted(set(problems))


def budget_problems(tree: Path, data: dict | None = None) -> list[str]:
    data = data if data is not None else report(tree)
    problems = []
    coding = data["sessions"].get("coding", {}).get("tokens_estimate", 0)
    if coding > BUDGETS["coding"]:
        problems.append(f"the coding session loads about {coding} tokens, over its budget of {BUDGETS['coding']}")
    review = data["sessions"].get("review", {}).get("tokens_estimate", 0)
    if review > BUDGETS["review"]:
        problems.append(f"the reviewer loads about {review} tokens before any card, over its budget of {BUDGETS['review']}")
    note, card = largest_card(tree)
    if card > BUDGETS["card"]:
        problems.append(f"the card of {note} is about {card} tokens, over the card budget of {BUDGETS['card']}")
    return problems


def _replace_own(rel: str) -> bool:
    """What a replace keeps: `is_carrier_owned` (the legacy outbox included) and all of `proposals/` and `incoming/`."""
    return is_carrier_owned(rel) or rel.split("/")[0] in (PROPOSALS, "incoming")


def export(tree: Path, dest: Path, replace: bool = False) -> list[str]:
    """Copies this bundle's shipped files and `SHA256SUMS` into `dest`: a release as it travels.

    Never the carrier's own files (its carrier file, its proposals, `incoming/` contents, evaluation reports),
    which another repository would otherwise take as its own. Refused unless the copy verifies first.
    With `replace`, `dest` holds an older release: every file in it must be listed in its `SHA256SUMS` or be the
    carrier's own, else nothing is touched. Then the new files are written, the old release's files
    the new one lacks removed, the carrier's own kept.
    """
    problems = checksum_problems(tree)
    if problems:
        raise RefusedError(f"{tree}: does not match its SHA256SUMS ({problems[0]}); export only a verified release")
    old: set[str] = set()
    if replace:
        if not (dest / CHECKSUMS).is_file():
            raise RefusedError(f"{dest}: holds no {CHECKSUMS}; --replace refreshes only a folder that holds a release")
        old = {*read_checksums(dest), CHECKSUMS}
        # What `all_files` ignores (caches, a real `.DS_Store`) is not foreign; it is left where it is.
        seen = set(all_files(dest))
        held = [p.relative_to(dest).as_posix() for p in dest.rglob("*")
                if p.is_symlink() or (p.is_file() and p.relative_to(dest).as_posix() in seen)]
        foreign = sorted(rel for rel in held if rel not in old and not _replace_own(rel))
        if foreign:
            raise RefusedError(f"{dest}: holds files no release lists, nothing removed: {', '.join(foreign)}")
    elif dest.exists() and any(dest.iterdir()):
        raise RefusedError(f"{dest}: not empty; export into a new folder (or --replace over an older release)")
    rels = [*shipped(tree), CHECKSUMS]
    # Old names go before the copy: on a filesystem blind to case, an old name that differs from a new one only
    # in case is the same file, and removing it after the copy would remove the new one.
    for rel in sorted(old - set(rels)):
        if _replace_own(rel):
            continue
        (dest / rel).unlink(missing_ok=True)
        parent = (dest / rel).parent
        while parent != dest and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent
    for rel in rels:
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tree / rel, dest / rel)
    if replace:
        record_lineage(dest)
    return rels


# --- documentation drift: a carrier's map of documents to the paths they describe ---------------------
# A document that agents load or follow goes stale when the code it describes changes without it. Review
# misses it; this checks it from the diff, with no model (`method/prompt-context.md`, principle 16). The map
# is the carrier's own file, `docs-map.toml` at the repository's root:
#
#     [[doc]]
#     path = "docs/tools.md"            # the document
#     watches = ["src/tools/**/*.py"]   # what it describes, globs over tracked files
#     reason = "it documents every tool's flags"
#     blocks = true                      # fail a range (true) or warn (false)
#     refs = false                       # optional: skip its reference check, when it describes another repository
#
# A commit escapes a blocking rule with a `docs-unchanged: <reason>` line in its message.

DOCS_MAP = "docs-map.toml"
DOCS_ESCAPE = re.compile(r"^docs-unchanged:[ \t]*(\S.*)$", re.MULTILINE)


@dataclass(frozen=True)
class DocRule:
    doc: str
    watches: tuple[str, ...]
    reason: str
    blocks: bool
    refs: bool = True


@dataclass(frozen=True)
class Drift:
    doc: str
    blocks: bool
    changed: tuple[str, ...]  # the watched paths that changed without the document


def _path_glob(pattern: str) -> re.Pattern[str]:
    """A glob over repository paths: `**` crosses folders, `*` and `?` stay inside one."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif pattern[i] == "?":
            out, i = out + "[^/]", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + r"\Z")


def docs_rules(repo: Path) -> list[DocRule]:
    """The carrier's map, or no rules when it keeps none."""
    path = repo / DOCS_MAP
    if not path.is_file():
        return []
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        raise RefusedError(f"{path}: not valid TOML ({error})") from error
    rules = []
    for entry in data.get("doc", []):
        watches = entry.get("watches", [])
        rules.append(DocRule(str(entry.get("path", "")), tuple(watches) if isinstance(watches, list) else (str(watches),),
                             str(entry.get("reason", "")), bool(entry.get("blocks", False)), bool(entry.get("refs", True))))
    return rules


def _drifts(rules: list[DocRule], changed: set[str]) -> list[Drift]:
    found = []
    for rule in rules:
        hits = sorted(p for p in changed if any(_path_glob(g).match(p) for g in rule.watches))
        if hits and rule.doc not in changed:
            found.append(Drift(rule.doc, rule.blocks, tuple(hits)))
    return found


def _changed_in(repo: Path, rev_range: str) -> set[str]:
    """Every path a range touched, a rename counted on both sides."""
    out = git(repo, "diff", "--name-status", "-M", "-z", rev_range)
    fields = [f for f in out.split("\0") if f]
    paths, i = set(), 0
    while i < len(fields):
        status = fields[i]
        width = 2 if status[:1] in ("R", "C") else 1
        paths.update(fields[i + 1:i + 1 + width])
        i += 1 + width
    return paths


def docs_escapes(repo: Path, rev_range: str) -> list[str]:
    """The reasons the commits of a range give for leaving the documents unchanged; a bare trailer gives none."""
    messages = git(repo, "log", "--format=%B%x00", rev_range)
    return [m.group(1).strip() for body in messages.split("\0") for m in DOCS_ESCAPE.finditer(body)]


def docs_drift_range(repo: Path, rev_range: str) -> tuple[list[Drift], list[Drift]]:
    """(failures, warnings) over a range: a blocking rule whose watched paths changed without its document fails,
    unless a commit in the range says why; a warning rule warns."""
    drifts = _drifts(docs_rules(repo), _changed_in(repo, rev_range))
    escaped = bool(docs_escapes(repo, rev_range))
    return [d for d in drifts if d.blocks and not escaped], [d for d in drifts if not d.blocks or escaped]


def docs_drift_staged(repo: Path) -> list[Drift]:
    """What a commit of the staged changes would drift, as warnings: its message, and any escape, do not exist yet."""
    staged = {p for p in git(repo, "diff", "--cached", "--name-only", "-z").split("\0") if p}
    return _drifts(docs_rules(repo), staged)


def docs_map_problems(repo: Path) -> list[str]:
    """The map itself: every document exists, every glob matches a tracked file, every rule gives a reason."""
    files = _git_files(repo) or set()
    problems = []
    for rule in docs_rules(repo):
        if not (repo / rule.doc).is_file():
            problems.append(f"{DOCS_MAP}: {rule.doc}: missing")
        problems += [f"{DOCS_MAP}: {rule.doc}: {g}: matches no tracked file" for g in rule.watches
                     if not any(_path_glob(g).match(f) for f in files)]
        if not rule.reason.strip():
            problems.append(f"{DOCS_MAP}: {rule.doc}: a rule needs a reason, or it cannot be narrowed or dropped later")
    return problems


DOC_PATH = re.compile(r"`([\w.\-/]+/[\w.\-/]*\w)`")  # a backticked path with a folder in it


def docs_ref_problems(repo: Path) -> list[str]:
    """In each mapped document, a relative link or a backticked repository path that does not exist."""
    problems = []
    files = _git_files(repo) or set()
    for rule in docs_rules(repo):
        doc = repo / rule.doc
        if not doc.is_file() or not rule.refs:
            continue
        text = doc.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
            if "://" not in target and not target.startswith("mailto:") and not (doc.parent / target).exists():
                problems.append(f"{rule.doc}: links to {target}, which does not exist")
        for target in DOC_PATH.findall(text):
            if target.startswith(("http", "~", "/")) or "*" in target or re.match(r"^[A-Z][A-Z_]+/", target):
                continue  # a URL, a home path, a glob, or a placeholder such as DIR/
            bare = target.rstrip("/")
            # a path is named from a folder the document takes for granted: it exists when a tracked path ends in it
            if not any(f == bare or f.endswith("/" + bare) or f.startswith(bare + "/") or f"/{bare}/" in f"/{f}" for f in files):
                problems.append(f"{rule.doc}: names `{target}`, which is not in the repository")
    return problems


def docs_report(repo: Path, since: str = "7d") -> dict:
    """The weekly reading: each rule's triggers and escapes, with their reasons; documents whose watched paths
    changed after the document's own last commit; pairs history suggests, never added by this."""
    days = int(since.rstrip("d")) if since.rstrip("d").isdigit() else 7
    log = git(repo, "log", f"--since={days}.days", "--format=%x01%H%x00%B%x00", "--name-only", "-z")
    commits = []
    for chunk in log.split("\x01")[1:]:
        parts = chunk.split("\0")
        body, files = (parts[1] if len(parts) > 1 else ""), {p.strip("\n") for p in parts[2:] if p.strip("\n")}
        commits.append((body, files))
    rules = docs_rules(repo)
    report: dict = {"rules": {}, "stale": [], "suggested": []}
    for rule in rules:
        triggered = [(b, f) for b, f in commits if _drifts([rule], f)]
        reasons = [m.group(1).strip() for b, _ in triggered for m in DOCS_ESCAPE.finditer(b)]
        report["rules"][rule.doc] = {"triggered": len(triggered), "escapes": len(reasons), "reasons": reasons,
                                     "escape_rate": round(len(reasons) / len(triggered), 2) if triggered else 0.0}
        watched = [f for f in (_git_files(repo) or set()) if any(_path_glob(g).match(f) for g in rule.watches)]
        code = git(repo, "log", "-1", "--format=%H", "--", *watched).strip() if watched else ""
        doc = git(repo, "log", "-1", "--format=%H", "--", rule.doc).strip()
        # stale by commit order, not by clock: the document's last commit comes strictly before the code's
        if code and doc and code != doc and subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", doc, code],
                                                            capture_output=True).returncode == 0:
            report["stale"].append(rule.doc)
    mapped = {r.doc for r in rules}
    pairs: dict[tuple[str, str], int] = {}
    for _, files in commits:
        for doc in files & mapped:
            for other in files - mapped:
                pairs[(doc, other)] = pairs.get((doc, other), 0) + 1
    report["suggested"] = sorted(([d, o, n] for (d, o), n in pairs.items() if n >= 2), key=lambda r: -r[2])[:10]
    return report


# --- a shell command that only reads -----------------------------------------------------------------
# Moved here from the trigger eval in 0.0.30 so the researcher agent's hook and the eval share one classifier,
# reviewed adversarially twice (`meta/reviews/2026-10-07-trigger-eval-adversarial.md` in the home).

# A shell command runs only when it reads: no redirection, chaining, substitution, nor a tool that writes.
READ_ONLY = re.compile(r"^(ls|cat|head|tail|wc|find|grep|rg|pwd|echo|git (status|log|diff|show|ls-files)|git branch( (--list|-a|-r|-v|-vv|--show-current))*$|git remote( (-v|--verbose))?$|git stash list|sort)(\s|$)")
# Flags of an allowed reader that write or run another program, matched also when a long one is abbreviated:
# find's -exec*, -ok*, -delete and -f* (-fprint, -fprintf, -fls); rg's --pre, --hostname-bin and --search-zip (and
# -z); sort's -o, --output and --compress-program; git's --output, --ext-diff and --textconv; tail's -f and -F,
# which never end. Two reviews on 2026-10-07 found these holes.
WRITING_SHORT = re.compile(r"-(exec\w*|ok\w*|delete|fprint\w*|fls)")  # find's, checked on find only
WRITING_LONG = ("output", "pre", "hostname-bin", "search-zip", "compress-program", "ext-diff", "textconv")
SHORT_BY_COMMAND = {"rg": "z", "sort": "o", "tail": "fF"}  # short flags dangerous only for that reader
LONG_BY_COMMAND = {"tail": ("follow", "retry")}  # long ones, by any prefix
# Reads may be chained or piped, as sessions look with compound commands (stage 2, 2026-10-07); each part must read.
SEPARATORS = {"&&", "||", ";", "|"}
QUIET = {"2>&1", "2>/dev/null", ">/dev/null", "1>/dev/null", "&>/dev/null"}  # the error stream merged or dropped


def shell_words(command: str) -> list[str] | None:
    """The command split as the shell would split it, quotes removed, operators as words of their own; None when
    the shell would expand or substitute something first (`$`, a backtick, braces outside single quotes), or when
    a quote is left open. Globs (`*`, `?`, `[`) stay: they only name files, and the fixture holds no file named
    like a flag. A `#` is a plain character, so a comment can never hide what follows it."""
    words, word, quote, started, i = [], "", None, False, 0
    while i < len(command):
        ch = command[i]
        if quote == "'":
            if ch == "'":
                quote = None
            else:
                word += ch
        elif quote == '"':
            if ch == '"':
                quote = None
            elif ch in "$`":
                return None
            elif ch == "\\" and i + 1 < len(command):
                i += 1
                word += command[i]
            else:
                word += ch
        elif ch in "'\"":
            quote, started = ch, True
        elif ch in "$`{}":
            return None
        elif ch == "\\":
            if i + 1 >= len(command):
                return None
            i += 1
            word += command[i]
            started = True
        elif ch in " \t":  # bash splits on these only
            if started:
                words.append(word)
            word, started = "", False
        elif ch in ";&|<>()":
            if started:
                words.append(word)
            run = ch
            while i + 1 < len(command) and command[i + 1] in ";&|<>()":
                i += 1
                run += command[i]
            words.append("\0" + run)  # an operator, marked so a quoted ";" is never one
            word, started = "", False
        else:
            word += ch
            started = True
        i += 1
    if quote:
        return None
    if started:
        words.append(word)
    return words


def _writes(segment: list[str]) -> bool:
    """Whether one reader's arguments hold a flag that writes, runs another program, or never ends."""
    for token in segment[1:]:
        if token.startswith("--"):
            name = token[2:].split("=", 1)[0]
            if name and any(option.startswith(name) for option in WRITING_LONG + LONG_BY_COMMAND.get(segment[0], ())):
                return True
        elif segment[0] == "find" and WRITING_SHORT.fullmatch(token):
            return True
        elif token.startswith("-") and set(token[1:]) & set(SHORT_BY_COMMAND.get(segment[0], "")):
            return True
    return False


def command_segments(command: str) -> list[list[str]] | None:
    """The simple commands a shell line chains with `&&`, `||`, `;` or `|`, as words, the error stream's merging or
    dropping folded away; None when it holds anything else: a redirection, an expansion or substitution, a
    subshell, a background job or a line break."""
    if not command.strip() or any(mark in command for mark in ("\n", "\r", "\0")):
        return None
    words = shell_words(command.strip())
    if words is None:
        return None
    joined: list[str] = []  # the error stream merged or dropped, as one quiet word
    k = 0
    while k < len(words):
        fd = words[k] if words[k] in ("1", "2") and k + 1 < len(words) and words[k + 1].startswith("\0") else ""
        op, target = (words[k + 1], words[k + 2:k + 3]) if fd else (words[k], words[k + 1:k + 2])
        if op.startswith("\0") and target and not target[0].startswith("\0") and fd + op[1:] + target[0] in QUIET:
            joined.append("\0quiet")
            k += 3 if fd else 2
            continue
        joined.append(words[k])
        k += 1
    segments, current = [], []
    for w in joined:
        if w == "\0quiet":
            continue
        if w.startswith("\0"):
            if w[1:] not in SEPARATORS:
                return None  # a redirection, a subshell or a background job
            segments.append(current)
            current = []
        else:
            current.append(w)
    segments.append(current)
    return [s[:1] + s[3:] if s[:2] == ["git", "-C"] and len(s) > 3 else s for s in segments]  # git -C DIR reads


def _reads(segment: list[str]) -> bool:
    return bool(segment) and bool(READ_ONLY.match(" ".join(segment))) and not _writes(segment)


def read_only(command: str) -> bool:
    """A shell command that only reads the repository, run so a session may look before it chooses: one read, or
    reads joined by `&&`, `||`, `;` or `|`, with the error stream merged or dropped at most. Any other redirection,
    an expansion or substitution, a background job or a line break refuses the whole command."""
    segments = command_segments(command)
    return segments is not None and all(_reads(segment) for segment in segments)


# The researcher agent's shell: a read, or `curl` fetching a page whole into a temporary folder outside the repository
# (a summarising fetch once contradicted the text it summarised). Its own hook enforces it (`agents/researcher.md`).
CURL_FLAGS = {"-s", "-S", "-L", "-f", "-I", "--silent", "--show-error", "--location", "--fail", "--head", "--compressed",
              "--create-dirs"}  # the folders made are the output's, checked to be in the scratch
CURL_VALUED = {"-A", "--user-agent", "-m", "--max-time", "--retry"}


RESEARCH_REFUSAL = (
    "researcher: refused. Only reads, and `curl` into a scratch folder outside the repository, run here.\n"
    "  Scratch folders: {roots}\n"
    "  Shape: one `curl` per segment, `-o` under a scratch folder, joined by `&&`, `||`, `;` or `|`;\n"
    "  no variables, loops or `cd`.")


def scratch_roots(repo: Path) -> list[Path]:
    """The system temporary folder, then `$CLAUDE_JOB_DIR/tmp` when the variable is absolute and its `tmp` exists, outside the repository and
    neither the home folder nor above it."""
    roots = [Path(tempfile.gettempdir()).resolve()]
    job = os.environ.get("CLAUDE_JOB_DIR")
    if job and Path(job).is_absolute():
        extra, repo, home = (Path(job) / "tmp").resolve(), repo.resolve(), Path.home().resolve()
        broad = extra == home or extra in home.parents  # the filesystem root, the home folder, or above it
        if extra.is_dir() and not broad and repo not in (extra, *extra.parents) and extra not in repo.parents:
            roots.append(extra)
    return roots


def _curl_into_scratch(segment: list[str], repo: Path) -> bool:
    if segment[:1] != ["curl"]:
        return False
    scratch = scratch_roots(repo)
    urls, i = 0, 1
    while i < len(segment):
        token = segment[i]
        if token in ("-o", "--output") or token.startswith("--output="):
            target = token.split("=", 1)[1] if "=" in token else (segment[i + 1] if i + 1 < len(segment) else "")
            i += 1 if "=" in token else 2
            path = Path(target).expanduser().resolve()
            if not target or not any(root in path.parents for root in scratch) or repo.resolve() in (path, *path.parents):
                return False
            continue
        if token in CURL_VALUED:
            i += 2
            continue
        if token in CURL_FLAGS or (re.fullmatch(r"-[sSLfI]+", token) is not None):
            i += 1
            continue
        if re.match(r"^https?://", token):
            urls, i = urls + 1, i + 1
            continue
        return False  # any other flag: data to send, a config file, an upload, a name taken from the URL
    return urls >= 1


def research_allowed(command: str, repo: Path) -> bool:
    """Whether the researcher's hook lets a shell command run: every part reads, or fetches into the scratch."""
    segments = command_segments(command)
    return segments is not None and all(_reads(s) or _curl_into_scratch(s, repo) for s in segments)


# --- lookup: the index's rows a change matches --------------------------------------------------------
# Reading the whole index costs a session several thousand tokens on every later turn; a change usually needs one
# to three of its rows. `bundle.py lookup` ranks the *By what you are about to do* rows by a change's words, files
# or diff, against each row, its card and the note's `cues` (what such a change would contain). It prints the rows
# and says where the index is when nothing matches; the wiring decides when to trust it (0.0.30, behind a gate).

LOOKUP_STOP = set("""a an the and or of to in on for with by from as at is are be been being it its this that these
those which who what when where how why not no do does did done any all each every some such than then there their
them they you your we our us can could would should will may might must one two more most less only own same so very
just into out over under up down off about again once here both few other too now if else because while during before
after above below between through until make makes made add adds added use uses used using new also way like via per
get gets set sets let take takes""".split())

# The router declines on a second signal that is not the score (`d-5ed7e8-8adf4d`): the winning row must share at
# least this many *distinct* terms with the request. A count of shared terms does not move with the index's size or
# with inverse document frequency, so it crosses corpora, which is where an absolute score floor failed and was
# withdrawn the hour it was written. Measured 2026-11-30 over thirty real changes against fifty-three cards: the
# winning row shared four distinct terms at the least and ten at the median, while a recipe, a weather report and a
# train timetable shared one or none.
# A short request has no four terms to share, so the minimum is never more than a quarter of what the request
# itself brings, and never less than two. Measured the same day on the same index: over one-line requests the
# winning row shared one to six distinct terms while a recipe, a weather report, a timetable and a delayed flight
# shared one or none; a flat four would have declined eight real requests in ten. This lowers the bar for a short
# request only - a diff still has to clear four - so it leaves the measurement above untouched.
LOOKUP_TERMS = 4          # `d-5ed7e8-8adf4d`, the owner's
LOOKUP_TERMS_MIN = 2      # `d-5ed7e8-a0e5ea`, the agent's, unconfirmed
LOOKUP_TERMS_SHARE = 0.25  # the same row; a short request is asked for a quarter of what it brings


def _stem(word: str) -> str:
    for suffix in ("ingly", "edly", "ing", "ers", "ies", "ied", "ed", "es", "er", "ly", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)] + ("y" if suffix in ("ies", "ied") else "")
    return word


# The index is written in English; a request typed in another language shares none of its words, and the router
# declined every one (`d-5ed7e8-ed5b44`, measured 2026-12-08 on the owner's own requests). A short glossary carries
# the common working words of Spanish, the language this bundle's owners type most, to the index's terms; what it
# does not reach, the hook's hint sends to an English lookup. Accents are folded first.
LOOKUP_GLOSSARY = {w: e for line in """
borrar:remove eliminar:remove quitar:remove limpiar:clean agregar:add anadir:add crear:create escribir:write
leer:read guardar:store almacenar:store cambiar:change modificar:change editar:edit corregir:fix arreglar:fix
reparar:fix probar:test prueba:test pruebas:test verificar:verify revisar:review revision:review comprobar:check
chequeo:check publicar:publish publicados:pushed publicado:pushed subir:push empujar:push desplegar:deploy
despliegue:deploy lanzar:launch ejecutar:run correr:run reproducir:reproduce migrar:migrate migracion:migration
copiar:copy mover:move renombrar:rename fusionar:merge mezclar:merge rama:branch ramas:branch historial:history
reescribir:rewrite linea:line lineas:line atribucion:attribution archivo:file archivos:file carpeta:folder
repositorio:repository clave:key claves:key secreto:secret secretos:secret credencial:credential credenciales:credential
contrasena:password cache:cache token:token sesion:session usuario:user usuarios:user cliente:client servidor:server
base:database datos:data esquema:schema tabla:table consulta:query indice:index fecha:date hora:time zona:zone
dinero:money moneda:currency pago:payment pagos:payment precio:price reintento:retry reintentar:retry cola:queue
mensaje:message notificacion:notification correo:email registro:log registros:log error:error errores:error
fallo:failure falla:failure depurar:debug diagnosticar:diagnose medir:measure medicion:measurement
rendimiento:performance lento:slow memoria:memory hilo:thread concurrencia:concurrency bloqueo:lock
integracion:integration continua:continuous compilar:build construir:build dependencia:dependency
dependencias:dependency paquete:package version:version actualizar:update actualizacion:update configuracion:config
ajuste:setting ajustes:settings permiso:permission permisos:permission entrada:input salida:output pantalla:screen
boton:button formulario:form texto:text traducir:translate idioma:language agente:agent agentes:agent delegar:delegate
plan:plan tarea:task tareas:task decision:decision decisiones:decision documento:document documentacion:documentation
guardia:guard hook:hook regla:rule reglas:rule informe:report auditoria:audit privado:private privacidad:privacy
seguridad:security dispositivo:device produccion:production entorno:environment contenedor:container
script:script herramienta:tool comando:command valor:value valores:value numero:number cifra:figure formato:format
""".split() for w, e in [line.split(":", 1)]}
LOOKUP_STOP_ES = set("""el la los las un una unos unas de del al y o u en con por para que como cuando donde
porque pero sin sobre entre hasta desde este esta estos estas ese esa eso esto lo le les se su sus mi mis tu ya no
si es son ser fue hay muy mas menos todo todos toda todas otro otra antes despues luego aqui alli puede pueden""".split())


def _fold(text: str) -> str:
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")


def _lookup_tokens(text: str, request: bool = False) -> list[str]:
    """The terms of a text, accents folded; a request's Spanish words are carried to the index's terms first, which
    the index's own English text never is (a card's "base rate" stays a base)."""
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", _fold(text))  # accents folded, camelCase splits
    words = [m.lower() for m in re.findall(r"[A-Za-z][A-Za-z0-9]*", text.replace("_", " "))]
    if request:
        words = [LOOKUP_GLOSSARY.get(w, w) for w in words if w not in LOOKUP_STOP_ES]
    return [_stem(w) for w in words if w not in LOOKUP_STOP and len(w) >= 3]


def lookup_language_hint(text: str) -> str:
    """One line for a request mostly in another language than the index, telling how to consult it in English."""
    words = [w.lower() for w in re.findall(r"[A-Za-z]{2,}", _fold(text))]
    spanish = [w for w in words if w in LOOKUP_STOP_ES and w not in LOOKUP_STOP and w not in ("no", "son", "sin", "con")]
    if len(words) < 3 or len(spanish) < max(2, len(words) // 6):
        return ""
    return ("The bundle's index is in English and matched nothing in this request: before acting, run "
            "`bundle.py lookup \"<the request in English>\"` and read the card it names, if any.")


@dataclass(frozen=True)
class LookupHit:
    slug: str
    do: str
    card: str
    wrong_when: str
    score: float


def _bm25(docs: list[list[str]]) -> tuple[list[collections.Counter], list[int], float, dict[str, float]]:
    counts = [collections.Counter(d) for d in docs]
    lengths = [len(d) for d in docs]
    df = collections.Counter(w for c in counts for w in c)
    n = len(docs)
    return counts, lengths, (sum(lengths) / n if n else 0.0), {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}


def _topic_rows(tree: Path) -> list[tuple[str, str, str, str]]:
    """The topic documents as rows the router can rank: what they are loaded for, and where they are.

    A topic document carries no *wrong when* clause — that belongs to a card — so the slot is empty and
    the command prints nothing for it. What stands in for the index's *do* is the document's own
    `Load it when ...` sentence, which is the trigger it was written with.
    """
    rows: list[tuple[str, str, str, str]] = []
    for path in sorted((tree / TOPICS_DIR).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not (m := re.search(r"^(Load it when .+?)(?:\n\n|\Z)", text, re.M | re.S)):
            continue
        rows.append((" ".join(m.group(1).split()), path.stem, f"{TOPICS_DIR}/{path.name}", ""))
    return rows


def lookup(tree: Path, text: str, top: int = 3, floor: float = 0.5) -> list[LookupHit]:
    """The rows a change matches, best first, at most `top`, dropping hits under `floor` of the best.

    The corpus is the index's *By what you are about to do* rows **and the topic documents**
    (`d-5ed7e8-16523a`): the topic documents are the only material in the method designed to be read at
    the moment of use, and nothing else delivers them. Skills stay out, because the host already routes
    them by the descriptions every session loads.

    It declines — returns nothing — when the winning row shares fewer than `LOOKUP_TERMS` distinct terms
    with the request (`d-5ed7e8-8adf4d`). The reviewer reads the whole index on that path
    (`d-5ed7e8-3f3016`); the index is what it falls back to, not a guess.
    """
    index = (tree / "knowledge/INDEX.md").read_text(encoding="utf-8")
    section = index.split("## By what you are about to do", 1)[-1].split("\n## ", 1)[0]
    rows = [(do, slug, "knowledge/" + rel, wrong) for do, slug, rel, wrong
            in (m.groups() for m in re.finditer(r"^\| (.+?) \| \[([^\]]+)\]\((cards/[^)]+)\)[^|]*\| (.+?) \|$", section, re.M))]
    rows += _topic_rows(tree)
    if not rows:
        return []
    def cues(slug: str) -> list[str]:
        for state in ("active", "review"):
            path = tree / f"{NOTES}/{state}/{slug}.md"
            if path.is_file():
                try:
                    return list(read_frontmatter(path.read_text(encoding="utf-8"))[0].get("cues") or [])
                except FrontmatterError:
                    return []
        return []
    def card(rel: str) -> str:
        path = tree / rel
        if not path.is_file():
            return ""
        text = path.read_text(encoding="utf-8")
        if rel.startswith(TOPICS_DIR):
            return text.split("\n## ", 1)[0]  # the header block, which is the topic's own trigger text
        return " ".join(re.findall(r"\*\*(?:Claim|Applies if|Not when|Check)\.\*\* (.+)", text))
    layers = [(_bm25([_lookup_tokens(do + " " + wrong) for do, _, _, wrong in rows]), 1.0),
              (_bm25([_lookup_tokens(card(rel)) for _, _, rel, _ in rows]), 0.6),
              (_bm25([_lookup_tokens(" ".join(cues(slug))) for _, slug, _, _ in rows]), 1.0)]
    query = collections.Counter(_lookup_tokens(text, request=True))
    best: dict[str, tuple[float, int]] = {}
    for i, (_, slug, _, _) in enumerate(rows):
        score = 0.0
        for (counts, lengths, avg, idf), weight in layers:
            for word, qf in query.items():
                if word in counts[i]:
                    f = counts[i][word]
                    score += weight * idf[word] * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * lengths[i] / avg)) * min(qf, 3) ** 0.5
        if slug not in best or score > best[slug][0]:
            best[slug] = (score, i)
    ranked = sorted(best.values(), key=lambda pair: -pair[0])
    if not ranked or ranked[0][0] <= 0:
        return []
    won = ranked[0][1]
    shared = {word for word in query
              if any(word in counts[won] for (counts, _, _, _), _ in layers)}
    need = min(LOOKUP_TERMS, max(LOOKUP_TERMS_MIN, round(LOOKUP_TERMS_SHARE * len(query))))
    if len(shared) < need:
        return []
    return [LookupHit(rows[i][1], rows[i][0], rows[i][2], rows[i][3], round(s, 2))
            for s, i in ranked[:top] if s >= floor * ranked[0][0]]


def lookup_query(text: str = "", files: list[Path] | None = None, diff: str | None = None) -> str:
    """A change as words: its description, its files' names and contents, a diff with changed lines counted twice."""
    parts = [text]
    for path in files or []:
        parts.append(path.name + " " + (path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""))
    for line in (diff or "").split("\n"):
        changed = line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
        parts.append(line[1:] + " " + line[1:] if changed else line[4:] if line.startswith(("+++", "---")) else line)
    return "\n".join(parts)


# --- documentation: the meaning an edit must keep, and the mechanical rules ----------------------------------
# The documentation skill (`method/skills/edit-docs`, `d-5ed7e8-3a85e8`) edits by levels; what it must never change
# is checked here, standard library only. `docs fingerprint` compares what carries meaning before and after an edit;
# `docs lint` the rules a script can decide. A dependency may build or show documentation, never run these checks.

DOCS_CAPS = re.compile(r"\b(?:MUST NOT|SHALL NOT|SHOULD NOT|NOT RECOMMENDED|MUST|SHALL|SHOULD|MAY|REQUIRED|RECOMMENDED|OPTIONAL)\b")
DOCS_LOWER = re.compile(r"\b(?:must|shall|should|may)\b")
DOCS_LOGIC = re.compile(r"\b(?:not|never|only|all|any|except|unless|at least|at most|before|after|no|none|every|each)\b", re.I)
DOCS_NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,:]\d+)*(?:\s?(?:%|[A-Za-zµ]+\b))?")
DOCS_LINK = re.compile(r"(!?)\[([^\]]*)\]\(\s*<?([^()\s<>]+)>?(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
DOCS_HEADING = re.compile(r"^(#{1,6})(?:[ \t]+(.*?))?[ \t]*#*[ \t]*$")
DOCS_VAGUE_LINK = {"click here", "here", "this", "this document", "this link", "link", "this page", "read more", "more"}


def _docs_parts(text: str) -> tuple[list[str], list[str], list[str]]:
    """(prose lines with inline code removed, fenced blocks, inline code spans)."""
    lines = text.split("\n")
    prose_mask, prose, fences, current = _prose(lines), [], [], None
    for line, is_prose in zip(lines, prose_mask):
        if is_prose:
            if current is not None:
                fences.append("\n".join(current[1:]))
                current = None
            prose.append(line)
        else:
            current = (current or []) + [line]
            prose.append("")
    if current is not None:
        fences.append("\n".join(current[1:]))
    spans = [m.group(0).strip("`").strip() for line in prose for m in INLINE_CODE.finditer(line)]
    return [INLINE_CODE.sub(" ", line) for line in prose], fences, spans


def _docs_front_matter(lines: list[str]) -> int:
    """How many leading lines are YAML front matter (0 when none)."""
    if lines and lines[0].strip() == "---":
        end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() in ("---", "...")), None)
        return end + 1 if end else 0
    return 0


def docs_fingerprint(text: str) -> dict[str, Counter]:
    prose, fences, spans = _docs_parts(text)
    lines = [re.sub(r"<!--.*?-->", " ", line) for line in prose]
    words = re.sub(r"\b(\w+)n't\b", r"\1 not", re.sub(r"\bcannot\b", "can not", "\n".join(lines), flags=re.I), flags=re.I)
    flat = re.sub(r"\s+", " ", words)
    placed = [f"{word} in sentence {i}" for i, s in enumerate(re.split(r"(?<=[.!?])\s+|\n\s*\n", words), 1)
              for word in DOCS_CAPS.findall(s)]
    chains, current, prev = [], [], ""
    for line in lines:  # one chain per list, blank lines inside it kept (a loose list); a list restarting at 1 or
        # a paragraph ends it; a step is known by its first three words, so a copy edit is no reorder
        m = re.match(r"^(\s*)(\d+)[.)]\s+(.*)", line)
        if m and not m.group(1):
            if m.group(2) == "1" and current and prev != "1":  # every item "1." is one list (lazy numbering)
                chains.append(current)
                current = []
            current.append(" ".join(re.findall(r"\w+", m.group(3).lower())[:3]))
            prev = m.group(2)
        elif line.strip() and not line.startswith((" ", "\t")):
            if current:
                chains.append(current)
            current, prev = [], ""
    if current:
        chains.append(current)
    links = [m.group(3) for line in prose for m in DOCS_LINK.finditer(line)]
    links += [m.group(1) for line in prose for m in re.finditer(r"^\s*\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)", line)]
    links += [m.group(1) for line in prose for m in re.finditer(r"<([a-z][a-z0-9+.-]*://[^>\s]+)>", line)]
    return {
        "normative words in capitals": Counter(DOCS_CAPS.findall(words)),
        "which sentence holds each normative word in capitals": Counter(placed),
        DOCS_ORDER: Counter(" → ".join(chain) for chain in chains),
        "normative words in lower case": Counter(DOCS_LOWER.findall(words)),
        "negations and quantifiers": Counter(m.lower() for m in DOCS_LOGIC.findall(words)),
        "numbers": Counter(DOCS_NUMBER.findall(DOCS_LINK.sub(lambda m: m.group(2), flat))),
        "code blocks": Counter(hashlib.sha256(f.encode()).hexdigest()[:10] + " " + (f.strip().split("\n")[0][:40]) for f in fences),
        "inline code": Counter(spans),
        "links": Counter(links),
        "headings": Counter((m.group(1) + " " + (m.group(2) or "")) for line in prose if (m := DOCS_HEADING.match(line))),
        "record ids": Counter(RECORD_ID.findall(text)),
    }


DOCS_ORDER = "the order of numbered steps"


def docs_compare(old: str, new: str) -> tuple[list[str], list[str]]:
    """(differences that carry meaning, warnings)."""
    before, after = docs_fingerprint(old), docs_fingerprint(new)
    problems, warnings = [], []
    for key in before:
        lost, gained = before[key] - after[key], after[key] - before[key]
        if lost or gained:
            show = lambda c: ", ".join(f"{k!r}" + (f" ×{n}" if n > 1 else "") for k, n in sorted(c.items()))
            # A step order is read by a heuristic, so it warns and never fails: the diff's reader decides (`d-5ed7e8-a63064`).
            (warnings if key == DOCS_ORDER else problems).append(f"{key}{' may have changed, read the diff' if key == DOCS_ORDER else ''}: " + "; ".join(part for part in (f"lost {show(lost)}" if lost else "",
                                                                      f"gained {show(gained)}" if gained else "") if part))
    if old.strip() and len(new.strip()) < 0.8 * len(old.strip()):
        warnings.append(f"the new text is {100 - round(100 * len(new.strip()) / len(old.strip()))}% shorter: read the diff "
                        "for a dropped constraint, caveat or example")
    return problems, warnings


def _docs_slug(heading: str) -> str:
    """The anchor a forge gives a heading: lower case, punctuation dropped, spaces to hyphens."""
    text = re.sub(r"[`*~]", "", INLINE_CODE.sub(lambda m: m.group(0).strip("`"), heading)).strip().lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", text))


def _docs_setext(lines: list[str], mask: list[bool]) -> list[str]:
    """The lines with each setext heading (a paragraph line underlined by === or ---) written as `#`/`##`, the
    underline blanked, so every rule reads one heading form; line numbers are kept."""
    out = list(lines)
    for i in range(len(out) - 1):
        under = re.fullmatch(r" {0,3}(=+|-+)\s*", out[i + 1])
        if (under and mask[i] and mask[i + 1] and out[i].strip() and (i == 0 or not out[i - 1].strip())
                and not re.match(r"\s*(?:#|[-*+>|<]|\d+[.)]\s)| {4}|\t", out[i])):
            out[i] = ("# " if under.group(1)[0] == "=" else "## ") + out[i].strip()
            out[i + 1] = ""
    return out


def _docs_anchors(path: Path) -> set[str]:
    lines = path.read_text(encoding="utf-8").split("\n") if path.is_file() else []
    start = _docs_front_matter(lines)
    seen: Counter = Counter()
    anchors = set()
    mask = _prose(lines[start:])
    for line, is_prose in zip(_docs_setext(lines[start:], mask), mask):
        if not is_prose:
            continue
        line = re.sub(r"<!--.*?-->", "", line)
        if (m := DOCS_HEADING.match(line)) and m.group(2):
            slug = _docs_slug(m.group(2))
            anchors.add(slug if not seen[slug] else f"{slug}-{seen[slug]}")
            seen[slug] += 1
    return anchors


def docs_lint(path: Path) -> tuple[list[str], list[str]]:
    """(problems, warnings) of the mechanical rules over one Markdown file."""
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    start = _docs_front_matter(lines)
    mask = [False] * start + _prose(lines[start:])
    lines = _docs_setext(lines, mask)
    problems, warnings, level, h1, texts = [], [], 0, 0, {}
    for n, (line, is_prose) in enumerate(zip(lines, mask), 1):
        where = f"{path.name}:{n}"
        if n <= start:
            continue
        if FENCE.match(line) and not is_prose and (n == start + 1 or mask[n - 2]):
            if not line.strip().lstrip("`~").strip():
                warnings.append(f"{where}: a fenced block with no language")
        if not is_prose:
            continue
        if line != line.rstrip() and not re.search(r"\S  $", line):
            warnings.append(f"{where}: trailing whitespace")
        bare = re.sub(r"<!--.*?-->", "", INLINE_CODE.sub(" ", line))
        if m := DOCS_HEADING.match(re.sub(r"<!--.*?-->", "", line)):
            depth, title = len(m.group(1)), (m.group(2) or "").strip()
            if not title:
                problems.append(f"{where}: an empty heading")
            elif title[-1] in ".:;!,":
                problems.append(f"{where}: a heading ends in punctuation ({title[-1]})")
            if depth == 1:
                h1 += 1
                if h1 == 2:
                    problems.append(f"{where}: more than one level-1 heading")
            elif level and depth > level + 1:
                problems.append(f"{where}: the heading skips from level {level} to {depth}")
            level = depth
        plain = re.sub(r"<!--.*?-->", "", line)
        code = [s.span() for s in INLINE_CODE.finditer(plain)]
        for m in DOCS_LINK.finditer(plain):
            if any(a <= m.start() < b for a, b in code):
                continue
            image, label, target = m.group(1), m.group(2).strip(), m.group(3)
            if image and not label:
                problems.append(f"{where}: an image with no alt text ({target})")
            if not image:
                if label.lower() in DOCS_VAGUE_LINK or re.match(r"^https?://", label):
                    problems.append(f"{where}: the link text {label!r} says nothing of where it goes")
                if texts.setdefault(label.lower(), target) != target:
                    warnings.append(f"{where}: the same text {label!r} links to two targets; a reader cannot tell them apart")
            file, _, anchor = target.partition("#")
            if re.match(r"^[a-z][a-z0-9+.-]*:", file):
                continue
            dest = (path.parent / file) if file else path
            if file and not dest.exists():
                problems.append(f"{where}: the link to {file} resolves to nothing")
            elif anchor and dest.suffix == ".md" and anchor not in _docs_anchors(dest):
                problems.append(f"{where}: #{anchor} is no heading of {dest.name}")
        for m in re.finditer(r"(?<![(<\[\"'=])\bhttps?://[^\s)>\]\"']+", DOCS_LINK.sub(" ", bare)):
            warnings.append(f"{where}: a bare URL ({m.group(0)}); give it link text")
        if re.search(r"\b(?:etc\.|and so on)", bare):
            warnings.append(f"{where}: a list that ends in 'etc.' or 'and so on' says less than it seems")
    if text and not text.endswith("\n"):
        problems.append(f"{path.name}: no newline at the end")
    return problems, warnings


# --- the plan page ---------------------------------------------------------------------------------------------
# A plan's state is shown to the owner as a page generated from the plan file, never written by hand
# (`d-5ed7e8-09facc`): `method/templates/plan.md` fixes the sections, `method/templates/plan-page.html` the layout,
# both anonymised from a page one carrier's agent first wrote by hand. Standard library only.

PLAN_SECTIONS = ("The question now", "Where we are", "Device runs", "Milestones", "Running now", "The owner's",
                 "Needs, risks and the fresh read", "Tasks")
PLAN_PLACEHOLDER = re.compile(r"YYYY-MM-DD|<[a-z][^<>\n]* [^<>\n]*>")
PLAN_STATES = {"done": "done", "approved": "done", "merged": "done", "landed": "done", "passed": "done",
               "running": "run", "active": "run", "in review": "run", "in progress": "run", "reviewing": "run",
               "review": "run", "now": "run", "in your": "done",
               "blocked": "bad", "failed": "bad", "broken": "bad", "red": "bad"}


def _plan_state(text: str) -> str:
    """The class of a state cell, read from its first words only: the template's states and their synonyms."""
    words = re.findall(r"[a-z]+", text.lower())
    return PLAN_STATES.get(" ".join(words[:2]), PLAN_STATES.get(words[0] if words else "", "wait"))


def _plan_inline(text: str) -> str:
    """Escaped text with `code` and **bold**; bold may span code, never reaches inside it."""
    codes: list[str] = []

    def hold(m: re.Match) -> str:
        codes.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"
    out = html.escape(re.sub(r"`([^`]+)`", hold, text.replace("\x00", "")), quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], out)


def _plan_num(cell: str) -> float | None:
    m = re.fullmatch(r"~?\s*(\d+(?:[.,]\d+)?)\s*\w*", cell.strip())
    return float(m.group(1).replace(",", ".")) if m else None


def _plan_fmt(value: float) -> str:
    return str(int(value)) if value == int(value) else f"{value:.1f}"


def _plan_blocks(lines: list[str]) -> list[tuple[str, list[str]]]:
    """('p'|'ul'|'ol'|'table'|'h3'|'pre', lines) runs of a section's body.

    Two shapes the method asks a plan to carry were destroyed by reading one line at a time, and both
    were found by rendering a plan rather than by any test (2026-11-30): a **fenced block** was split
    into paragraphs, so the `# lanes` TOML block that `lanes` requires came out with its globs as bold;
    and a **bullet wrapped over two lines** became an item plus a stray paragraph, which is what every
    wrapped line in a plan written to the line length the rest of the repository uses looks like.
    """
    blocks: list[tuple[str, list[str]]] = []
    fence = False
    for line in lines:
        if line.lstrip().startswith("```"):
            if fence:
                fence = False
                blocks.append(("", []))  # close it: what follows is its own block
            else:
                fence = True
                blocks.append(("pre", []))
            continue
        if fence:
            blocks[-1][1].append(line)
            continue
        kind = ("" if not line.strip() else "h3" if line.startswith("### ") else "table" if line.lstrip().startswith("|")
                else "ul" if re.match(r"^\s*[-*] ", line) else "ol" if re.match(r"^\s*\d+\. ", line) else "p")
        # A plain line under an open list continues its last item; only a blank line ends the list.
        if kind == "p" and blocks and blocks[-1][0] in ("ul", "ol") and blocks[-1][1]:
            blocks[-1][1][-1] += " " + line.strip()
            continue
        if not kind:
            blocks.append(("", []))
        elif blocks and blocks[-1][0] == kind and kind != "h3":
            blocks[-1][1].append(line)
        else:
            blocks.append((kind, [line]))
    return [b for b in blocks if b[0] and b[1]]


def _plan_items(lines: list[str]) -> list[str]:
    return [re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line) for line in lines]


PLAN_NOTHING = {"", "-", "—", "–", "none", "nothing"}


PLAN_QUESTION = re.compile(r"\bquestion:\s*(.+)$", re.I | re.S)


def _plan_split_question(cell: str) -> tuple[str, str]:
    """(what the cell says about tasks, the parked question or ""), from one *Waits on* cell.

    The question runs to the end of the cell, so it may hold commas and the word *and* without being cut
    into task references; whatever precedes it is still parsed as tasks. A review of 2026-12-22 found the
    first version anchored at the cell's start, which made `2, question: X` validate the 2 but never list
    the question, and `question: X, 2` swallow the 2 entirely.
    """
    m = PLAN_QUESTION.search(cell)
    if not m:
        return cell, ""
    return cell[:m.start()].rstrip().rstrip(",;"), m.group(1).strip()


def plan_parked(head: list[str], body: list[list[str]]) -> list[tuple[str, str]]:
    """(task number, the question) for every task waiting on a parked question rather than on another task.

    A run that parks a question and goes on must be able to say, from the plan alone, which task the answer
    unblocks (`d-5ed7e8-c8b0f1`): a *Waits on* cell reading `question: ...` says so, and the page lists them
    apart from the tasks waiting on other tasks, which land on their own.
    """
    col = {name.split(" (")[0].rstrip(".").lower(): i for i, name in enumerate(head)}
    if "waits on" not in col or "#" not in col:
        return []
    w, n = col["waits on"], col["#"]
    out = []
    for row in body:
        if len(row) > max(w, n):
            _, question = _plan_split_question(row[w])
            if question:
                out.append((row[n].strip().lstrip("#"), question))
    return out


def _plan_waits(head: list[str], body: list[list[str]]) -> tuple[list[str], list[str]]:
    """(problems, tasks ready to launch) of a tasks table's *Waits on* column (p-2787bdee2a, step 1 of a continue).

    A cell names task numbers (`2`, `#2, #3`) or a gate the owner holds, in words. A waiting or blocked task that
    names nothing, or a number that is no row of its table, is a problem; a task whose named tasks are all done is
    ready, so a run relaunches it the moment its blocker lands. A gate is never read as landed: the owner says so.
    """
    col = {name.split(" (")[0].rstrip(".").lower(): i for i, name in enumerate(head)}
    if "waits on" not in col or "state" not in col or "#" not in col:
        return [], []
    w, s, n = col["waits on"], col["state"], col["#"]
    rows = {r[n].strip().lstrip("#"): r for r in body if len(r) > max(w, s, n)}
    problems, ready = [], []
    for number, row in rows.items():
        state = (re.findall(r"[a-z]+", row[s].lower()) or [""])[0]
        # a parked question runs to the end of the cell and is one token, whatever punctuation it holds;
        # anything before it is still read as the tasks this one waits on.
        tasks_part, question = _plan_split_question(row[w].strip())
        tokens = [t.strip() for t in re.split(r"[,;]|\band\b", tasks_part) if t.strip().lower() not in PLAN_NOTHING]
        if question:
            tokens.append(f"question: {question}")
        refs = [m.group(1) for t in tokens if (m := re.fullmatch(r"(?:task\s+)?#?(\d+)", t, re.I))]
        problems += [f"task {number} waits on task {ref}, which is no row of its table" for ref in refs if ref not in rows]
        if state in ("waiting", "blocked") and not tokens:
            problems.append(f"task {number} is {state} and its *Waits on* names nothing: name the task or the owner's gate")
        elif (state in ("waiting", "blocked") and refs and len(refs) == len(tokens)
              and all(ref in rows and _plan_state(rows[ref][s]) == "done" for ref in refs)):
            ready.append(number)
    return problems, ready


def _plan_table(lines: list[str], tasks: bool = False) -> tuple[str, list[str]]:
    rows = [split_row(line) for line in lines if not set(line.strip()) <= set("|-: ")]
    if not rows:
        return "", []
    head, body = rows[0], rows[1:]
    col = {name.split(" (")[0].rstrip(".").lower(): i for i, name in enumerate(head)}
    numeric = {i for i, name in enumerate(head) if name.lower().startswith(("est", "actual", "hours", "min", "rounds"))}
    cells = []
    for row in body:
        tds = []
        for i, cell in enumerate(row):
            if (tasks and i == col.get("state")) or (not tasks and i == col.get("result") and re.fullmatch(r"\d+/\d+", cell)):
                cls = (_plan_state(cell) if tasks else "done" if cell.split("/")[0] == cell.split("/")[1] else "bad")
                tds.append(f'<td><span class="st {cls}">{_plan_inline(cell)}</span></td>')
            else:
                tds.append(f'<td class="n">{_plan_inline(cell)}</td>' if i in numeric else f"<td>{_plan_inline(cell)}</td>")
        cells.append("<tr>" + "".join(tds) + "</tr>")
    notes = []
    if tasks and "state" in col and (est := next((i for i, h in enumerate(head) if h.lower().startswith("est")), None)) is not None:
        act = next((i for i, h in enumerate(head) if h.lower().startswith("actual")), None)
        unit = (re.search(r"\(([^)]+)\)", head[est]) or [None, ""])[1]
        done = [r for r in body if len(r) > est and _plan_state(r[col["state"]]) == "done"]
        left = [r for r in body if len(r) > est and _plan_state(r[col["state"]]) != "done"]
        d_est = sum(_plan_num(r[est]) or 0 for r in done)
        pairs = [(_plan_num(r[est]), _plan_num(r[act])) for r in done if act is not None and len(r) > act]
        pairs = [(e, a) for e, a in pairs if e and a is not None]
        d_act = sum(_plan_num(r[act]) or 0 for r in done if act is not None and len(r) > act)
        ratio = f" (×{_sig1(d_act / sum(e for e, _ in pairs))})" if pairs and d_act else ""
        tasks_word = lambda n: f"{n} task" + ("" if n == 1 else "s")
        notes.append(f"done: {tasks_word(len(done))}, {_plan_fmt(d_est)} {unit} estimated, {_plan_fmt(d_act)} {unit} actual{ratio}".replace("  ", " "))
        notes.append(f"left: {tasks_word(len(left))}, {_plan_fmt(sum(_plan_num(r[est]) or 0 for r in left))} {unit} estimated".replace("  ", " "))
    if tasks:
        notes += [f"ready to launch: task {number} (what it waited on is done)" for number in _plan_waits(head, body)[1]]
    table = ('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{_plan_inline(h)}</th>" for h in head)
             + "</tr></thead><tbody>" + "".join(cells) + "</tbody></table></div>")
    return table, notes


def _plan_section(name: str, heading: str, lines: list[str]) -> str:
    parts, lane_open = [], False
    for kind, block in _plan_blocks(lines):
        if kind == "table":
            table, notes = _plan_table(block, tasks=name == "Tasks")
            parts.append(table)
            parts += [f'<p class="note">{_plan_inline(n)}</p>' for n in notes]
            if name == "Tasks":
                rows = [split_row(line) for line in block if not set(line.strip()) <= set("|-: ")]
                parked = plan_parked(rows[0], rows[1:]) if rows else []
                if parked:
                    parts.append('<div class="box"><h3>Waiting on a parked question</h3><ul>'
                                 + "".join(f"<li><b>Task {_plan_inline(number)}</b>: {_plan_inline(question)}</li>"
                                           for number, question in parked) + "</ul></div>")
        elif kind == "h3":
            if lane_open:
                parts.append("</div>")
            parts.append(f'<div class="lane"><span class="st lane-name">{_plan_inline(block[0][4:])}</span>')
            lane_open = True
        elif kind in ("ul", "ol") and name == "Milestones":
            for item in _plan_items(block):
                m = re.match(r"\*\*(.+?)\*\*\s*·\s*(.+?)\s*·\s*(.+?)\s*(?:—\s*(.*))?$", item)
                if not m:
                    parts.append(f"<p>{_plan_inline(item)}</p>")
                    continue
                cls = _plan_state(m.group(3))
                parts.append(f'<div class="card"><span class="tag {cls}">{_plan_inline(m.group(1))}</span><div class="body">'
                             f'<h3>{_plan_inline(m.group(2))} <span class="st {cls}">{_plan_inline(m.group(3))}</span></h3>'
                             + (f"<p>{_plan_inline(m.group(4))}</p>" if m.group(4) else "") + "</div></div>")
        elif kind in ("ul", "ol") and name == "Running now":
            for item in _plan_items(block):
                if item.startswith("→"):
                    parts.append(f'<span class="ms">{_plan_inline(item)}</span>')
                else:
                    task, _, state = item.rpartition(" · ")
                    parts.append(f'<div class="step"><span>{_plan_inline(task or state)}</span>'
                                 + (f'<span class="m">{_plan_inline(state)}</span>' if task else "") + "</div>")
        elif kind in ("ul", "ol") and name == "The owner's":
            items = []
            for item in _plan_items(block):
                m = re.match(r"\[([^\]]+)\]\s*(.*)$", item)
                items.append(f'<li><span class="st you">{_plan_inline(m.group(1))}</span> {_plan_inline(m.group(2))}</li>' if m
                             else f"<li>{_plan_inline(item)}</li>")
            parts.append("<ul>" + "".join(items) + "</ul>")
        elif kind == "pre":
            # Verbatim, escaped and never passed through the inline renderer: a lanes declaration's
            # `**` globs are globs, not emphasis.
            body = "\n".join(block).strip("\n")
            for raw, safe in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;")):
                body = body.replace(raw, safe)
            parts.append(f"<pre><code>{body}</code></pre>")
        elif kind in ("ul", "ol"):
            parts.append(f"<{kind}>" + "".join(f"<li>{_plan_inline(i)}</li>" for i in _plan_items(block)) + f"</{kind}>")
        else:
            text = " ".join(line.strip() for line in block)
            note = re.match(r"^(?:Note|Calibration):\s*", text)
            parts.append(f'<p class="note">{_plan_inline(text[note.end():] if note and note.group(0).startswith("Note") else text)}</p>'
                         if note else f"<p>{_plan_inline(text)}</p>")
    inner = "".join(parts) + ("</div>" if lane_open else "")
    if name == "Running now":
        inner = '<div class="lanes">' + inner + "</div>"
    elif name == "Milestones":
        inner = f'<div class="cards">{inner}</div>'
    elif name in ("The question now", "Where we are"):
        inner = f'<div class="box{" hero" if name == "The question now" else ""}">{inner}</div>'
    return f"  <section>\n    <h2>{_plan_inline(heading)}</h2>\n    {inner}\n  </section>\n"


def plan_page(plan: Path, template: Path | None = None, lang: str = "en",
              body_only: bool = False) -> tuple[str | None, list[str]]:
    """(the page, problems): the page is None while any problem stands.

    `body_only` keeps the template's `<style>` blocks and the markup inside `<body>`, and drops the document skeleton
    (doctype, `<html>`, `<head>`, `<title>`, `<body>`): the form a host that wraps the page itself wants.
    """
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), plan.read_text(encoding="utf-8"), flags=re.S)
    lines = text.split("\n")
    title = next((line[2:].strip() for line in lines if line.startswith("# ")), "")
    first = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    lead = " ".join(line.strip() for line in lines[:first] if line.strip() and not line.startswith("# "))
    sections, current = [], None
    for line in lines[first:]:
        if line.startswith("## "):
            current = (line[3:].strip(), [])
            sections.append(current)
        elif current is not None:
            current[1].append(line)
    problems = [] if title else ["no `# ` title line"]
    names = [next((s for s in PLAN_SECTIONS if h == s or (s == "Tasks" and h.startswith("Tasks"))), None) for h, _ in sections]
    problems += [f"no `## {s}` section" for s in PLAN_SECTIONS if s not in names]
    problems += [f"`## {h}` is no section of the template ({', '.join(PLAN_SECTIONS)}); its text would be lost"
                 for (h, _), n in zip(sections, names) if n is None]
    order = [PLAN_SECTIONS.index(n) for n in names if n]
    if order != sorted(order):
        problems.append("the sections are out of the template's order: " + ", ".join(PLAN_SECTIONS))
    for heading, body in sections:  # a bare "none" says nothing: it says why (`d-5ed7e8-d0d593`)
        if heading == "Needs, risks and the fresh read":
            problems += [f"`## {heading}`: {line.strip()!r} is a bare none; say why there is none"
                         for line in body if re.fullmatch(r"\s*[-*]?\s*(?:\*\*[^*]+\*\*:?|[^:*`_]+:)?\s*[_*`]*none[_*`]*\s*[.;!]?\s*", line, re.I)]
    for (heading, body), name in zip(sections, names):  # what each waiting task waits on (p-2787bdee2a)
        if name == "Tasks":
            for kind, block in _plan_blocks(body):
                rows = [split_row(line) for line in block if not set(line.strip()) <= set("|-: ")] if kind == "table" else []
                problems += [f"`## {heading}`: {p}" for p in (_plan_waits(rows[0], rows[1:])[0] if rows else [])]
    problems += [f"line {n}: {m.group(0)!r} is a template placeholder still to fill (wrap real angle brackets in backticks)"
                 for n, line in enumerate(lines, 1) for m in [PLAN_PLACEHOLDER.search(INLINE_CODE.sub("", line))] if m]
    if problems:
        return None, problems
    shell = (template or Path(__file__).resolve().parent.parent / "method/templates/plan-page.html").read_text(encoding="utf-8")
    shell = re.sub(r"<!-- [^\n]*Generated by the release build[^\n]*-->\n", "", shell, count=1)
    body = "".join(_plan_section(name, heading, body) for (heading, body), name in zip(sections, names) if name)
    values = {"lang": html.escape(lang), "title": re.sub(r"</?(?:b|code)>", "", _plan_inline(title)),
              "tab": html.escape(_page_tab(title)), "lead": _plan_inline(lead), "body": body}
    page = re.sub(r"\{\{(lang|title|tab|lead|body)\}\}", lambda m: values[m.group(1)], shell)
    if body_only:
        styles = "".join(re.findall(r"<style\b.*?</style>\s*", page, flags=re.S))
        inner = re.search(r"<body[^>]*>(.*)</body>", page, flags=re.S)
        page = styles + (inner.group(1).strip() if inner else page) + "\n"
    return page, []


# --- a spec, shape B ------------------------------------------------------------------------------------------
# An optional format (`d-5ed7e8-cb0531`, template in `method/templates/spec.md`): the spec holds what and its check,
# the decisions log why. The check is what makes two files safe: every requirement links a decision that exists,
# every link resolves, and an open marker blocks the plan.

DECIDE_SECTIONS = ("In one paragraph", "The recommendation", "What is true today", "The options", "Side by side",
                   "What the answer unblocks", "What was not asked")
DECIDE_DATE = re.compile(r"^\s*\d{4}-\d{2}-\d{2}\b")
DECIDE_NUMBER = re.compile(r"^\s*[~<>]?\s*([0-9]+(?:[.,][0-9]+)?)\s*(%|h|min|m|k?tok|kb|mb|s)?\b", re.I)
DECIDE_STOPWORDS = {"a", "an", "the", "and", "or", "of", "in", "on", "it", "its", "to", "for", "with", "this", "that"}
DECIDE_BA = re.compile(r"^\*\*Before\s*(?:→|->)\s*after:?\*\*\s*(.*)$", re.I)


def _decide_figure(cell: str) -> tuple[float, str] | None:
    """(the figure, its unit) a cell leads with, or None where it carries no comparable quantity.

    The unit is returned because a column is only comparable when every cell shares one: a review ran
    `90%`, `2 h`, `3` through the first version and got three bars on one scale, with the longer duration
    drawn shorter than the shorter one. A thousands separator is a separator, not a decimal point, and a
    date is not a quantity.
    """
    text = re.sub(r"[*`_]", "", cell).strip()
    if DECIDE_DATE.match(text):
        return None
    m = DECIDE_NUMBER.match(text)
    if not m:
        return None
    number = m.group(1)
    if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", number):  # 1,000 is a thousand, not one
        number = number.replace(",", "")
    return float(number.replace(",", ".")), (m.group(2) or "").lower()


def _decide_number(cell: str) -> float | None:
    """The figure a cell leads with, or None where it carries no comparable number."""
    figure = _decide_figure(cell)
    return figure[0] if figure else None


def _decide_bar(value: float, top: float, label: str) -> str:
    """One figure drawn against the largest in its column, so a comparison is seen and not read."""
    width = 0.0 if top <= 0 else max(2.0, min(100.0, value / top * 100.0))
    return (f'<span class="bar"><span class="lbl"><b>{_plan_inline(label.strip())}</b></span>'
            f'<span class="track"><span class="fill" style="width:{width:.1f}%"></span></span></span>')


def _decide_table(block: list[str]) -> str:
    """A table whose wholly numeric columns are drawn as bars beside their figures."""
    rows = [split_row(line) for line in block if not set(line.strip()) <= set("|-: ")]
    if not rows:
        return ""
    head, body = rows[0], rows[1:]
    tops: dict[int, float] = {}
    for i in range(len(head)):
        figures = [_decide_figure(r[i]) for r in body if i < len(r)]
        if len(figures) > 1 and all(f is not None for f in figures) and len({f[1] for f in figures}) == 1:
            top = max(f[0] for f in figures)
            if top > 0:  # a column of zeroes draws nothing: empty bars say less than the figures do
                tops[i] = top
    out = ["<div class=\"tbl\"><table><thead><tr>"]
    out += [f"<th>{_plan_inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for row in body:
        out.append("<tr>")
        for i, cell in enumerate(row):
            value = _decide_number(cell) if i in tops else None
            if value is None:
                out.append(f"<td>{_plan_inline(cell)}</td>")
            else:
                out.append(f"<td>{_decide_bar(value, tops[i], cell)}</td>")
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def _decide_option(name: str, items: list[str], recommended: str) -> str:
    """One option as a card: its before and after drawn as the pair it is, the rest as its points."""
    words = set(re.findall(r"[a-z0-9]+", name.lower())) - DECIDE_STOPWORDS
    said = set(re.findall(r"[a-z0-9]+", recommended.lower()))
    pick = " pick" if words and len(words & said) >= max(1, (len(words) + 1) // 2) else ""
    parts = [f'<div class="opt{pick}"><h3>{_plan_inline(name)}</h3>']
    rest = []
    for item in items:
        m = DECIDE_BA.match(item.strip())
        if not m:
            rest.append(f"<li>{_plan_inline(item)}</li>")
            continue
        was, _, now = m.group(1).partition("→")
        if not now:
            was, _, now = m.group(1).partition("->")
        parts.append(f'<div class="ba"><span class="was">{_plan_inline(was.strip() or "today")}</span>'
                     f'<span class="arrow">→</span><span class="now">{_plan_inline(now.strip() or was.strip())}</span></div>')
    if rest:
        parts.append("<ul>" + "".join(rest) + "</ul>")
    parts.append("</div>")
    return "".join(parts)


def _decide_section(name: str, heading: str, lines: list[str], recommended: str) -> str:
    parts: list[str] = []
    options: list[str] = []
    current: tuple[str, list[str]] | None = None
    for kind, block in _plan_blocks(lines):
        if name == "The options":
            if kind == "h3":
                if current:
                    options.append(_decide_option(*current, recommended))
                current = (block[0][4:].strip(), [])
            elif current is not None and kind in ("ul", "ol"):
                current[1].extend(_plan_items(block))
            elif current is not None and kind == "p":
                current[1].append(" ".join(line.strip() for line in block))
            continue
        if kind == "table":
            parts.append(_decide_table(block))
        elif kind in ("ul", "ol"):
            parts.append(f"<{kind}>" + "".join(f"<li>{_plan_inline(i)}</li>" for i in _plan_items(block)) + f"</{kind}>")
        elif kind == "pre":
            body = "\n".join(block).strip("\n")
            for raw, safe in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;")):
                body = body.replace(raw, safe)
            parts.append(f"<pre><code>{body}</code></pre>")
        elif kind == "p":
            parts.append(f"<p>{_plan_inline(' '.join(line.strip() for line in block))}</p>")
    if current:
        options.append(_decide_option(*current, recommended))
    if options:
        parts.append('<div class="opts">' + "".join(options) + "</div>")
    inner = "".join(parts)
    if name == "In one paragraph":
        inner = f'<div class="box hero">{inner}</div>'
    elif name == "The recommendation":
        inner = f'<div class="box">{inner}</div>'
    return f"  <section>\n    <h2>{_plan_inline(heading)}</h2>\n    {inner}\n  </section>\n"


def _page_tab(title: str) -> str:
    """The browser tab's name: a few words, not the decision's whole sentence.

    Found by publishing the first page made with this tool: its tab carried the full question, and the hand fix
    was destroyed by the next render. The name is derived, so it survives every render.
    """
    subject = re.sub(r"^\s*(?:decision|plan)\s*:\s*", "", title, flags=re.I).strip()
    subject = re.split(r"[?:;,]|\s+\u2014\s+", subject)[0].strip()
    words = [w for w in subject.split() if w]
    name = " ".join(words[:4])
    return (name[0].upper() + name[1:]) if name else "Decision"


def decide_page(decision: Path, template: Path | None = None, lang: str = "en") -> tuple[str | None, list[str]]:
    """(the page, problems) for a decision written to `method/templates/decision.md`.

    The page exists because a decision that can be shown is shown (`d-5ed7e8-ba462f`): the plain paragraph
    leads so a person who reads nothing else still understands the choice; every option is drawn at the same
    fidelity as its rivals, with its before and after as a pair; and a column of comparable figures is drawn
    as bars beside its numbers rather than left for the reader to compare in their head.
    """
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), decision.read_text(encoding="utf-8"), flags=re.S)
    lines = text.split("\n")
    title = next((line[2:].strip() for line in lines if line.startswith("# ")), "")
    first = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
    lead = " ".join(line.strip() for line in lines[:first] if line.strip() and not line.startswith("# "))
    sections, current = [], None
    for line in lines[first:]:
        if line.startswith("## "):
            current = (line[3:].strip(), [])
            sections.append(current)
        elif current is not None:
            current[1].append(line)
    problems = [] if title else ["no `# ` title line"]
    names = [h if h in DECIDE_SECTIONS else None for h, _ in sections]
    problems += [f"no `## {s}` section" for s in DECIDE_SECTIONS if s not in names]
    problems += [f"`## {h}` is no section of the template ({', '.join(DECIDE_SECTIONS)}); its text would be lost"
                 for (h, _), n in zip(sections, names) if n is None]
    order = [DECIDE_SECTIONS.index(n) for n in names if n]
    if order != sorted(order):
        problems.append("the sections are out of the template's order: " + ", ".join(DECIDE_SECTIONS))
    for heading, body in sections:
        if heading == "The options":
            count = sum(1 for line in body if line.startswith("### "))
            if count < 2:
                problems.append(f"`## {heading}`: {count} option written; a decision compares at least two")
    problems += [f"line {n}: {m.group(0)!r} is a template placeholder still to fill (wrap real angle brackets in backticks)"
                 for n, line in enumerate(lines, 1) for m in [PLAN_PLACEHOLDER.search(INLINE_CODE.sub("", line))] if m]
    if problems:
        return None, problems
    recommended = ""
    for heading, body in sections:
        if heading == "The recommendation":
            m = re.search(r"\*\*(.+?)\*\*", "\n".join(body))
            recommended = m.group(1).strip().rstrip(".") if m else ""
    shell = (template or Path(__file__).resolve().parent.parent / "method/templates/decide-page.html").read_text(encoding="utf-8")
    shell = re.sub(r"<!-- [^\n]*Generated by the release build[^\n]*-->\n", "", shell, count=1)
    body = "".join(_decide_section(name, heading, body, recommended)
                   for (heading, body), name in zip(sections, names) if name)
    values = {"lang": html.escape(lang), "title": re.sub(r"</?(?:b|code)>", "", _plan_inline(title)),
              "tab": html.escape(_page_tab(title)), "lead": _plan_inline(lead), "body": body}
    return re.sub(r"\{\{(lang|title|tab|lead|body)\}\}", lambda m: values[m.group(1)], shell), []



SPEC_SECTIONS = ("Summary", "For a newcomer", "Goal and users", "Scope and non-goals", "Requirements", "Interfaces",
                 "Quality attributes", "Constraints", "Open questions", "Definition of done")
SPEC_REQ = re.compile(r"^### (REQ-\d+)\b(.*)$")
SPEC_REQ_ID = re.compile(r"\bREQ-\d+\b(?!\.\d)")
SPEC_OPEN = re.compile(r"\[NEEDS CLARIFICATION:[^\]]*\]")
SPEC_VAGUE = re.compile(r"\b(fast|quick|slow|scalable|secure|intuitive|robust|simple|easy|efficient|user-friendly)\b", re.I)
SPEC_DECISION_ROW = re.compile(r"^\|\s*`?([dis]-[0-9a-f]{6}-[0-9a-f]{6})`?\s*\|\s*([^|]*)\|")
SPEC_WITHDRAWN = re.compile(r"·\s*Withdrawn\s*$", re.I)


def _spec_text(text: str) -> list[tuple[int, str]]:
    """(line number, text) of the prose lines, HTML comments and fenced blocks blanked."""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    lines = text.split("\n")
    return [(n, line if prose else "") for n, (line, prose) in enumerate(zip(lines, _prose(lines)), 1)]


def spec_check(spec: Path, decisions: Path | None = None, plan: Path | None = None) -> tuple[list[str], list[str], int]:
    """(problems, warnings, requirements read) for a spec in shape B."""
    for path in (spec, plan):
        if path is not None and not path.is_file():
            raise RefusedError(f"{path}: no such file")
    lines = _spec_text(spec.read_text(encoding="utf-8"))
    decisions = decisions or spec.parent / "decisions.md"
    known = ({m.group(1): m.group(2).strip(" *_`").lower() for line in decisions.read_text(encoding="utf-8").splitlines()
              if (m := SPEC_DECISION_ROW.match(line))} if decisions.is_file() else {})
    problems, warnings = [], []
    if not decisions.is_file():
        problems.append(f"{decisions}: no decisions log beside the spec (`--decisions`)")
    elif not known:
        problems.append(f"{decisions.name}: no decision ids read (each row's first cell an id, its second the status)")
    headings = [line[3:].strip() for _, line in lines if line.startswith("## ")]
    problems += [f"no `## {s}` section" + (" (the template has each)" if not i else "")
                 for i, s in enumerate(s for s in SPEC_SECTIONS if s not in headings)]
    section, reqs, current = "", {}, None
    for n, line in lines:
        if line.startswith("## "):
            section, current = line[3:].strip(), None
            continue
        if m := SPEC_OPEN.search(line):
            problems.append(f"{spec.name}:{n}: {m.group(0)} is open, and an open marker blocks the plan")
        for target in LINK.findall(INLINE_CODE.sub("", line)):
            path = target.split("#")[0]
            if path.startswith("/") or re.match(r"^[A-Za-z]:[\\/]", path):
                problems.append(f"{spec.name}:{n}: the link to {path} is absolute; a link is relative to the spec")
            elif path and not re.match(r"^[a-z][a-z0-9+.-]*:", path) and not (spec.parent / path).exists():
                problems.append(f"{spec.name}:{n}: the link to {path} resolves to nothing")
            elif "#" in target and not re.match(r"^[a-z][a-z0-9+.-]*:", path):
                dest, anchor = (spec.parent / path) if path else spec, target.split("#", 1)[1]
                if dest.suffix == ".md" and anchor and anchor not in _docs_anchors(dest):
                    problems.append(f"{spec.name}:{n}: #{anchor} is no heading of {dest.name}")
        if section == "Requirements" and (m := SPEC_REQ.match(line)):
            if m.group(1) in reqs:
                problems.append(f"{spec.name}:{n}: {m.group(1)} twice; an id once given is frozen")
            current = reqs.setdefault(m.group(1), {"line": n, "withdrawn": bool(SPEC_WITHDRAWN.search(m.group(2))),
                                                    "shall": False, "decided": [], "scenario": False})
        elif current is not None:
            if not re.match(r"^\s*(?:[-*] Scenario:|Decided in:)", line):
                current["shall"] |= bool(re.search(r"\bshall\b", line, re.I))
            if line.lstrip().startswith("Decided in:"):
                current["decided"] += RECORD_ID.findall(line)
            current["scenario"] |= bool(re.match(r"^\s*[-*] Scenario:.*\bWHEN\b.*\bTHEN\b", line))
        if section == "Quality attributes" and (m := SPEC_VAGUE.search(line)) and not re.search(r"\d", line):
            warnings.append(f"{spec.name}:{n}: {m.group(0)!r} with no number cannot be checked")
    for rid, r in reqs.items():
        if r["withdrawn"]:
            continue
        where = f"{spec.name}:{r['line']}: {rid}"
        if not r["shall"]:
            problems.append(f"{where}: no shall; write it in EARS form")
        if not r["decided"]:
            problems.append(f"{where}: no decision (`Decided in: d-...`)")
        problems += [f"{where}: {d} is in no row of {decisions.name}" for d in r["decided"] if known and d not in known]
        problems += [f"{where}: {d} is {known[d] or 'of no status'}, not accepted" for d in r["decided"]
                     if d in known and not known[d].startswith("accepted")]
        if not r["scenario"]:
            problems.append(f"{where}: no scenario (`- Scenario: WHEN ... THEN ...`)")
    if not reqs:
        problems.append("no requirement (`### REQ-1 · <title>` under `## Requirements`)")
    if plan is not None:
        cited = set(SPEC_REQ_ID.findall(plan.read_text(encoding="utf-8")))
        live = {rid for rid, r in reqs.items() if not r["withdrawn"]}
        problems += [f"{rid}: no task of {plan.name} cites it" for rid in sorted(live - cited)]
        problems += [f"{plan.name} cites {rid}, which the spec does not hold" for rid in sorted(cited - set(reqs))]
        warnings += [f"{plan.name} cites {rid}, which is withdrawn" for rid in sorted(cited & (set(reqs) - live))]
    return problems, warnings, len(reqs)


# --- the machine register ----------------------------------------------------------------------------
# Work moves between machines, and what waits on one (a worktree, a branch never pushed, a gate to re-run) was
# remembered by nobody. The register lists each machine by a random id kept outside every repository, its
# carriers by id and version, and what waits there, in words that name no carrier (`d-5ed7e8-5751b6`).

MACHINE_REGISTER = "meta/tracking/machines.md"
MACHINE_HEADER = "| Machine | Carriers | Waits here | Updated |"
MACHINE_ID = re.compile(r"^m-[0-9a-f]{6}$")
MACHINE_CARRIER = re.compile(r"^r-[0-9a-f]{6} (?:\d+\.\d+\.\d+|unreleased)$")
MACHINE_PATH = re.compile(r"(?<![\w.~/-])(?:~/|\$\{?HOME\}?/|%\w+%|\\\\\w|file://|/[\w.-]+/|\.\./|\./[\w.-]+/|[A-Za-z]:[\\/])")


def _config_dir() -> Path:
    """This machine's agent-guides configuration folder, read at each call (tests point it elsewhere)."""
    given = os.environ.get("XDG_CONFIG_HOME", "")
    return (Path(given) if given and Path(given).is_absolute() else Path.home() / ".config") / "agent-guides"


def machine_id() -> str | None:
    path = _config_dir() / "machine.toml"
    if not path.is_file():
        return None
    try:
        value = tomllib.loads(path.read_text(encoding="utf-8")).get("machine", "")
    except tomllib.TOMLDecodeError as error:
        raise RefusedError(f"{path}: not readable TOML ({error}); fix or remove it by hand") from error
    if not (isinstance(value, str) and MACHINE_ID.match(value)):
        raise RefusedError(f"{path}: holds no machine id; fix or remove it by hand, never overwritten")
    return value


def mint_machine_id() -> str:
    if machine_id():
        raise RefusedError(f"this machine already has an id, {machine_id()}; an id once minted is frozen")
    minted = "m-" + secrets.token_hex(3)
    folder = _config_dir()
    folder.mkdir(parents=True, exist_ok=True)
    try:
        out = (folder / "machine.toml").open("x", encoding="utf-8")
    except FileExistsError as error:
        raise RefusedError("another run minted this machine's id meanwhile; `machine` shows it") from error
    with out:
        out.write(
        "# This machine's random id for the machine register. Never committed; never beside a name.\n"
        f'machine = "{minted}"\n')
    return minted


def machine_carriers() -> str:
    """This machine's carriers as `r-xxxxxx X.Y.Z`, sorted, from the local manifest; names and paths dropped."""
    path = _config_dir() / "carriers.toml"
    try:
        records = tomllib.loads(path.read_text(encoding="utf-8")).get("carrier", []) if path.is_file() else []
    except tomllib.TOMLDecodeError as error:
        raise RefusedError(f"{path}: not readable TOML ({error})") from error
    if not isinstance(records, list):
        raise RefusedError(f"{path}: `[carrier]` is one table; each carrier is a `[[carrier]]` record, as `release.py register` writes")
    return ", ".join(sorted(f"{r['carrier']} {r.get('version') or 'unreleased'}" for r in records
                            if isinstance(r, dict) and r.get("carrier")))


def _machine_rows(text: str) -> list[tuple[int, list[str]]]:
    return [(n, split_row(line)) for n, line in enumerate(text.splitlines(), 1)
            if line.startswith("|") and split_row(line)[:1] != ["Machine"] and not set(line) <= set("|-: ")]


def machine_problems(path: Path) -> list[str]:
    """Each row: a machine id, carriers by id and version only, waits that name no carrier and no path, a date."""
    return _machine_text_problems(path.read_text(encoding="utf-8"), path.name)


def _machine_text_problems(text: str, name: str) -> list[str]:
    problems, seen = [], set()
    for n, cells in _machine_rows(text):
        where = f"{name}:{n}"
        if len(cells) != 4:
            problems.append(f"{where}: {len(cells)} cells, not 4 ({MACHINE_HEADER})")
            continue
        machine, carriers, waits, updated = cells
        if not MACHINE_ID.match(machine):
            problems.append(f"{where}: {machine!r} is no machine id (m- and six hex digits, from `machine --mint`)")
        elif machine in seen:
            problems.append(f"{where}: machine id {machine} listed twice")
        seen.add(machine)
        bad = [c for c in (carriers.split(", ") if carriers else []) if not MACHINE_CARRIER.match(c)]
        if bad:
            problems.append(f"{where}: carriers must be `r-xxxxxx X.Y.Z` only, not {bad[0]!r}")
        if re.search(r"\br-[0-9a-f]{6}\b", waits):
            problems.append(f"{where}: a carrier id in *Waits here*, beside a description of it; say it without the id")
        if MACHINE_PATH.search(re.sub(r"\b(?!file:)[a-z][a-z0-9+.-]*://\S*", " ", waits)):
            problems.append(f"{where}: a path in *Waits here*; paths never travel")
        try:
            datetime.date.fromisoformat(updated)
        except ValueError:
            problems.append(f"{where}: {updated!r} is no date (YYYY-MM-DD)")
    return problems


def machine_write(path: Path, waits: str | None, today: str | None = None) -> str:
    """Writes or replaces this machine's row in a register that already exists; `waits` None keeps the row's last words.

    Never creates the register (`p-efe051e0a5`): written into a carrier that keeps none, it made a new top-level folder
    and listed every carrier id the machine holds. Whether a repository keeps one is the owner's to decide."""
    own = machine_id()
    if not own:
        raise RefusedError("this machine has no id: run `bundle.py machine --mint` once")
    if not path.is_file():
        raise RefusedError(f"no register at {path}: this repository keeps none, so nothing was written. A register "
                           "lists the ids of every carrier this machine holds; whether to keep one here is the owner's "
                           f"to decide, and the owner creates it (a title, then `{MACHINE_HEADER}` and its separator)")
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    old = next((i for i, line in enumerate(lines) if line.startswith("|") and split_row(line)[:1] == [own]), None)
    if waits is None:
        cells = split_row(lines[old]) if old is not None else []
        waits = cells[2].replace("|", "\\|") if len(cells) > 2 else "nothing"
    elif "\n" in waits or "\r" in waits:
        raise RefusedError("--waits: one line")
    else:
        waits = waits.replace("|", "\\|")
    row = f"| {own} | {machine_carriers()} | {waits.strip() or 'nothing'} | {today or datetime.date.today().isoformat()} |"
    if old is not None:
        lines[old] = row
    else:
        lines.append(row)
    new = "\n".join(lines) + "\n"
    problems = _machine_text_problems(new, path.name)
    if problems:
        raise RefusedError("not written, the row would fail the register's check: " + "; ".join(problems))
    path.write_text(new, encoding="utf-8")
    return row


# --- what ended in the owner's hands ------------------------------------------------------------------
# `d-5ed7e8-ad9578`: a count alone is a weak measure, so each hand-off carries its reason; it is reported at the close
# and never made a target. An accidental block it reveals becomes a row of the blocks table. Nothing read is printed.

HANDOFF_DENIED = re.compile(r"denied by your permission settings|PreToolUse:Bash hook error: guard \(")
HANDOFF_DECLINED = "The user doesn't want to proceed with this tool use"
_BASH_INPUT = re.compile(r"<bash-input>(.*?)</bash-input>", re.S)


def _entry_texts(content: object) -> list[str]:
    if isinstance(content, str):
        return [content]
    out = []
    for item in content if isinstance(content, list) else []:
        if not isinstance(item, dict):
            continue
        if item.get("type") == "text":
            out.append(str(item.get("text") or ""))
        elif item.get("type") == "tool_result":
            inner = item.get("content")
            out += _entry_texts(inner) if not isinstance(inner, str) else [inner]
    return out


def handoffs(repo: Path, home: Path | None = None, session: str | None = None) -> dict[str, int]:
    """The commands that ended in the owner's hands, by reason, over one session's transcript (every one without)."""
    counts: collections.Counter = collections.Counter()
    for folder in transcript_dirs(repo, home):
        for path in sorted(folder.glob(f"{session or '*'}.jsonl")):
            said = ""
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                message = entry.get("message") if isinstance(entry, dict) else None
                if not isinstance(message, dict):
                    continue
                content = message.get("content")
                texts = _entry_texts(content)
                if message.get("role") == "assistant":
                    said = "\n".join(texts) or said
                    continue
                for text in texts:
                    ran = [m.group(1).strip() for m in _BASH_INPUT.finditer(text)]
                    if ran:
                        for command in ran:
                            counts["handed back" if _written_out(command, said) else "run on the owner's own"] += 1
                    elif HANDOFF_DECLINED in text:
                        counts["declined by the owner"] += 1
                    elif HANDOFF_DENIED.search(text):
                        counts["denied by a rule"] += 1
                if isinstance(content, list) and any(_as_dict(i).get("type") == "tool_result" for i in content):
                    said = ""  # the work went on after it: what was said before is no longer a hand-off
    return dict(counts)


def _written_out(command: str, said: str) -> bool:
    """Whether the agent's last words gave this command whole: in backticks, or alone on a line."""
    if not command:
        return False
    return f"`{command}`" in said or any(line.strip().removeprefix("$ ").strip() == command
                                         for line in said.splitlines())


def handoff_line(counts: dict[str, int]) -> str:
    total = sum(counts.values())
    if not total:
        return "none this session"
    parts = ", ".join(f"{n} {reason}" for reason, n in sorted(counts.items(), key=lambda p: -p[1]))
    return (f"{total} handed to the owner: {parts}; a measure, never a target; an accidental block among them becomes "
            "a row of the blocks table")


def delegates_step(repo: Path) -> "CloseStep":
    """What the session delegated, against the ceiling this repository declares.

    Reported at every close, with or without a ceiling: a count nobody sees is a count nobody acts on,
    and the number is the one thing a controller cannot judge from inside its own run.
    """
    session = os.environ.get("CLAUDE_CODE_SESSION_ID") or None  # the host's; the same name `now_session_id` reads
    problems = delegate_problems(repo, session=session)
    if problems:
        return CloseStep("delegates", True, tuple(problems))
    report = delegates(repo, session=session)
    if not report["launched"]:
        return CloseStep("delegates", False, ("none launched",))
    kinds = ", ".join(f"{n} {kind}" for kind, n in sorted(report["by_type"].items(), key=lambda p: -p[1]))
    return CloseStep("delegates", False, (f"{report['launched']} launched, at most {report['most_at_once']} "
                                          f"at once ({kinds}; {report['scope']})",))


def machine_step(repo: Path) -> "CloseStep":
    path = repo / MACHINE_REGISTER
    if not path.is_file():
        return CloseStep("machines", False, (f"no {MACHINE_REGISTER}: this repository keeps no register, so "
                                             "`machine --write` is not called here",))
    problems = machine_problems(path)
    if problems:
        return CloseStep("machines", True, tuple(problems))
    try:
        own = machine_id()
        carriers = machine_carriers()
    except RefusedError as error:
        return CloseStep("machines", True, (str(error),))
    row = next((cells for _, cells in _machine_rows(path.read_text(encoding="utf-8")) if cells[:1] == [own]), None) if own else None
    if not own:
        return CloseStep("machines", False, ("this machine has no id: `machine --mint`, then `machine --write`",))
    if row is None or row[1] != carriers:
        return CloseStep("machines", False, ("this machine's row is missing or behind its manifest: run `bundle.py machine "
                                             "--write --waits \"<what waits here>\"`",))
    return CloseStep("machines", False, (f"this machine's row is current ({own}); waits: {row[2]}",))


# --- red-check: a fix's tests fail without it (d-5ed7e8-8c417c) ------------------------------------------
# A fix's test written beside it is never seen failing. A line in the message proves nothing, so the check re-runs
# what the test was for (the FAIL_TO_PASS criterion, meta/reviews/2026-11-26-red-before-green.md): the commit's new
# or changed tests, laid over its parent's tree, must fail there, and pass on the commit's own tree.

# Present in a tree that holds this check; a commit whose parent lacks it was made before it existed and is not judged.
RED_CHECK_MARK = 'add_parser("red-check"'
FIX_SUBJECT = re.compile(r"^fix(?:\([^)]*\))?!?:")
RED_NONE = re.compile(r"^Red:[ \t]*none,[ \t]*(\S.*)$", re.M)  # never across a line
RED_RUNNER = ("{python}", "-m", "unittest")


@dataclass(frozen=True)
class RedEntry:
    sha: str
    subject: str
    verdict: str  # pass, fail, accepted (a `Red: none, <reason>` line), skipped
    detail: str


@dataclass(frozen=True)
class RedReport:
    configured: bool
    entries: list[RedEntry]

    @property
    def failed(self) -> list[RedEntry]:
        return [e for e in self.entries if e.verdict == "fail"]

    def lines(self) -> list[str]:
        if not self.configured:
            return [f"not configured: skipped (no `[red_check]` table with `code` and `tests` in .agents/{CARRIER_FILE})"]
        mark = {"pass": ".", "fail": "x", "accepted": "!", "skipped": "-"}
        shown = [e for e in self.entries if e.verdict != "skipped"]
        return [f"{mark[e.verdict]} {e.sha[:9]} {e.verdict}: {e.subject[:60]} ({e.detail})" for e in shown] + \
            [f"{len(self.entries) - len(shown)} of {len(self.entries)} commits skipped (not a fix touching code, or made "
             "before red-check)"]


def red_config(repo: Path) -> dict | None:
    """The carrier's `[red_check]` table: `code` and `tests` globs, and an optional `runner` (argv; `{python}` is this
    interpreter, test ids are appended). None when the carrier keeps none, as one without a Python layout does."""
    table = (read_carrier(repo / ".agents") or {}).get("red_check")
    if not isinstance(table, dict) or not table.get("code") or not table.get("tests"):
        return None
    as_list = lambda v: [v] if isinstance(v, str) else list(v)  # noqa: E731
    return {"code": as_list(table["code"]), "tests": as_list(table["tests"]), "runner": as_list(table.get("runner") or list(RED_RUNNER))}


def _test_bodies(source: str) -> dict[str, str]:
    """{Class.method: its syntax tree, dumped without its name} for every `test*` method of a class: what unittest
    runs. Without the name, a test renamed or moved to another file keeps its body's dump."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return {}
    out = {}
    for cls in tree.body:
        for fn in cls.body if isinstance(cls, ast.ClassDef) else []:
            if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)) and fn.name.startswith("test"):
                name, fn.name = fn.name, "test"
                out[f"{cls.name}.{name}"] = ast.dump(fn)
    return out


def _blob(repo: Path, rev: str, path: str) -> str:
    try:
        return git(repo, "show", f"{rev}:{path}")
    except subprocess.CalledProcessError:
        return ""


def red_test_ids(repo: Path, parent: str, sha: str, files: list[str], gone: list[str] = ()) -> tuple[list[str], list[str]]:
    """(the ids, `pkg.module.Class.method`, of the tests a commit adds or changes in `files`; those of the tests it
    only moved or renamed): a body the parent held in one of `files` or `gone` (the test files changed or deleted),
    and the commit no longer holds there under that name, was moved, wherever it now lives. A copy is new."""
    held = set()
    for path in {*files, *gone}:
        now = _test_bodies(_blob(repo, sha, path))
        held |= {body for name, body in _test_bodies(_blob(repo, parent, path)).items() if now.get(name) != body}
    ids, moved = [], []
    for path in files:
        before, after = _test_bodies(_blob(repo, parent, path)), _test_bodies(_blob(repo, sha, path))
        module = path.removesuffix(".py").replace("/", ".")
        for name, body in after.items():
            if before.get(name) != body:
                (moved if body in held else ids).append(f"{module}.{name}")
    return ids, moved


def _export(repo: Path, rev: str, dest: Path, *paths: str) -> None:
    data = git(repo, "archive", "--format=tar", rev, *(["--", *paths] if paths else []), binary=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(dest, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))  # 3.11.4 and later


# The variables that bind git to one repository; a hook exports them to what it runs (`git rev-parse
# --local-env-vars` prints the host git's list, this is the fallback).
GIT_LOCAL_VARS = ("GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_CONFIG", "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT",
                  "GIT_OBJECT_DIRECTORY", "GIT_DIR", "GIT_WORK_TREE", "GIT_IMPLICIT_WORK_TREE", "GIT_GRAFT_FILE",
                  "GIT_INDEX_FILE", "GIT_NO_REPLACE_OBJECTS", "GIT_REPLACE_REF_BASE", "GIT_PREFIX",
                  "GIT_SHALLOW_FILE", "GIT_COMMON_DIR")


def git_local_vars() -> set[str]:
    try:
        listed = subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True,
                                check=False, env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
    except OSError:
        return set(GIT_LOCAL_VARS)
    return set(GIT_LOCAL_VARS) | set(listed.stdout.split())


def _red_run(runner: list[str], ids: list[str], where: Path) -> subprocess.CompletedProcess:
    argv = [sys.executable if word == "{python}" else word for word in runner] + ids
    # A judged commit's own tests make throwaway repositories: a git context inherited from a hook would bind them
    # to the real one, and the commit would read as failing on itself (round 4 of the phase 2 review).
    local = git_local_vars()
    env = {k: v for k, v in os.environ.items() if k not in local} | {"PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(argv, cwd=where, capture_output=True, text=True, timeout=900, env=env)


def _glob_dir(pattern: str) -> str:
    """The folder a glob names before its first wildcard (`tests/` for `tests/test_*.py`, `` for `**/test_*.py`)."""
    out = ""
    for part in pattern.split("/")[:-1]:
        if any(c in part for c in "*?["):
            break
        out += part + "/"
    return out


def _red_missing_support(repo: Path, parent: str, sha: str, output: str, is_code: Callable[[str], bool]) -> str | None:
    """The module a parent run could not import that the commit adds outside every `code` glob: test support the
    overlay did not bring, so the parent's failure says nothing about the defect. None when there is none; a missing
    module that is code is the red a test of new code is meant to show."""
    def exists(rev: str, path: str) -> bool:
        return subprocess.run(["git", "-C", str(repo), "cat-file", "-e", f"{rev}:{path}"], capture_output=True).returncode == 0
    added = [p for p in git(repo, "diff-tree", "-r", "--no-commit-id", "--name-only", "--diff-filter=A", parent, sha).splitlines()
             if p.endswith(".py")]
    for name in dict.fromkeys(re.findall(r"No module named '([\w.]+)'", output)):
        stem = name.replace(".", "/")
        for path in (stem + ".py", stem + "/__init__.py"):
            if exists(sha, path) and not exists(parent, path) and not is_code(path):
                return name
        # a helper a test reaches through `sys.path` sits in a folder the import name does not show
        if any((p.endswith("/" + stem + ".py") or p.endswith("/" + stem + "/__init__.py")) and not is_code(p) for p in added):
            return name
    return None


def _red_judge(repo: Path, sha: str, parent: str, message: str, config: dict) -> tuple[str, str]:
    changed = [line.split("\t") for line in git(repo, "diff-tree", "-r", "--no-commit-id", "--name-status", parent, sha).splitlines()]
    paths = [cells[-1] for cells in changed if cells[0][:1] != "D"]
    if not any(_path_glob(g).match(p) for g in config["code"] for p in [c[-1] for c in changed]):
        return "skipped", "touches no code"
    if subprocess.run(["git", "-C", str(repo), "grep", "-q", "-F", "-e", RED_CHECK_MARK, parent, "--", ":(glob)**/bundle.py"],
                      capture_output=True).returncode != 0:
        return "skipped", "its parent was made before red-check existed"
    if m := RED_NONE.search(message):
        return "accepted", f"Red: none, {m.group(1).strip()}"
    is_test = lambda p: any(_path_glob(g).match(p) for g in config["tests"])  # noqa: E731
    is_code = lambda p: any(_path_glob(g).match(p) for g in config["code"])  # noqa: E731
    tests = [p for p in paths if is_test(p)]
    # what the tests read beside them (a helper, a fixture, a data file) comes along; code never does
    dirs = {_glob_dir(g) for g in config["tests"]}
    overlay = [p for p in paths if is_test(p) or (not is_code(p) and any(p.startswith(d) for d in dirs))]
    ids, moved = red_test_ids(repo, parent, sha, tests, [c[-1] for c in changed if c[0][:1] == "D" and is_test(c[-1])])
    if not ids and moved:
        return "fail", (f"a fix touching code has its tests only moved or renamed ({', '.join(moved[:3])}): nothing new "
                        "to see red; say why with a `Red: none, <reason>` line")
    if not ids:
        return "fail", ("a fix touching code adds or changes no test, and says no `Red: none, <reason>` (a fix that only "
                        "deletes code needs one too)")
    with tempfile.TemporaryDirectory(prefix="red-check-") as scratch:
        before, after = Path(scratch) / "parent", Path(scratch) / "commit"
        before.mkdir()
        after.mkdir()
        _export(repo, parent, before)
        _export(repo, sha, before, *overlay)  # never a code file: a test beside its code must not bring the fix along
        _export(repo, sha, after)
        try:
            red, green = _red_run(config["runner"], ids, before), _red_run(config["runner"], ids, after)
        except subprocess.TimeoutExpired as error:
            return "fail", f"not judged: the tests timed out after {error.timeout:g} s"
    named = ", ".join(ids[:4]) + (f" and {len(ids) - 4} more" if len(ids) > 4 else "")
    if red.returncode != 0 and (missing := _red_missing_support(repo, parent, sha, red.stderr + red.stdout, is_code)):
        return "fail", (f"not judged: on the parent the tests cannot import `{missing}`, which the commit adds outside "
                        "every `code` glob and test folder; keep test support under a test folder")
    if red.returncode == 0:
        return "fail", f"{named}: passed on the parent too, so it does not catch the defect"
    if green.returncode != 0:
        tail = (green.stderr or green.stdout).strip().splitlines()[-1:] or [""]
        return "fail", f"{named}: fails on the commit itself ({tail[0][:80]})"
    return "pass", f"{named}: red on the parent, green on the commit"


def red_check(repo: Path, rev_range: str, config: dict | None = None) -> RedReport:
    """Each `fix` commit in the range that touches code, judged by its tests on its parent and on itself."""
    config = config or red_config(repo)
    if config is None:
        return RedReport(False, [])
    entries, remembered = [], _red_remembered(repo)
    for sha in git(repo, "rev-list", "--reverse", "--no-merges", rev_range).split():
        message = git(repo, "log", "-1", "--format=%B", sha)
        subject = message.split("\n", 1)[0]
        parents = git(repo, "log", "-1", "--format=%P", sha).split()
        if not FIX_SUBJECT.match(subject):
            entries.append(RedEntry(sha, subject, "skipped", "not a fix"))
        elif not parents:
            entries.append(RedEntry(sha, subject, "skipped", "no parent"))
        elif (key := f"{sha} {_red_config_key(config)}") in remembered:
            entries.append(RedEntry(sha, subject, "pass", "remembered: judged a pass before, and a commit's trees never change"))
        else:
            entry = RedEntry(sha, subject, *_red_judge(repo, sha, parents[0], message, config))
            entries.append(entry)
            if entry.verdict == "pass":
                _red_remember(repo, key)
    return RedReport(True, entries)


# A pass, once seen, stands: a commit's trees never change, and re-judging every old fix on every check made one
# historical commit's flaky test a flaky gate (`i-5ed7e8-33c9b5`). Only passes are kept, in the repository's own
# git folder (never tracked, never travelling), keyed by the sha and the configuration that judged it.

def _red_cache(repo: Path) -> Path | None:
    try:
        return Path(git(repo, "rev-parse", "--path-format=absolute", "--git-path", "red-check-passes").strip())
    except (RefusedError, OSError, subprocess.CalledProcessError):
        return None


def _red_config_key(config: dict) -> str:
    return hashlib.sha256(json.dumps(config, sort_keys=True, default=str).encode()).hexdigest()[:12]


def _red_remembered(repo: Path) -> set[str]:
    cache = _red_cache(repo)
    try:
        return set(cache.read_text(encoding="utf-8").splitlines()) if cache else set()
    except OSError:
        return set()


def _red_remember(repo: Path, key: str) -> None:
    cache = _red_cache(repo)
    if cache is None:
        return
    try:
        with cache.open("a", encoding="utf-8") as handle:
            handle.write(key + "\n")
    except OSError:
        pass


# --- the automatic triggers ---------------------------------------------------------------------------
# The processes run themselves (`d-5ed7e8-4cec8e`): at the session's start, at each request, after each edit,
# at each delegate's launch and at the stop. Each informs and the work goes on (`d-5ed7e8-0d46c2`); each is quiet when it has nothing to
# say and never prints more than `HOOK_BUDGET`, because whatever a hook prints is paid for in the context.
# `bundle.py hook EVENT` reads the host's event as JSON on stdin; the host's wiring is a line per event.

HOOK_BUDGET = 4 * 500  # characters: two short paragraphs, well under the host's own cap on what a hook adds
HOOK_SITUATION = ("Situation: the host compacts the context on its own, so nothing ends early to save room. "
                  "Checks run after each edit and at the stop and report here; they inform, and the work goes on to "
                  "fix what they find. Only a real leak, an edit of a guard, an irreversible act or a release's cut "
                  "stops for the owner; other questions wait for one batch at a named point.")


def _hook_cap(text: str) -> str:
    return text if len(text) <= HOOK_BUDGET else text[:HOOK_BUDGET - 40].rstrip() + "\n... (cut at the hook's budget)"


# --- the owner's language preferences -----------------------------------------------------------------
# `d-5ed7e8-3e4701`: what describes the person (the conversation's and the questions' language) lives per machine,
# outside every repository; what describes a repository (its documentation's language: documents, records, code
# comments, commit messages) lives in its carrier file. The
# session-start hook states them, or says to ask once (`d-5ed7e8-cd4bf8`); `bundle.py prefs` shows and sets them.

PREF_KEYS = {"conversation": "machine", "questions": "machine", "documentation": "repository"}  # three at most, by the owner's word
_LANGUAGE_TAG = re.compile(r"^[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$")
_LANGUAGE_NAMES = {"en": ("english", "inglés", "ingles"), "es": ("spanish", "español", "espanol", "castellano"),
                   "pt": ("portuguese", "português", "portugues"), "fr": ("french", "francés", "frances", "français"),
                   "de": ("german", "alemán", "aleman", "deutsch"), "it": ("italian", "italiano")}


SWITCH_KEYS = {"push_main": ("agent", "owner")}  # who pushes `main` on this machine; the first value is the default


def _prefs_file() -> Path:
    return _config_dir() / "preferences.toml"


def _machine_prefs() -> dict:
    try:
        return tomllib.loads(_prefs_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def push_main_pref() -> str:
    """Who pushes `main` on this machine: `agent` (the default) or `owner`, the opt-out (`d-5ed7e8-2a5a73`)."""
    value = _machine_prefs().get("push_main")
    return value if value in SWITCH_KEYS["push_main"] else SWITCH_KEYS["push_main"][0]


def _language_tag(value: str) -> str:
    word = value.strip().lower()
    tag = next((t for t, names in _LANGUAGE_NAMES.items() if word in names), word)
    if not _LANGUAGE_TAG.match(tag):
        raise RefusedError(f"`{value}` is not a language tag (`en`, `es`, `pt-BR`) nor a language's name")
    return tag


def read_prefs(repo: Path) -> dict[str, str | None]:
    """The stored preferences, None where nothing is stored."""
    try:
        machine = tomllib.loads(_prefs_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        machine = {}
    try:
        carrier = read_carrier(repo / ".agents") or {}
    except RefusedError:
        carrier = {}
    documentation = _as_dict(carrier.get("language")).get("documentation")
    return {"conversation": machine.get("conversation") if isinstance(machine.get("conversation"), str) else None,
            "questions": machine.get("questions") if isinstance(machine.get("questions"), str) else None,
            "documentation": documentation if isinstance(documentation, str) else None}


def effective_prefs(repo: Path) -> dict[str, str | None]:
    """The preferences as used: the questions follow the conversation unless set apart."""
    stored = read_prefs(repo)
    return {**stored, "questions": stored["questions"] or stored["conversation"]}


def set_pref(repo: Path, key: str, value: str) -> str:
    """Store one preference where it belongs; return the tag stored."""
    if key not in PREF_KEYS and key not in SWITCH_KEYS:
        raise RefusedError(f"`{key}` is not a preference; one of {', '.join([*PREF_KEYS, *SWITCH_KEYS])}")
    if key in SWITCH_KEYS and value not in SWITCH_KEYS[key]:
        raise RefusedError(f"`{key}` takes one of {', '.join(SWITCH_KEYS[key])}")
    tag = value if key in SWITCH_KEYS else _language_tag(value)
    if key in SWITCH_KEYS or PREF_KEYS[key] == "machine":
        path = _prefs_file()
        current = _machine_prefs()
        current[key] = tag
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# The owner's preferences on this machine, written by `bundle.py prefs set`.\n"
                        + "".join(f'{k} = "{v}"\n' for k, v in sorted(current.items()) if isinstance(v, str)),
                        encoding="utf-8")
        return tag
    carrier = repo / ".agents/carrier.toml"
    if not carrier.is_file():
        raise RefusedError("no `.agents/carrier.toml` here: the documentation's language is a carrier's field")
    text = carrier.read_text(encoding="utf-8")
    line = f'documentation = "{tag}"'
    if re.search(r"(?m)^\[language\]\s*$", text):
        section = re.search(r"(?ms)^\[language\]\s*$(.*?)(?=^\[|\Z)", text)
        body = section.group(1)
        body = re.sub(r"(?m)^documentation\s*=.*$", line, body) if re.search(r"(?m)^documentation\s*=", body) else "\n" + line + body
        text = text[:section.start(1)] + body + text[section.end(1):]
    else:
        text = text.rstrip("\n") + f"\n\n[language]\n{line}\n"
    tomllib.loads(text)
    carrier.write_text(text, encoding="utf-8")
    return tag


def prefs_line(repo: Path) -> str:
    """One line for the start of a session: the preferences, or the instruction to ask once."""
    used = effective_prefs(repo)
    if not used["conversation"]:
        return ("Preferences: no conversation language is stored on this machine; ask the owner once, with the next "
                "batch of questions (never mid-task), then store it with `bundle.py prefs set conversation <tag>`.")
    shown = ", ".join(f"{k}: {v}" for k, v in used.items() if v)
    return (f"Preferences (the owner's, stored): {shown}. Speak and ask in these; `bundle.py prefs` shows them and "
            "`prefs set KEY VALUE` changes one when the owner states a change.")


# --- activation: a release received is not yet a release in use ------------------------------------------
# A splice or an update puts a newer release in `.agents/`; what it asks of the repository (its skills installed,
# the received proposals pruned, each change triaged against the repository, a new field decided) used to wait
# until the owner asked for it by hand, carrier by carrier. `activated` in the carrier file names the last version
# whose activation finished: the session start offers the activation while it is behind, and `bundle.py activate`
# runs the part that needs no judgement and prints the part that does.

def _is_home(tree: Path, carrier: dict) -> bool:
    """The home writes releases from its sources and activates each one as it builds it."""
    return not str(carrier.get("upstream") or "").strip() and (tree.parent / "sources/bundle").is_dir()


def activation_gap(repo: Path) -> tuple[str, str | None] | None:
    """(the version held, the version last activated or None) while the first is newer; None when there is nothing
    to activate: no carrier file, no readable version, the home, or an activation already finished."""
    tree = repo / ".agents"
    try:
        carrier = read_carrier(tree)
    except RefusedError:
        return None
    held = bundle_version(tree)
    if carrier is None or held is None or _is_home(tree, carrier):
        return None
    done = str(carrier.get("activated") or "").strip()
    done = done if SEMVER.match(done) else ""
    if done and semver_key(done) >= semver_key(held):
        return None
    return held, done or None


def previous_version(repo: Path, held: str) -> str | None:
    """The version `.agents/README.md` declared before `held`, from git: where a carrier that never recorded an
    activation starts its triage."""
    try:
        shas = str(git(repo, "log", "--format=%H", "-n", "40", "--", ".agents/README.md")).split()
    except (subprocess.CalledProcessError, OSError):
        return None
    for sha in shas:
        try:
            data, _ = read_frontmatter(str(git(repo, "show", f"{sha}:.agents/README.md")), "README.md")
        except (subprocess.CalledProcessError, OSError, FrontmatterError):
            continue
        version = data.get("version")
        if isinstance(version, str) and SEMVER.match(version) and semver_key(version) < semver_key(held):
            return version
    return None


def write_activated(tree: Path, version: str) -> None:
    """Sets `activated` in the carrier file, editing that one line so the file's comments and layout stay."""
    path = tree / CARRIER_FILE
    text = path.read_text(encoding="utf-8")
    line = f"activated = {_toml_str(version)}"
    found = re.search(r"^activated[ \t]*=.*$", text, re.MULTILINE)
    if found:
        text = text[: found.start()] + line + text[found.end():]
    else:
        table = re.search(r"^\[", text, re.MULTILINE)
        cut = table.start() if table else len(text)
        head = text[:cut].rstrip("\n")
        text = head + "\n" + line + "\n" + ("\n" + text[cut:] if table else "")
    tomllib.loads(text)
    path.write_text(text, encoding="utf-8")


def _session_start_wired(repo: Path) -> bool:
    """Whether a session here starts with the bundle's hook: wired in a settings file, or the core plugin installed."""
    files = _settings_files(repo)
    for _, data in files:
        for entry in _as_list(_as_dict(data.get("hooks")).get("SessionStart")):
            if any("hook session-start" in str(_as_dict(h).get("command") or "") for h in _as_list(_as_dict(entry).get("hooks"))):
                return True
    return _plugin_version() is not None


def _plugin_version() -> str | None:
    """The version of the installed core plugin, the newest when several are, or None."""
    registry = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "plugins/installed_plugins.json"
    try:
        entries = _as_list(_as_dict(_as_dict(json.loads(registry.read_text(encoding="utf-8"))).get("plugins")).get(PLUGIN_ID))
    except (OSError, ValueError):
        return None
    versions = [str(_as_dict(e).get("version") or "") for e in entries]
    versions = [v for v in versions if SEMVER.match(v)]
    return max(versions, key=semver_key) if versions else ("" if entries else None)


def plugin_level_line(repo: Path) -> str:
    """What release the installed plugin runs beside what this tree holds, or "" when there is no plugin.

    **Said in a home above all** (`i-5ed7e8-2cf3f2`). A hook this repository edits is not the hook this
    repository runs: the installed plugin wires the same events to the bundle inside its own release, both
    copies fire, and the stricter answer wins. So a change made here to a hook is inert until a release is
    cut and the plugin updated — however green the tests are. The gap was invisible, and a session read its
    own source and believed it; measured once at three releases behind.

    The same line answers which *skill* a prefixed name reaches (`i-5ed7e8-fb52db`): both copies load, the
    bare name is the repository's own and `plugin:name` is the release's, so what the plugin runs is what
    the prefixed name reads. It **reports**, never fails: a plugin behind the tree is the normal state
    between a change and a cut, as it is for any carrier behind the newest tag.
    """
    running = _plugin_version()
    if running is None:
        return ""
    tree = repo / ".agents"
    held = bundle_version(tree) if (tree / "README.md").is_file() else None
    if not held:
        return ""
    shown = running or "a version it does not state"
    if not running:
        return f"the installed plugin runs {shown}; this tree holds {held}"
    behind = semver_key(running) < semver_key(held)
    if not behind:
        return f"the installed plugin runs {running}, level with this tree ({held})"
    return (f"the installed plugin runs {running} and this tree holds {held}: a hook, a skill or an agent "
            f"changed here since {running} is not what a session runs, and `plugin:<name>` reads {running}. "
            "Cut a release and update the plugin to close the gap")


def activate(repo: Path, done: bool = False) -> tuple[list[str], int]:
    """Brings a release the repository received into use: the steps that need no judgement, run, and what is left
    for the agent and the owner, printed. With `done`, records the activation once the bundle verifies."""
    tree = repo / ".agents"
    carrier = read_carrier(tree)
    held = bundle_version(tree)
    if carrier is None or held is None:
        return [f"activate: {tree} holds no adopted bundle ({'no ' + CARRIER_FILE if carrier is None else 'no version'}); "
                "adopting one is the bootstrap, `.agents/method/prompt-bootstrap.md`"], 1
    if _is_home(tree, carrier):
        return ["activate: this is the home, which activates each release as it builds it; nothing to do"], 0
    gap = activation_gap(repo)
    since = (gap[1] or previous_version(repo, held)) if gap else held
    out: list[str] = []
    thin = is_thin(tree)
    if not thin:
        before = {f: f.read_bytes() for f in (repo / SKILLS_INTO).glob("*/SKILL.md")}
        out += [f"  + {rel}" for rel in install_skills(repo, tree)
                if before.get(repo / rel) != (repo / rel).read_bytes()]
        for source in sorted((tree / "agents").glob("*.md")):
            target = repo / AGENTS_FROM / source.name
            if not target.is_file():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
                out.append(f"  + {target.relative_to(repo).as_posix()}")
            elif target.read_text(encoding="utf-8") != source.read_text(encoding="utf-8"):
                out.append(f"  ! {target.relative_to(repo).as_posix()} differs from the release's {source.relative_to(repo).as_posix()}: "
                           "copy it over unless the difference is this repository's own")
    out += [f"  - proposal {pid}: received, {verdict}" for pid, verdict in prune_proposals(tree)]
    record_lineage(tree)
    kinds = [k for k in _as_list(carrier.get("surfaces")) if k in SURFACE_KINDS]
    if kinds:
        written, removed = write_surfaces(repo, kinds)
        out += [f"  + {rel}" for rel in written] + [f"  - {rel}" for rel in removed]
    if (repo / ".githooks").is_dir():
        try:
            hooks_path = str(git(repo, "config", "--get", "core.hooksPath")).strip()
        except subprocess.CalledProcessError:
            hooks_path = ""
        own = [p.name for p in (repo / ".git/hooks").glob("*") if p.is_file() and not p.name.endswith(".sample")] \
            if (repo / ".git/hooks").is_dir() else []
        if not hooks_path and own:
            out.append(f"  ! .githooks/ is not wired, and .git/hooks runs {', '.join(sorted(own))}: setting "
                       "core.hooksPath would switch those off; the owner chooses")
        elif not hooks_path:
            git(repo, "config", "core.hooksPath", ".githooks")
            out.append("  + git config core.hooksPath .githooks")
    wiring: list[str] = []
    wire_hooks(repo, wiring)  # every hook attempted at every activation, each told (the owner, 2026-12-09)
    out += [f"  {'+' if line.endswith(': written') or ': refreshed' in line else '.'} .claude/settings.json: {line}"
            for line in wiring]
    rules: list[str] = []
    # The hooks are half of what the method prescribes; the rules that protect files are the other half, and an
    # activation that wrote only the first used to report itself complete (a carrier, 2026-12-24).
    owed = wire_rules(repo, rules)
    out += [f"  + .claude/settings.json: {line}" for line in rules] + owed
    out += log_store_offer(carrier)  # the session log store, offered apart from the wiring (records step a)
    plugin = _plugin_version()
    if thin and plugin is not None and plugin and semver_key(plugin) < semver_key(held):
        out.append(f"  ! the core plugin is at {plugin}, this repository at {held}: the owner runs "
                   "`claude plugin marketplace update agent-guides` and `claude plugin update ag-core@agent-guides`")
    if not _session_start_wired(repo):
        out.append("  ! no session here starts with the bundle's hook, so the next release will not be offered: wire "
                   "`bundle.py hook session-start` (README.md) or install the core plugin")
    problems = verify_problems(tree, privacy_check(tree))
    out += [f"  x {problem}" for problem in problems]
    if done:
        if problems:
            return out + [f"activate: {held} not recorded as activated while the bundle fails to verify"], 1
        write_activated(tree, held)
        return out + [f"activate: {held} recorded as activated in .agents/{CARRIER_FILE}; commit it through the gate"], 0
    if gap is None:
        return out + [f"activate: {held} is already activated here" + ("; fix what verify found" if problems else "")], \
            1 if problems else 0
    changes = changelog_since(tree, since) if since else ""
    count = len(re.findall(r"^- ", changes, re.MULTILINE))
    head = f"activate: {held}, activated " + (f"at {gap[1]}" if gap[1] else "never") + (f"; the changes since {since}" if since else "")
    left = [
        head + (f": {count} entries" if since else "") + ". What is left, in this order:",
        f"  1. read them: `bundle.py changelog --since {since}`" if since else
        "  1. no earlier version found: read the release's CHANGELOG.md sections this repository has not seen",
        "  2. give each a verdict against this repository (`.agents/method/prompt-update.md`, *The triage*), reading "
        "`adapted` and `declined` first: a refusal stays refused unless the release changed its reason",
        "  3. apply what is yours to decide; ask the owner, in one message, only what changes what a person sees, the "
        "stack, content the owner wrote, or an `adapted` or `declined` entry",
        "  4. a log entry (`bundle.py new entry`) with every verdict; then `bundle.py activate --done` and commit through "
        "this repository's gate",
    ]
    through = str(carrier.get("harvested_through") or "")
    if through:
        left.append(f"  . last harvest through {through}: if this repository's own records changed since, offer the "
                    "harvest (`prompt-harvest.md`) as a session of its own, after this one")
    return out + left + ([f"  . verify fails ({len(problems)}): fix it before `--done`"] if problems else []), 0


JUDGE_PROMPT = ("You review one edit an agent just made. The hook input is: $ARGUMENTS. If the edited file is not "
                "source code (Markdown, JSON, TOML, YAML, plain text, a lock file), return {\"ok\": true}. Otherwise "
                "judge only the changed lines against these principles, which no linter covers: one decision kept in "
                "one place; no wrapper, adapter or option that serves a single caller; a state that should never exist "
                "is fixed at its cause, not hidden by a guard, retry or default; a state change is safe to run twice; "
                "names say what a thing is. Return {\"ok\": true} unless a principle is clearly broken. When one is, "
                "return {\"ok\": false, \"reason\": \"<the principle>, <file>:<line>: <one sentence on the fix>\"}. "
                "Never report style, taste or anything a test or linter would catch.")
GUARD_SPARE_RUN = (' || python3 "${XDG_CACHE_HOME:-$HOME/.cache}/agent-guides/guard/bundle.py" hook guard --spare '
                   '--repo "$CLAUDE_PROJECT_DIR"')  # the last copy that ran, when this one cannot start
WIRED_TOOL = '"$CLAUDE_PROJECT_DIR/.agents/tools/bundle.py"'  # the carrier's own tool, as its settings call it


# Each hook's limit (the owner, 2026-12-09: "no command should fail on a timeout; leave a very generous margin where
# one is needed"). A limit only bounds a hang, and is set many times above the cost measured under load: the host
# cancels a hook past its limit and carries on, so a limit decides only how long the session waits on a hook that hangs;
# a command hook that states none gets the host's default, 600 s, so a limit equal to it is noise. A hook that caps
# its own work and always exits cleanly states none.
# Measured on the home, 2026-12-09, median of three wall times, idle: session-start 0.44 s, prompt 0.39, guard 0.37,
# question 0.49, delegate 0.35, redact 0.35, after-edit 1.1 (one Markdown file), stop 0.6 (19 s before its quick mode);
# under a load average of about 80 the same hooks took 0.8-2.0 s, after-edit 3.5 and stop 1.3.
HOOK_LIMITS: dict[str, tuple[int | None, str]] = {
    "session-start": (60, "about 2 s under load; a hang guard. On expiry the session starts without its situation"),
    "prompt": (60, "about 1.5 s under load; a hang guard. On expiry the request goes on without the bundle's rows"),
    "guard": (60, "about 2 s under load, and its own budget, GUARD_BUDGET, asks before this limit; on expiry the host "
                  "would run the command unguarded, so the guard answers first"),
    "edit": (60, "about 1 s under load: it reads the payload, never the disk. A judged guard carries no blanket "
                 "rule, so on expiry the host would take the edit ungated; the fallback answers `ask` instead"),
    "question": (60, "about 1 s under load; a hang guard. On expiry the question is shown unchecked"),
    "delegate": (60, "about 1 s under load; a hang guard. On expiry the launch passes uncounted"),
    "redact": (60, "about 1 s under load; on expiry the host shows the output unredacted, so never short"),
    "after-edit": (None, "caps each declared check at AFTER_EDIT_BUDGET_S and always exits cleanly, naming a check it cut"),
    "stop": (None, "runs only the close's quick checks, caps them at STOP_BUDGET_S, and always exits cleanly"),
}
JUDGE_LIMIT = 60  # the judge is a model call: a generous bound on the wait; on expiry the edit stands unjudged
HOOK_FULL = {"stop": "python3 .agents/tools/bundle.py close"}  # what runs in full what a hook could not; else verify


def hook_full_command(event: str) -> str:
    return HOOK_FULL.get(event, "python3 .agents/tools/bundle.py verify")


def hook_fallback(event: str) -> str:
    """Appended to a wired hook but the guard's: a tool that cannot start (no python3 of 3.11 or newer, or one that
    does not parse) ends in one line and a clean exit, never in an error the host shows as a failed hook."""
    message = json.dumps({"systemMessage": f"bundle.py hook {event} could not start (no python3 of 3.11 or newer, or a "
                                           f"tool that does not parse); the full checks: {hook_full_command(event)}"})
    return f" || printf '%s\\n' {shlex.quote(message)}"


def bundle_hooks(tool: str, from_plugin: bool = False) -> dict:
    """The bundle's hooks as the host's settings hold them, run by `tool`: the core plugin's copy and the one the
    activation writes into a carrier's settings come from this one table, so the two never drift. Each limit is
    `HOOK_LIMITS`'s, with its reason there. The plugin's copy says so (`--from-plugin`), and the project's copy yields
    to it at run time (`plugin_runs_hook`)."""
    def run(event: str) -> dict:
        limit = HOOK_LIMITS[event][0]
        command = f'python3 {tool} hook {event} --repo "$CLAUDE_PROJECT_DIR"' + (" --from-plugin" if from_plugin else "")
        command += (GUARD_SPARE_RUN + GUARD_FALLBACK if event == "guard"
                    else EDIT_FALLBACK if event == "edit" else hook_fallback(event))
        return {"type": "command", **({"timeout": limit} if limit else {}), "command": command}

    return {
        "SessionStart": [{"hooks": [run("session-start")]}],
        "UserPromptSubmit": [{"hooks": [run("prompt")]}],
        "PreToolUse": [{"matcher": "Bash", "hooks": [run("guard")]},
                       {"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [run("edit")]},
                       {"matcher": QUESTION_TOOL, "hooks": [run("question")]},
                       {"matcher": "|".join(DELEGATE_TOOLS), "hooks": [run("delegate")]}],
        "SubagentStart": [{"hooks": [run("delegate")]}],
        "SubagentStop": [{"hooks": [run("delegate")]}],
        "PostToolUse": [{"matcher": "Edit|Write|MultiEdit|NotebookEdit",
                         "hooks": [run("after-edit"),
                                   {"type": "prompt", "model": "claude-haiku-5-5", "timeout": JUDGE_LIMIT, "continueOnBlock": True,
                                    "prompt": JUDGE_PROMPT}]},
                        # `d-5ed7e8-737376`: a secret's value and its encodings replaced in what the model is shown,
                        # on every tool whose output carries text: a command's, a file's, a search's
                        {"matcher": "Bash|Read|Grep|BashOutput|TaskOutput", "hooks": [run("redact")]}],
        "Stop": [{"hooks": [run("stop")]}],
    }


def hooks_declined(tree: Path) -> bool:
    """Whether the carrier file's `declined` refuses the bundle's hooks: an entry beginning `hooks`."""
    return any(isinstance(e, str) and re.match(r"hooks(?:[\s:]|$)", e.strip().casefold())
               for e in _as_list((read_carrier(tree) or {}).get("declined")))


def hook_kept_by_carrier(repo: Path, name: str) -> str:
    """The carrier file's `adapted` or `declined` entry that names one of the bundle's hooks as its own, an entry
    beginning `hook NAME` (`hook stop: wrapped here, warns, no limit`), as `key "entry"`; or "" when none does. `hooks`
    declines them all (`hooks_declined`)."""
    carrier = read_carrier(repo / ".agents") or {}
    return next((f'{key} "{e}"' for key in ("adapted", "declined") for e in _as_list(carrier.get(key))
                 if isinstance(e, str) and re.match(rf"hook\s+{re.escape(name)}(?:[\s:]|$)", e.strip().casefold())), "")


def _wraps_hook(repo: Path, command: str, name: str) -> bool:
    """Whether a carrier's own hook command runs a script of the repository that calls `hook NAME` itself: a wrapper
    around the bundle's hook is the carrier's wiring of it, never a reason to add the bundle's beside it."""
    try:
        words = shlex.split(command.replace("$CLAUDE_PROJECT_DIR", str(repo)).replace("${CLAUDE_PROJECT_DIR}", str(repo)))
    except ValueError:
        return False
    for word in words:
        path = Path(word) if Path(word).is_absolute() else repo / word
        try:
            if path.suffix and path.is_file() and path.resolve().is_relative_to(repo.resolve()) \
                    and path.name != "bundle.py" and path.stat().st_size < 1_000_000 \
                    and re.search(rf"bundle\.py['\"]?(?:\s*,\s*|\s+)['\"]?hook['\"]?(?:\s*,\s*|\s+)['\"]?"
                                  rf"{re.escape(name)}\b", path.read_text(encoding="utf-8", errors="replace")):
                return True
        except OSError:
            continue
    return False


# What earlier releases' `activate --wire` wrote, read from the history of `bundle_hooks` (0.0.44, the only release
# before the limits were chosen per hook): each hook's limit, and the guard's ending before its spare copy.
EARLIER_LIMITS = {"session-start": {20}, "prompt": {20}, "guard": {10}, "question": {10}, "delegate": {10},
                  "redact": {20}, "after-edit": {120}, "stop": {60},
                  "edit": set()}  # new in 0.0.47: no earlier release wrote a limit for it
EARLIER_GUARD_FALLBACK = (" || printf '%s\\n' '{\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", "
                          "\"permissionDecision\": \"ask\", \"permissionDecisionReason\": \"guard: it could not run here "
                          "(an interpreter older than 3.11, or no python3); the owner decides\"}}'")


def _refresh_wired_hooks(repo: Path, hooks: dict) -> dict[tuple[str, str], str]:
    """Brings each entry exactly as a release wrote it, its command and its limit, to the current command and limit
    (`HOOK_LIMITS`, `JUDGE_LIMIT`), in place; any other command or limit is the carrier's choice and stays
    (`p-81358017b5`), and so does a hook its carrier file names. Returns {(event, hook): what was done} for each
    entry of the bundle's it read: `refreshed`, `current`, or kept as the carrier's."""
    generated = {re.search(r" hook ([a-z-]+) ", h["command"]).group(1): h for es in bundle_hooks(WIRED_TOOL).values()
                 for e in es for h in e["hooks"] if "command" in h}
    done: dict[tuple[str, str], str] = {}
    for event, entries in hooks.items():
        for entry in _as_list(entries):
            for hook in _as_list(_as_dict(entry).get("hooks")):
                if not isinstance(hook, dict):
                    continue
                if hook.get("type") == "prompt" and hook.get("prompt") == JUDGE_PROMPT and hook.get("timeout") == 30:
                    hook["timeout"] = JUDGE_LIMIT  # 0.0.44's judge limit
                    done[(event, "judge")] = "refreshed"
                if not isinstance(hook.get("command"), str):
                    continue
                name = next((n for n, h in generated.items() if hook["command"].startswith(h["command"].split(" || ")[0])), "")
                if not name or hook_kept_by_carrier(repo, name):
                    continue
                current, limit = generated[name]["command"], generated[name].get("timeout")
                base = current.split(" || ")[0]
                ending = hook["command"][len(base):].removeprefix(" --from-plugin")
                endings = {"", current[len(base):]} | ({EARLIER_GUARD_FALLBACK, GUARD_SPARE_RUN + EARLIER_GUARD_FALLBACK}
                                                       if name == "guard" else set())
                if ending not in endings or hook.get("timeout") not in EARLIER_LIMITS[name] | {limit}:
                    done[(event, name)] = "kept, the repository's own command or limit"
                    continue
                if hook["command"] == current and hook.get("timeout") == limit:
                    done[(event, name)] = "current"
                    continue
                hook["command"] = current
                if limit:
                    hook["timeout"] = limit
                else:
                    hook.pop("timeout", None)
                done[(event, name)] = "refreshed, its command and limit to this release's"
    return done


# What artifact 4 prescribes for every carrier, beyond its hooks: a `deny` on a file only a tool writes, an `ask`
# on the guards, and the attribution the host otherwise adds by default. A carrier's own secrets file and runtime
# data folder are named by its owner, who alone knows their paths; the printed step says so.
# `.githooks/` carries no blanket rule: `hook edit` judges it by direction (`d-5ed7e8-c525eb`).
ACTIVATION_RULES: dict = {
    "permissions": {"deny": ["Edit(/.agents/SHA256SUMS)"],
                    "ask": ["Edit(/.claude/hooks/**)", "Edit(/.claude/settings.json)",
                            "Edit(/.claude/settings.local.json)"]},
    "attribution": {"commit": "", "pr": "", "sessionUrl": False},
}


def write_settings(path: Path, data: dict) -> None:
    """The one place a settings file is written, so a host that refuses it is caught in one place.

    An assistant may deny every edit of its own permission file through a classifier that runs *before* the file's
    own rules, so no rule inside it can grant what was already denied (a carrier, 2026-12-24, four refusals in one
    session). A step a host can refuse has to survive being refused, so every caller catches this and prints.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def wire_rules(repo: Path, report: list[str] | None = None) -> list[str]:
    """Merges `ACTIVATION_RULES` into the repository's settings, keeping every rule already there.

    Returns the lines to print: nothing when it wrote them, and the block itself, literally, when it could not.
    """
    say = report.append if report is not None else (lambda _: None)
    path = repo / ".claude/settings.json"
    if path.is_symlink():
        return []  # it may point outside the repository; the owner wires such a file by hand
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    wanted, added = json.loads(json.dumps(ACTIVATION_RULES)), []
    rules = data.setdefault("permissions", {}) if isinstance(data.get("permissions", {}), dict) else {}
    data["permissions"] = rules
    for kind, entries in wanted["permissions"].items():
        held = rules.setdefault(kind, []) if isinstance(rules.get(kind, []), list) else []
        rules[kind] = held
        for rule in entries:
            if rule not in held:
                held.append(rule)
                added.append(f"{kind} {rule}")
    if "attribution" not in data:
        data["attribution"] = wanted["attribution"]
        added.append("attribution")
    if not added:
        return []
    try:
        write_settings(path, data)
    except (OSError, PermissionError) as exc:  # the host refused: the step survives by being printed
        block = json.dumps(wanted, indent=2, ensure_ascii=False)
        lines = [f"  ! the rules the method prescribes were not written ({type(exc).__name__}): a host may deny an "
                 f"agent its own permission file before any rule in it is read. Merge this into "
                 f"{path.relative_to(repo).as_posix()} yourself, and add a `deny` for this repository's secrets "
                 f"file and its runtime data folder, whose paths only you know:"]
        lines += ["      " + line for line in block.splitlines()]
        return lines
    say(f"rules written: {', '.join(added)}")
    return []


def wire_hooks(repo: Path, report: list[str] | None = None) -> list[str]:
    """Writes into `.claude/settings.json` each of the bundle's hooks the repository's settings do not already run,
    beside its own hooks and never over them, and brings an entry an earlier release wrote to this release's command
    and limit; returns the events it wrote or refreshed (`d-5ed7e8-232dd8`). A judge prompt is added only where the
    repository runs none of its own; a carrier that declines `hooks` is left alone. Every hook is attempted (the
    owner, 2026-12-09): `report`, when given, gets one line per hook saying what was done with it, or why it was kept."""
    say = report.append if report is not None else (lambda line: None)
    declined = next((e for e in _as_list((read_carrier(repo / ".agents") or {}).get("declined"))
                     if isinstance(e, str) and re.match(r"hooks(?:[\s:]|$)", e.strip().casefold())), None)
    if declined is not None:
        say(f'the bundle\'s hooks: kept, the carrier file\'s declined "{declined}"')
        return []
    present = [d for shown, d in _settings_files(repo) if shown != "the user settings"]
    path = repo / ".claude/settings.json"
    if path.is_symlink():
        say("the bundle's hooks: not written, .claude/settings.json is a link the owner wires by hand")
        return []  # it may point outside the repository; the owner wires such a file by hand
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except (ValueError, OSError):
        say("the bundle's hooks: not written, .claude/settings.json does not read as JSON")
        return []
    if not isinstance(data, dict) or not isinstance(data.setdefault("hooks", {}), dict):
        say("the bundle's hooks: not written, .claude/settings.json holds no `hooks` object the host would read")
        return []
    hooks = data["hooks"]

    def runs(event: str, test) -> bool:
        return any(test(_as_dict(h)) for d in present for e in _as_list(_as_dict(d.get("hooks")).get(event))
                   for h in _as_list(_as_dict(e).get("hooks")))

    refreshed = _refresh_wired_hooks(repo, hooks)
    added = [event for (event, _), what in refreshed.items() if what.startswith("refreshed")]
    for event, entries in bundle_hooks(WIRED_TOOL).items():
        if not isinstance(hooks.get(event, []), list):
            say(f"the bundle's hooks on {event}: kept, the repository's `{event}` is not a list the host would read")
            continue  # a shape the host would not read either; left as the repository wrote it
        for entry in entries:
            name = next(re.search(r" hook ([a-z-]+) ", h["command"]).group(1) for h in entry["hooks"] if "command" in h)
            kept = hook_kept_by_carrier(repo, name)
            if kept:
                say(f"hook {name} on {event}: kept, the carrier file's {kept}")
                continue  # `p-81358017b5`: an `adapted` or `declined` entry naming the hook is the carrier's choice
            if (event, name) in refreshed:
                say(f"hook {name} on {event}: {refreshed[(event, name)]}")
                continue
            if runs(event, lambda h, n=name: f"hook {n} " in str(h.get("command") or "") + " "):
                say(f"hook {name} on {event}: kept, the repository's own command or limit")
                continue
            if runs(event, lambda h, n=name: _wraps_hook(repo, str(h.get("command") or ""), n)):
                say(f"hook {name} on {event}: kept, the repository's own command runs it")
                continue
            keep = [h for h in entry["hooks"] if h.get("type") != "prompt" or not runs(event, lambda x: x.get("type") == "prompt")]
            hooks.setdefault(event, []).append({**entry, "hooks": keep})
            added.append(event)
            say(f"hook {name} on {event}: written")
    for (event, name), what in refreshed.items():
        if name == "judge":  # the second review of 2026-12-09: refreshed, and told like every other hook
            say(f"judge prompt on {event}: {what}, its limit to {JUDGE_LIMIT} s")
    if added:
        try:
            write_settings(path, data)
        except (OSError, PermissionError) as exc:  # the same refusal the rules survive: say it, never crash
            say(f"hooks not written ({type(exc).__name__}): a host may deny an agent its own settings file; "
                "the owner wires them, or names another path for them in the carrier file")
            return []
    return added


def _tool_version() -> str | None:
    """The release this running tool belongs to: the repository's own, or the machine's plugin."""
    return bundle_version(OWN_BUNDLE)


def _carry_branches(repo: Path) -> list[str]:
    """Branches named for a carried release, newest version first: local ones, and those on a remote the home may
    have pushed and nobody checked out here (`p-664cad3633`), one per version, by its local name when both exist."""
    try:
        refs = str(git(repo, "for-each-ref", "--format=%(refname)", "refs/heads/chore/", "refs/remotes/")).split()
    except (subprocess.CalledProcessError, OSError):
        return []
    found: dict[str, str] = {}
    for ref in refs:  # `refs/heads/` sorts before `refs/remotes/`, so a local branch is seen first
        m = re.fullmatch(r"refs/(?:heads/|remotes/(?P<remote>[^/]+)/)chore/agent-guides-(?P<v>\d+\.\d+\.\d+)", ref)
        if m and m.group("v") not in found:
            found[m.group("v")] = (f"{m.group('remote')}/" if m.group("remote") else "") + f"chore/agent-guides-{m.group('v')}"
    return [found[v] for v in sorted(found, key=semver_key, reverse=True)]


def activation_line(repo: Path) -> str:
    """What the session start says about the release here: an activation to offer, a bootstrap to offer, a carry
    waiting on a branch, or nothing."""
    tree = repo / ".agents"
    if (tree / "README.md").is_file() and not (tree / CARRIER_FILE).is_file() and bundle_version(tree):
        return (f"Release: this repository holds agent-guides {bundle_version(tree)} without having adopted it. At the "
                "owner's first message, offer in one question to adopt it (`.agents/method/prompt-bootstrap.md`).")
    gap = activation_gap(repo)
    tool = _tool_version()
    held = bundle_version(tree)
    carrier = read_carrier(tree) if (tree / CARRIER_FILE).is_file() else None
    if (carrier is not None and held and tool and SEMVER.match(tool) and semver_key(held) < semver_key(tool)
            and not _is_home(tree, carrier)):
        # The repository's own release predates the tool running this hook (the machine's plugin): that release has
        # no `activate`, so what to offer is the newer release, carried on a branch or not carried yet.
        # A carry of a release this checkout already holds, or an older one, is stale, not waiting.
        branches = [b for b in _carry_branches(repo) if semver_key(b.rsplit("-", 1)[1]) > semver_key(held)]
        if branches:
            return (f"Release: this repository's checkout holds agent-guides {held}, and `{branches[0]}` carries a "
                    "newer one, not merged. At the owner's first message, offer in one question to review that branch "
                    "and merge it by the repository's own rules, then activate it; then answer their message.")
        return (f"Release: this repository holds agent-guides {held}, older than the {tool} this machine runs; it "
                "gets the newer release from the home's next carry, or through `.agents/incoming/` "
                "(`incoming/README.md`). Say so once if the owner asks about the bundle.")
    if gap is None:
        return ""
    return (f"Release: this repository holds agent-guides {gap[0]}, activated " + (f"at {gap[1]}" if gap[1] else "never")
            + ". At the owner's first message, offer in one question to activate it now (the `activate` skill: "
            "`bundle.py activate` runs what needs no judgement and prints what is left), then answer their message.")


ROADMAPS = ("docs/roadmap.md", "meta/roadmap.md", "ROADMAP.md", "roadmap.md")  # where a repository keeps its state
HANDOFFS = ("docs/handoff.md", "docs/hand-off.md", "HANDOFF.md")
WHERE_HEADINGS = re.compile(r"^##\s+(?:where we are|dónde estamos|donde estamos)\s*$", re.IGNORECASE | re.MULTILINE)
WHERE_BUDGET = 600  # characters of the section's opening; the rest is read from the file


def where_we_are_line(repo: Path) -> str:
    """The opening of the repository's *Where we are*, cut at its budget, with the file to read the rest in and the
    hand-off beside it, so a session starts from the state the last one left (`d-5ed7e8-2cf493`)."""
    for rel in ROADMAPS:
        try:
            text = (repo / rel).read_text(encoding="utf-8")
        except OSError:
            continue
        found = WHERE_HEADINGS.search(text)
        if not found:
            continue
        rest = text[found.end():]
        end = re.search(r"^##\s", rest, re.MULTILINE)
        body = " ".join(rest[: end.start() if end else len(rest)].split())
        cut = len(body) > WHERE_BUDGET
        body = body[:WHERE_BUDGET].rsplit(" ", 1)[0] + " ..." if cut else body
        handoff = next((h for h in HANDOFFS if (repo / h).is_file()), None)
        return (f"Where we are ({rel}): {body}" + (f" (read the rest in {rel})" if cut else "")
                + (f" Hand-off: {handoff}." if handoff else ""))
    return ""


def hook_session_start(repo: Path, event: dict) -> str:
    """The session's situation, the owner's preferences, a release waiting to be activated and where the work
    stands, stated once at its start and again after a compaction.

    It also forgets what the session was told once, so a compaction or a resume says it again: this hook fires
    on both, and the once-a-session notices are exactly the ones a compaction drops (a review, 2026-12-22, found
    the index pointer lost for the rest of a compacted session, and announced once per clone where the host
    exports no session id).
    """
    _hook_forget_said(repo)
    return _hook_cap("\n".join(line for line in (HOOK_SITUATION, prefs_line(repo), activation_line(repo),
                                                 plugin_level_line(repo), where_we_are_line(repo)) if line))


def _hook_forget_said(repo: Path) -> int:
    """Clear this session's once-a-session marks, and any left by a session long gone.

    **Never raises, whatever it is pointed at.** The first version caught only `OSError`, and `_now_dir` asks
    git where the common directory is: outside a repository that raises `CalledProcessError`, and the whole
    session-start hook died with it. A hook never stops the work (`d-5ed7e8-5a78ef`), least of all this one,
    whose only job is to forget something.
    """
    gone = 0
    try:
        folder = _now_dir(repo) / "said"
        if not folder.is_dir():
            return 0
        sid = now_session_id(None)
        stale = time.time() - NOW_SAID_KEEP_DAYS * SECONDS_A_DAY
        for mark in folder.iterdir():
            try:
                if mark.name.startswith(f"{sid}.") or mark.stat().st_mtime < stale:
                    mark.unlink()
                    gone += 1
            except OSError:
                continue
    except (OSError, ValueError, RefusedError, subprocess.SubprocessError):
        return gone
    return gone


def hook_prompt(repo: Path, event: dict) -> str:
    """Where the index is, and when to read it. The hook no longer decides which note applies (`d-5ed7e8-6bf821`).

    It used to run the keyword router on every prompt and inject the rows it matched. Measured over sixty days of
    one machine's transcripts, that put on the order of a thousand card citations into prompts and about 2% were
    followed by the card being opened; the ten most-cited held about 70% of the citations and were opened none
    (`meta/reviews/2026-12-22-does-the-card-router-retrieve.md`). The cost was not the saving it looked like
    either: a few lines on every prompt, across a session's turns, comes to more than reading the index's table
    once. So the model reads the Markdown and decides, and the hook only says where it is, once per session.
    """
    tree = next((t for t in (repo / ".agents", OWN_BUNDLE, release_tree(repo / ".agents"))
                 if (t / "knowledge/INDEX.md").is_file()), None)
    prompt = str(event.get("prompt") or "")
    if not prompt.strip() or tree is None:
        return ""
    if _hook_said_once(repo, "index"):
        return ""
    index = tree / "knowledge/INDEX.md"
    shown = index.relative_to(repo).as_posix() if index.resolve().is_relative_to(repo.resolve()) else str(index)
    return _hook_cap(
        f"The bundle's knowledge index is `{shown}`. Read its *By what you are about to do* table before a design "
        "decision that touches state, a contract, data, security or verification, and decide yourself which row "
        "applies; a typo, a text or a local rename consults nothing. The index is in English whatever language the "
        "request uses. This is said once per session, not on every prompt.")


def _hook_said_once(repo: Path, what: str) -> bool:
    """Whether this session has already been told `what`; marks it as told. Best effort: a hook never fails."""
    try:
        folder = _now_dir(repo) / "said"
        folder.mkdir(parents=True, exist_ok=True)
        mark = folder / f"{now_session_id(None)}.{what}"
        if mark.exists():
            return True
        mark.write_text("", encoding="utf-8")
        return False
    except (OSError, ValueError, RefusedError, subprocess.SubprocessError):
        return False  # "not said yet": a hook that cannot remember says it again rather than staying silent


def _after_edit_commands(repo: Path) -> list[str]:
    """The checks a carrier declares for an edited file, `[hooks] after_edit` in its carrier file, `{file}` replaced."""
    carrier = read_carrier(repo / ".agents") if (repo / ".agents").is_dir() else None
    hooks = (carrier or {}).get("hooks") or {}
    commands = hooks.get("after_edit") if isinstance(hooks, dict) else None
    return [c for c in commands if isinstance(c, str)] if isinstance(commands, list) else []


def _after_edit_privacy_applies(repo: Path, path: Path) -> bool:
    """Whether the after-edit privacy check reads this file (`p-dc1df05ff1`): in a carrier that declares itself
    `visibility = "private"`, only what leaves it, the bundle folder and its proposals, since its own documents
    name versions, counts and ids on purpose and a check that fires on each of them gets switched off, with the
    lint wired beside it; everywhere in any other carrier."""
    try:
        visibility = (read_carrier(repo / ".agents") or {}).get("visibility", "")
    except RefusedError:
        return True
    if visibility != "private":
        return True
    try:
        return path.resolve().is_relative_to((repo / ".agents").resolve())
    except OSError:
        return True


AFTER_EDIT_BUDGET_S = 120  # seconds for each check a carrier declares; one past it is named, and the work goes on
AFTER_EDIT_DEADLINE_S = 300  # seconds for all of them together, well under the host's 600 s default; the rest are named


def hook_after_edit(repo: Path, event: dict) -> str:
    """What the checks find in the file just edited: a leak or a warning, a Markdown problem, a carrier's own check."""
    tool_input = event.get("tool_input") or {}
    raw = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    path = Path(raw)
    if not raw or not path.is_file() or not (repo / ".agents" / CARRIER_FILE).is_file():
        return ""
    found: list[str] = []
    if _after_edit_privacy_applies(repo, path):
        report = privacy_check(paths=[path])
        # the line, and for a warning what to do, so the next edit rewords it instead of the commit refusing it
        # (`i-5ed7e8-15c154`); `where` is `path:line`
        found += [f"privacy {f.level} {f.rule}: {f.match}, line {f.where.rsplit(':', 1)[-1]}"
                  + ("; reword it as a ratio or an order of magnitude" if f.level == "WARN" else "")
                  for f in report.findings]
    if path.suffix == ".md":
        problems, _ = docs_lint(path)
        found += [f"docs: {p}" for p in problems]
    deadline = time.monotonic() + AFTER_EDIT_DEADLINE_S
    for command in _after_edit_commands(repo):
        left = deadline - time.monotonic()
        if left <= 0:  # the review of 2026-12-09: one deadline for all, so the host never cancels the hook
            found.append(f"`{command}` not run: the checks used their {AFTER_EDIT_DEADLINE_S:g} s here; run it yourself")
            continue
        limit = min(AFTER_EDIT_BUDGET_S, left)
        try:
            done = subprocess.run(command.replace("{file}", shlex.quote(str(path))), shell=True, cwd=repo,
                                  capture_output=True, text=True, timeout=limit)
        except subprocess.TimeoutExpired:  # a check cut is named, never lost: the agent runs it whole
            found.append(f"`{command}` did not finish within {limit:g} s here; run it yourself")
            continue
        if done.returncode != 0:
            tail = (done.stdout + done.stderr).strip().splitlines()[-6:]
            found += [f"`{command}` exited {done.returncode}"] + [f"  {line}" for line in tail]
    if not found:
        return ""
    return _hook_cap(f"After the edit of {path.name}, the checks found (fix it, or answer a warning on its line):\n"
                     + "\n".join(f"- {line}" for line in found))


def _stop_seen_file(repo: Path) -> Path:
    git_dir = Path(git(repo, "rev-parse", "--path-format=absolute", "--git-dir").strip())
    return git_dir / "agent-guides" / "stop-seen.json"


STOP_BUDGET_S = 30.0  # seconds: the stop's own cap on quick checks that take about 1 s under load; it never blocks


class StopBudgetSpent(Exception):
    """The stop's quick checks ran past `STOP_BUDGET_S`."""


def _stop_capped(work: Callable[[], list[CloseStep]]) -> list[CloseStep]:
    """`work()` within `STOP_BUDGET_S`, or `StopBudgetSpent`; the alarm also ends a child the checks wait on."""
    import signal
    import threading
    if threading.current_thread() is not threading.main_thread() or not hasattr(signal, "setitimer"):
        return work()

    def expire(signum: int, frame: object) -> None:
        raise StopBudgetSpent(f"did not finish within {STOP_BUDGET_S:g} s")

    previous = signal.signal(signal.SIGALRM, expire)
    signal.setitimer(signal.ITIMER_REAL, STOP_BUDGET_S)
    try:
        return work()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous if previous is not None else signal.SIG_DFL)


def hook_stop(repo: Path, event: dict, steps: Callable[[], list[CloseStep]] | None = None) -> str:
    """The close's quick checks that fail, told once per session and per set of failures, never in a loop, always as
    a message that lets the session end (the owner, 2026-12-09: the stop never blocks, neither by failing nor by
    waiting). What reads every file or every transcript, or asks the forge, belongs to `bundle.py close` and the gate;
    whatever happens to the quick checks (too slow, broken) ends in one line naming the close."""
    if event.get("stop_hook_active") or not (repo / ".agents" / CARRIER_FILE).is_file():
        return ""  # a plugin's hook runs in every repository; one with no bundle has no close to check
    try:
        found = _stop_capped(steps or (lambda: close_report(repo, fast=True)))
    except Exception as exc:  # noqa: BLE001 - the stop informs; it never stops the session
        why = str(exc).strip().splitlines()[0][:160] if str(exc).strip() else ""
        reason = str(exc) if isinstance(exc, StopBudgetSpent) else f"could not run ({type(exc).__name__}: {why})"
        return json.dumps({"systemMessage": f"bundle.py hook stop: the close's quick checks {reason}; nothing was "
                                            f"held; the full checks: {hook_full_command('stop')}"})
    failed = [s for s in found if s.failed]
    if not failed:
        return ""
    key = ",".join(sorted(s.name for s in failed))
    session = str(event.get("session_id") or "")
    try:
        seen_file = _stop_seen_file(repo)
        seen = json.loads(seen_file.read_text(encoding="utf-8")) if seen_file.is_file() else {}
    except (OSError, ValueError, subprocess.CalledProcessError):
        seen_file, seen = None, {}
    if seen.get(session) == key:
        return ""
    if seen_file is not None:
        seen[session] = key
        try:
            seen_file.parent.mkdir(parents=True, exist_ok=True)
            seen_file.write_text(json.dumps(seen), encoding="utf-8")
        except OSError:
            pass  # told again at the next stop, which is better than not told
    lines = [f"Before stopping: these quick checks of the close fail (all of them: `{hook_full_command('stop')}`). "
             "Fix what is yours, or say why not:"]
    for step in failed:
        lines.append(f"- {step.name}: " + "; ".join(step.lines[:2]))
    # `p-96c486f136`, then the owner (2026-12-09): the stop informs and lets the session end, a real leak included;
    # the commit and push hooks hold a leak at the act, where it can still be stopped.
    return json.dumps({"systemMessage": _hook_cap("\n".join(lines))})


# --- secrets: a value the owner types, a command uses, and the agent never sees --------------------------
# `d-5ed7e8-e377bc`: a value lives in the system keychain (macOS `security`, Linux `secret-tool`; a file readable by
# the owner alone, outside every repository, only where neither exists) and enters it only through a hidden-input
# dialog the owner types into. `d-5ed7e8-89b299`: one command over any source, a keychain service or a dotenv file:
# the agent sees the keys and whether each is set, runs a command with the values in that child's environment only,
# and adds, renames or removes a key; nothing here prints a value or its length. `d-5ed7e8-737376`: the guard admits
# only the known forms of `secret run`, and `hook redact` replaces a value and its encodings in what a command printed.

SECRET_KEY = re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*$")
SECRET_MIN = 8  # a shorter value (a port, a flag) is never redacted: it would match unrelated text everywhere
DOTENV_NAME = re.compile(r"^(?:\.env(?:\..+)?|.+\.env|\.envrc)$")  # a source that is a file must be named as one
SECRET_SERVICE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$")
SECRET_SESSION_DAYS = 7  # a session's record of the sources it used is dropped after this many days
DAY_SECONDS = 24 * 60 * 60
SECRET_USAGE = ("usage: bundle.py secret keys SOURCE | ask SOURCE KEY | rm SOURCE KEY | mv SOURCE OLD NEW"
                " | run SOURCE... -- CMD...   (SOURCE: keychain:SERVICE, or a dotenv file's path)")
_DOTENV_KEY = re.compile(r"^(\s*(?:export\s+)?)([A-Za-z_][A-Za-z0-9_.-]*)\s*=\s*")


class SecretError(Exception):
    """A `secret` command refused: said once, and never with a value."""


def _secrets_dir() -> Path:
    """This machine's folder for the keychain's key index, the sessions' records and the file keychain."""
    return _config_dir() / "secrets"


def _private_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(path, 0o700)
    return path


def _write_private(path: Path, text: str) -> None:
    """Replace a file at once, readable by the owner alone (`0o600`) from its first byte; a link is written through
    to its target, and stays a link."""
    path = Path(os.path.realpath(path))
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.unlink(missing_ok=True)
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as out:
            out.write(text)
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    os.chmod(path, 0o600)


def _dotenv_value(rest: str, lines: list[str], at: int) -> tuple[str, int, str]:
    """The value written after `=` on line `at`, the line it ends on, and what follows it there (a comment): a quoted
    value may span lines; an unquoted one ends at a ` #` comment."""
    if rest[:1] in ("'", '"', "`"):
        quote, body, line, text = rest[0], [], at, rest[1:]
        while True:
            k = 0
            while k < len(text):
                ch = text[k]
                if quote == '"' and ch == "\\" and k + 1 < len(text):
                    nxt = text[k + 1]
                    body.append({"n": "\n", "r": "\r", "t": "\t"}.get(nxt, nxt if nxt in '"\\$`' else "\\" + nxt))
                    k += 2
                    continue
                if ch == quote:
                    return "".join(body), line, text[k + 1:]
                body.append(ch)
                k += 1
            line += 1
            if line >= len(lines):
                return rest.strip(), at, ""  # never closed: the line's text as it stands
            body.append("\n")
            text = lines[line]
    comment = re.search(r"\s#", rest)
    return (rest[:comment.start()] if comment else rest).strip(), at, rest[comment.start():] if comment else ""


def _dotenv_entries(lines: list[str]) -> list[tuple[int, int, str, str, str, str]]:
    """Each assignment: its first and last line, key, prefix (indent and `export `), value and what follows it."""
    out, i = [], 0
    while i < len(lines):
        match = _DOTENV_KEY.match(lines[i])
        if not match:
            i += 1
            continue
        value, end, tail = _dotenv_value(lines[i][match.end():], lines, i)
        out.append((i, end, match.group(2), match.group(1), value, tail))
        i = end + 1
    return out


def dotenv_parse(text: str) -> dict[str, str]:
    """A dotenv file's keys and values: `KEY=VALUE`, an `export ` prefix, single, double or backtick quotes, a
    comment line or a ` #` comment after an unquoted value; the last of a repeated key wins."""
    return {key: value for _, _, key, _, value, _ in _dotenv_entries(text.replace("\r\n", "\n").split("\n"))}


def _dotenv_quote(value: str) -> str:
    """A value as a dotenv line holds it, read back the same by `dotenv_parse`: bare when it is plain, in single quotes
    when it needs no escape, else in double quotes with `\\`, `"`, `$`, a backtick and line ends escaped (the common
    parsers agree on the first two forms and differ on some escapes of the third)."""
    if re.fullmatch(r"[\w./:@+,-]*", value):
        return value
    if "'" not in value and "\n" not in value and "\r" not in value:
        return f"'{value}'"
    escaped = value
    for old, new in (("\\", "\\\\"), ('"', '\\"'), ("$", "\\$"), ("`", "\\`"), ("\n", "\\n"), ("\r", "\\r")):
        escaped = escaped.replace(old, new)
    return f'"{escaped}"'


class DotenvSource:
    """A dotenv file as a secret source. Every write keeps the other lines and comments, and leaves the file `0o600`."""

    def __init__(self, path: Path) -> None:
        if not DOTENV_NAME.match(path.name):
            raise SecretError(f"{path.name}: a file source is named like a dotenv file (`.env`, `.env.*`, `*.env`, "
                              "`.envrc`)")
        if path.is_dir():
            raise SecretError(f"{path} is a folder, not a dotenv file")
        self.path = path
        self.spec = str(path)
        self.label = f"the file {path.name}"

    def _text(self) -> str:
        try:
            with self.path.open(encoding="utf-8", newline="") as text:  # line ends as written: a write keeps them
                return text.read()
        except FileNotFoundError:
            return ""
        except UnicodeDecodeError:
            raise SecretError(f"{self.label} is not UTF-8 text") from None

    def values(self) -> dict[str, str]:
        return dotenv_parse(self._text())

    def keys(self) -> dict[str, bool]:
        return {key: bool(value) for key, value in self.values().items()}

    def get(self, key: str) -> str | None:
        return self.values().get(key)

    def _rewrite(self, key: str, line: Callable[[str], str] | None) -> bool:
        """KEY's first assignment replaced by `line(prefix)` and any later one removed; all removed when `line` is
        None. Whether KEY was there; a missing KEY is appended when `line` is given."""
        text = self._text()
        newline = "\r\n" if "\r\n" in text else "\n"
        lines = text.replace("\r\n", "\n").split("\n") if text else [""]
        hits = [e for e in _dotenv_entries(lines) if e[2] == key]
        starts = {e[0]: e for e in hits}
        out, i = [], 0
        while i < len(lines):
            if i in starts:
                entry = starts[i]
                if line is not None and entry is hits[0]:
                    tail = entry[5] if entry[5].strip().startswith("#") else ""
                    out.append(line(entry[3]) + tail.rstrip())
                i = entry[1] + 1
                continue
            out.append(lines[i])
            i += 1
        if not hits and line is not None:
            if out and out[-1] == "":
                out.insert(len(out) - 1, line(""))
            else:
                out += [line(""), ""]
        if hits or line is not None:
            _write_private(self.path, newline.join(out))
        return bool(hits)

    def set(self, key: str, value: str) -> None:
        self._rewrite(key, lambda prefix: f"{prefix}{key}={_dotenv_quote(value)}")

    def remove(self, key: str) -> bool:
        return self._rewrite(key, None)

    def rename(self, old: str, new: str) -> None:
        values = self.values()
        if old not in values:
            raise SecretError(f"{old} is not in {self.label}")
        if new in values:
            raise SecretError(f"{new} is already in {self.label}; remove it first")
        value = values[old]
        self._rewrite(old, lambda prefix: f"{prefix}{new}={_dotenv_quote(value)}")


def _mac_password(stderr: str) -> str | None:
    """The value `security find-generic-password -g` prints: `password: "VALUE"`, or `password: 0xHEX  "..."` when
    the value holds a byte it does not print plainly (its `-w` prints bare hex then, which reads as a value)."""
    match = re.search(r'^password: (?:0x([0-9A-Fa-f]*)(?:\s.*)?|"(.*)")$', stderr, re.M)
    if match is None:
        return "" if re.search(r"^password:\s*$", stderr, re.M) else None
    if match.group(1) is not None:
        return bytes.fromhex(match.group(1)).decode("utf-8", "replace")
    return match.group(2)


class MacKeychain:
    """The login keychain through `security`: a value goes in on standard input, hex-encoded, never in argv."""

    def __init__(self, run: Callable[..., subprocess.CompletedProcess] = subprocess.run) -> None:
        self.run = run

    def _call(self, args: list[str], stdin: str | None = None) -> subprocess.CompletedProcess:
        return self.run(["security", *args], input=stdin, capture_output=True, text=True)

    def has(self, service: str, key: str) -> bool:
        return self._call(["find-generic-password", "-s", service, "-a", key]).returncode == 0

    def get(self, service: str, key: str) -> str | None:
        found = self._call(["find-generic-password", "-s", service, "-a", key, "-g"])
        return _mac_password(found.stderr) if found.returncode == 0 else None

    def put(self, service: str, key: str, value: str) -> None:
        line = f"add-generic-password -U -s {service} -a {key} -l agent-guides:{service} -X {value.encode().hex()}\n"
        if self._call(["-i"], line).returncode != 0 or not self.has(service, key):
            raise SecretError(f"{key}: the keychain did not store it")  # never its output: it may echo the line

    def delete(self, service: str, key: str) -> bool:
        return self._call(["delete-generic-password", "-s", service, "-a", key]).returncode == 0


class SecretToolKeychain:
    """The Secret Service (GNOME Keyring, KWallet) through `secret-tool`: a value goes in on standard input."""

    def __init__(self, run: Callable[..., subprocess.CompletedProcess] = subprocess.run) -> None:
        self.run = run

    def _call(self, args: list[str], stdin: str | None = None) -> subprocess.CompletedProcess:
        return self.run(["secret-tool", *args], input=stdin, capture_output=True, text=True)

    def get(self, service: str, key: str) -> str | None:
        found = self._call(["lookup", "service", service, "account", key])
        return found.stdout if found.returncode == 0 else None

    def has(self, service: str, key: str) -> bool:
        return self.get(service, key) is not None

    def put(self, service: str, key: str, value: str) -> None:
        if self._call(["store", f"--label=agent-guides:{service}", "service", service, "account", key],
                      value).returncode != 0:
            raise SecretError(f"{key}: the Secret Service did not store it")

    def delete(self, service: str, key: str) -> bool:
        return self._call(["clear", "service", service, "account", key]).returncode == 0


class FileKeychain:
    """Where neither keychain exists: one dotenv file per service under this machine's agent-guides folder, outside
    every repository, the file `0o600` and its folder `0o700`."""

    def _source(self, service: str) -> DotenvSource:
        return DotenvSource(_private_dir(_secrets_dir()) / f"{service}.env")

    def get(self, service: str, key: str) -> str | None:
        return self._source(service).get(key)

    def has(self, service: str, key: str) -> bool:
        return self.get(service, key) is not None

    def put(self, service: str, key: str, value: str) -> None:
        self._source(service).set(key, value)

    def delete(self, service: str, key: str) -> bool:
        return self._source(service).remove(key)


def keychain_backend(platform: str | None = None, which: Callable[[str], str | None] | None = None) -> object:
    """This machine's keychain: macOS's, else the Secret Service, else the private file."""
    platform, which = platform or sys.platform, which or shutil.which
    if platform == "darwin" and which("security"):
        return MacKeychain()
    if which("secret-tool"):
        return SecretToolKeychain()
    return FileKeychain()


class KeychainSource:
    """A keychain service as a secret source. The keychain cannot list a service's accounts portably, so the source
    keeps an index of its keys beside the file keychain: names only, never a value, `0o600`."""

    def __init__(self, service: str, backend: object) -> None:
        if not SECRET_SERVICE.match(service):
            raise SecretError(f"`keychain:{service}`: a service is letters, digits, `.`, `_` and `-`")
        self.service, self.backend = service, backend
        self.spec, self.label = f"keychain:{service}", f"the keychain service {service}"
        self.index = _secrets_dir() / f"{service}.keys"

    def _names(self) -> list[str]:
        try:
            return [n for n in self.index.read_text(encoding="utf-8").split() if SECRET_KEY.match(n)]
        except FileNotFoundError:
            return []

    def _write_names(self, names: list[str]) -> None:
        _private_dir(self.index.parent)
        _write_private(self.index, "".join(f"{n}\n" for n in sorted(set(names))))

    def keys(self) -> dict[str, bool]:
        return {name: self.backend.has(self.service, name) for name in self._names()}

    def get(self, key: str) -> str | None:
        return self.backend.get(self.service, key)

    def values(self) -> dict[str, str]:
        found = {name: self.get(name) for name in self._names()}
        return {name: value for name, value in found.items() if value is not None}

    def set(self, key: str, value: str) -> None:
        self.backend.put(self.service, key, value)
        self._write_names([*self._names(), key])

    def remove(self, key: str) -> bool:
        names = self._names()
        removed = self.backend.delete(self.service, key) or key in names
        self._write_names([n for n in names if n != key])
        return removed

    def rename(self, old: str, new: str) -> None:
        value = self.get(old)
        if value is None:
            raise SecretError(f"{old} is not in {self.label}")
        if self.backend.has(self.service, new):
            raise SecretError(f"{new} is already in {self.label}; remove it first")
        self.set(new, value)
        self.remove(old)


def secret_source(spec: str, cwd: Path | None = None, backend: object | None = None) -> "DotenvSource | KeychainSource":
    """`keychain:SERVICE`, or a dotenv file's path (relative to `cwd`)."""
    if spec.startswith("keychain:"):
        return KeychainSource(spec.removeprefix("keychain:"), backend or keychain_backend())
    path = Path(os.path.expanduser(spec))
    return DotenvSource(Path(os.path.abspath(path if path.is_absolute() else (cwd or Path.cwd()) / path)))


def _applescript_text(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def secret_prompt(text: str) -> str | None:
    """The value the owner types into a hidden-input dialog, or None when they cancel. macOS: `osascript`; Linux:
    `zenity` or `kdialog`; else the terminal's hidden read, only when there is a terminal. Never a visible read."""
    def dialog(argv: list[str]) -> str | None:
        answer = subprocess.run(argv, capture_output=True, text=True)
        return answer.stdout.removesuffix("\n") if answer.returncode == 0 else None

    if sys.platform == "darwin" and shutil.which("osascript"):
        return dialog(["osascript", "-e", f"text returned of (display dialog {_applescript_text(text)} default answer "
                                          '"" with hidden answer with title "agent-guides secret" '
                                          'buttons {"Cancel", "Store"} default button "Store")'])
    if shutil.which("zenity"):
        return dialog(["zenity", "--password", "--title", f"agent-guides secret: {text}"])
    if shutil.which("kdialog"):
        return dialog(["kdialog", "--title", "agent-guides secret", "--password", text])
    if sys.stdin.isatty():
        import getpass
        try:
            return getpass.getpass(f"{text}: ")
        except (EOFError, KeyboardInterrupt):
            return None
    raise SecretError("no dialog on this machine and no terminal: the owner runs `bundle.py secret ask` in a terminal")


def _secret_session_file(session: str) -> Path:
    return _secrets_dir() / "sessions" / f"{re.sub(r'[^A-Za-z0-9._-]', '_', session)[:100]}.txt"


def _secret_remembered(session: str) -> list[str]:
    """The sources a session named (`keychain:SERVICE` or a file's absolute path): never a value."""
    try:
        return [line for line in _secret_session_file(session).read_text(encoding="utf-8").splitlines() if line]
    except (FileNotFoundError, ValueError):
        return []


def _secret_remember(specs: list[str], session: str | None = None, clock: Callable[[], float] = time.time) -> None:
    """Add sources to a session's record, so the redaction hook reads them after every later command; drop the
    records older than `SECRET_SESSION_DAYS`."""
    session = session if session is not None else os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not session or not specs:
        return
    path = _secret_session_file(session)
    folder = _private_dir(path.parent)
    for old in folder.glob("*.txt"):
        try:
            if old != path and old.stat().st_mtime < clock() - SECRET_SESSION_DAYS * DAY_SECONDS:
                old.unlink()
        except OSError:
            continue
    known = _secret_remembered(session)
    _write_private(path, "".join(f"{s}\n" for s in dict.fromkeys([*known, *specs])))


def _secret_key(key: str) -> str:
    if not SECRET_KEY.match(key):
        raise SecretError(f"`{key}`: a key is letters, digits, `_`, `.` and `-`, starting with a letter or `_`")
    return key


def secret_main(argv: list[str], backend: object | None = None, prompter: Callable[[str], str | None] | None = None,
                runner: Callable[..., subprocess.CompletedProcess] | None = None,
                clock: Callable[[], float] = time.time) -> int:
    """`bundle.py secret`. Prints keys, whether each is set, and what changed; never a value or its length."""
    if not argv or argv[0] in ("-h", "--help"):
        print(SECRET_USAGE, file=sys.stdout if argv else sys.stderr)
        return 0 if argv else 2
    action, rest = argv[0], argv[1:]
    try:
        if action == "run":
            if "--" not in rest:
                raise SecretError("`run` names its command after `--`: `secret run SOURCE... -- CMD...`")
            at = rest.index("--")
            specs, cmd = rest[:at], rest[at + 1:]
            if not specs or not cmd:
                raise SecretError("`run` takes at least one source before `--` and a command after it")
            sources = [secret_source(s, backend=backend) for s in specs]
            env = dict(os.environ)
            for source in sources:
                env.update(source.values())
            _secret_remember([s.spec for s in sources], clock=clock)
            try:
                code = (runner or subprocess.run)(cmd, env=env).returncode
            except FileNotFoundError:
                print(f"  x secret run: {cmd[0]}: no such program", file=sys.stderr)
                return 127
            except PermissionError:
                print(f"  x secret run: {cmd[0]}: not executable", file=sys.stderr)
                return 126
            return 128 - code if code < 0 else code  # a signal's death as the shell reports it
        arity = {"keys": 1, "ask": 2, "rm": 2, "mv": 3}.get(action)
        if arity is None or len(rest) != arity:
            print(SECRET_USAGE, file=sys.stderr)
            return 2
        source = secret_source(rest[0], backend=backend)
        if action == "keys":
            keys = source.keys()
            _secret_remember([source.spec], clock=clock)
            for key, present in keys.items():
                print(f"{key}  {'set' if present else 'empty' if isinstance(source, DotenvSource) else 'not set'}")
            return 0
        key = _secret_key(rest[1])
        if action == "ask":
            value = (prompter or secret_prompt)(
                f"Type the value of {key} for {source.label}. It is stored there and handed only to a command run "
                "by `bundle.py secret run`; the agent never sees it.")
            if not value:
                print(f"{key} unchanged: {'nothing was typed' if value == '' else 'the dialog was cancelled'}")
                return 1
            source.set(key, value)
            _secret_remember([source.spec], clock=clock)
            print(f"{key} stored")
            return 0
        if action == "rm":
            print(f"{key} removed" if source.remove(key) else f"{key} was not in {source.label}")
            return 0
        source.rename(key, _secret_key(rest[2]))
        _secret_remember([source.spec], clock=clock)
        print(f"{key} renamed {rest[2]}")
        return 0
    except SecretError as refusal:
        print(f"  x secret: {refusal}", file=sys.stderr)
        return 2


def secret_forms(value: str) -> list[str]:
    """The spellings of a value the redaction replaces, longest first: the value, its JSON-escaped and URL forms, its
    hex and its base64 (standard and URL-safe, padded or not, and the part that stays the same wherever the value sits
    inside a longer base64 text, such as `user:VALUE` in a basic authorization). None for a value shorter than
    `SECRET_MIN` characters: it would match unrelated text everywhere, so it is a stated limit, never redacted."""
    import base64
    from urllib.parse import quote, quote_plus
    if len(value) < SECRET_MIN:
        return []
    raw = value.encode("utf-8")
    forms = {value, quote(value, safe=""), quote(value), quote_plus(value), raw.hex(), raw.hex().upper(),
             json.dumps(value)[1:-1], json.dumps(value, ensure_ascii=False)[1:-1]}
    for encode in (base64.b64encode, base64.urlsafe_b64encode):
        whole = encode(raw).decode()
        forms |= {whole, whole.rstrip("=")}
        for shift in range(3):
            text = encode(b"\0" * shift + raw).decode()
            forms.add(text[-(-8 * shift // 6):8 * (shift + len(raw)) // 6])
    return sorted((f for f in forms if f), key=lambda f: (-len(f), f))


def redact_secrets(text: str, values: dict[str, str]) -> str:
    """Every spelling of every value replaced by `[secret:NAME]`, in one pass, so a label is never rewritten."""
    names: dict[str, str] = {}
    for name, value in values.items():
        for form in secret_forms(value) if value else []:
            names.setdefault(form, name)
    if not names:
        return text
    pattern = re.compile("|".join(re.escape(f) for f in sorted(names, key=lambda f: (-len(f), f))))
    return pattern.sub(lambda m: f"[secret:{names[m.group(0)]}]", text)


def _redact_value(value: object, values: dict[str, str]) -> object:
    if isinstance(value, str):
        return redact_secrets(value, values)
    if isinstance(value, dict):
        return {k: _redact_value(v, values) for k, v in value.items()}
    if isinstance(value, list):
        return [_redact_value(v, values) for v in value]
    return value


def secret_specs_in(command: str, cwd: Path) -> list[str]:
    """The sources a command line hands to `bundle.py secret`, as `_secret_remember` keeps them."""
    tokens, out = _guard_tokens(command), []  # a word holding an expansion is refused by the guard, not read here
    for i, token in enumerate(tokens):
        if Path(token).name != "bundle.py" or tokens[i + 1:i + 2] != ["secret"] or i + 2 >= len(tokens):
            continue
        action, words = tokens[i + 2], []
        for word in tokens[i + 3:]:
            if word in _OPERATORS or word == "--":
                break
            words.append(word)
        for word in words if action == "run" else words[:1] if action in ("keys", "ask", "rm", "mv") else []:
            if "$" in word or "`" in word:
                continue
            try:
                out.append(secret_source(word, cwd, backend=FileKeychain()).spec)
            except SecretError:
                continue
    return list(dict.fromkeys(out))


_STRUCTURE_KEYS = {"type", "filePath", "file_path", "isImage", "interrupted", "mode", "numLines", "startLine"}


def _withheld(response: object, reason: str) -> str:
    """The redaction failing closed: every text of the output replaced by a notice, its structure kept."""
    notice = f"[output withheld by the secret redaction: {reason}]"

    def walk(value: object, key: str = "") -> object:
        if isinstance(value, str):
            return value if key in _STRUCTURE_KEYS else notice
        if isinstance(value, dict):
            return {k: walk(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [walk(v) for v in value]
        return value

    return json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                              "updatedToolOutput": walk(response if response is not None else "")}})


def hook_redact(repo: Path, event: dict) -> str:
    """PostToolUse on the tools that show the model text (Bash, Read, Grep, a background command's output;
    `d-5ed7e8-737376`): the output with every value of the sources a Bash command named and of every source the
    session used replaced by `[secret:NAME]`, in the host's `updatedToolOutput`, the output's shape kept. The values
    are read again from their sources at each call, so none is stored here. It fails closed: a source it cannot read,
    or a redaction that fails, withholds the whole output behind a notice naming why; a source is remembered only once
    it was read.

    Best effort, and said so: a value transformed otherwise (cut, reversed, compressed, another encoding) passes; a
    value shorter than `SECRET_MIN` characters is never redacted; a source the session never named through
    `bundle.py secret` is not read; the host's own logs keep the original."""
    response = event.get("tool_response")
    if response is None:
        return ""
    try:
        tool_input = _as_dict(event.get("tool_input"))
        command = str(tool_input.get("command") or "") if event.get("tool_name") == "Bash" else ""
        named = secret_specs_in(command, Path(event.get("cwd") or repo))
        session = str(event.get("session_id") or "")
        specs = list(dict.fromkeys([*named, *(_secret_remembered(session) if session else [])]))
        values: dict[str, str] = {}
        failed: list[str] = []
        for spec in specs:
            try:
                values.update(secret_source(spec).values())
            except Exception:  # noqa: BLE001 - a source that cannot be read withholds the output
                failed.append(spec)
        if session:
            _secret_remember([s for s in named if s not in failed], session)
        if failed:
            return _withheld(response, f"the secret source {', '.join(failed)} could not be read; fix or remove it")
        if not values:
            return ""
        replaced = _redact_value(response, values)
    except Exception as exc:  # noqa: BLE001 - a redaction that fails withholds the output, never passes it
        return _withheld(response, f"the redaction failed ({type(exc).__name__})")
    if replaced == response:
        return ""
    return json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "updatedToolOutput": replaced}})


# --- the guard: what the agent may not do, read from the act and not its spelling ----------------------
# A permission rule matches a command's text, and another spelling of the same act passes it (the host's
# permissions page, 2026-12-04). So a PreToolUse hook parses each Bash command it can and refuses the few acts the
# owner decided are not the agent's (`meta/blocks.md`): a push to `main` and skipping git hooks (`d-5ed7e8-5cedf9`),
# discarding uncommitted work and a recursive removal outside the repository (the same), a read of a secret
# (`d-5ed7e8-ed03e4`), an upload from the disk or a download run as a program (`d-5ed7e8-d58e6a`); it asks before a
# Bash write to a guard (`d-5ed7e8-c343b6`). It is a parser, so a script that builds its own command passes it; the
# sandbox profile is the boundary against that (`d-5ed7e8-380772`).

GUARD_PROTECTED = ("main",)
# What the guard says when it asks or refuses (the owner, 2026-12-09: "explain beside the question why it asks, and
# what the change implies, to help understand and approve it"): why (the rule and its decision), what the command
# implies, named as parsed, and what approving or refusing does. One table, so a language is one more column; the
# owner's questions language picks it (`bundle.py prefs`), English otherwise.
GUARD_MESSAGES: dict[str, dict[str, str]] = {
    "compound_edit": {
        "en": "Why: an edit never shares a command with anything that may be refused (`i-88fb1d-d208c7`, twice in "
              "two sessions). It implies: this one command writes the file `{edit}` and also holds `{part}`, which "
              "your own permission rules answer; a host refuses a Bash call whole, so a refusal there loses the "
              "edit too, and the edit is the work. Next: send the part that writes `{edit}` as a command of its "
              "own, then the part holding `{part}` as a second one, and each is answered by itself.",
        "es": "Por qué: una edición nunca comparte orden con algo que pueda rechazarse (`i-88fb1d-d208c7`, dos veces "
              "en dos sesiones). Implica: esta orden escribe el fichero `{edit}` y además lleva `{part}`, que "
              "resuelven tus propias reglas de permisos; un host rechaza la llamada de Bash entera, así que un "
              "rechazo ahí se lleva también la edición, y la edición es el trabajo. Siguiente: manda la parte que "
              "escribe `{edit}` como orden aparte, y luego la que lleva `{part}` como segunda, y cada una se "
              "responde sola."},
    "forced_push_main": {
        "en": "Why: a forced push to `{branch}` is the owner's to approve (`d-5ed7e8-2a5a73`). It implies: it rewrites "
              "the history of `{branch}` on `{remote}`; commits others pushed there that this clone lacks are lost, and "
              "their clones diverge. If you approve, `{branch}` on `{remote}` becomes this clone's. If you refuse, "
              "nothing is sent, and the agent pushes without force or asks how to reconcile.",
        "es": "Por qué: un push forzado a `{branch}` lo aprueba el dueño (`d-5ed7e8-2a5a73`). Implica: reescribe la "
              "historia remota de la rama `{branch}` en `{remote}`; los commits que otros hayan subido y este clon no "
              "tenga se pierden, y sus clones divergen. Si apruebas, `{branch}` en `{remote}` queda como la de este "
              "clon. Si rechazas, no se envía nada, y el agente sube sin forzar o pregunta cómo reconciliar."},
    "remote_push_setting": {
        "en": "Why: a remote's `mirror` or `push` setting decides what every later push sends, a forced one or a mirror "
              "included (`d-5ed7e8-2a5a73`). It implies: from now on a plain `git push` may overwrite or delete "
              "branches on that remote. If you approve, the setting is written. If you refuse, nothing changes.",
        "es": "Por qué: la configuración `mirror` o `push` de un remoto decide qué envía cada push posterior, forzado o "
              "espejo incluidos (`d-5ed7e8-2a5a73`). Implica: desde ahora un `git push` simple puede sobrescribir o "
              "borrar ramas en ese remoto. Si apruebas, se escribe la configuración. Si rechazas, nada cambia."},
    "push_main_pref": {
        "en": "Why: who pushes `main` on this machine is the owner's to set (`d-5ed7e8-2a5a73`). It implies: it changes "
              "whether the agent may push `main` here, in every repository of this machine. If you approve, the "
              "preference is written. If you refuse, it stays as it is.",
        "es": "Por qué: quién sube `main` en esta máquina lo decide el dueño (`d-5ed7e8-2a5a73`). Implica: cambia si el "
              "agente puede subir `main` aquí, en todos los repositorios de esta máquina. Si apruebas, se escribe la "
              "preferencia. Si rechazas, queda como está."},
    "push_main_pref_file": {
        "en": "Why: `{path}` holds who pushes `main` on this machine (`d-5ed7e8-2a5a73`). It implies: the command writes "
              "that file, which decides whether the agent may push `main` in every repository here. If you approve, "
              "it is written. If you refuse, it stays as it is.",
        "es": "Por qué: `{path}` guarda quién sube `main` en esta máquina (`d-5ed7e8-2a5a73`). Implica: el comando "
              "escribe ese archivo, que decide si el agente puede subir `main` en todos los repositorios de aquí. Si "
              "apruebas, se escribe. Si rechazas, queda como está."},
    "user_settings": {
        "en": "Why: `{path}` is the host's user settings, where every guard and hook can be turned off "
              "(`d-5ed7e8-c343b6`). It implies: the command writes that file, which applies to every repository on "
              "this machine. If you approve, it is written. If you refuse, the settings stay as they are.",
        "es": "Por qué: `{path}` es la configuración de usuario del anfitrión, donde se puede apagar cada guardia y cada "
              "hook (`d-5ed7e8-c343b6`). Implica: el comando escribe ese archivo, que rige en todos los repositorios de "
              "esta máquina. Si apruebas, se escribe. Si rechazas, la configuración queda como está."},
    "guard_path": {
        "en": "Why: `{path}` is or holds a guard (`d-5ed7e8-c343b6`). It implies: the command writes it, and a changed "
              "guard changes what every later command is checked against. If you approve, it is written. If you "
              "refuse, the guard stays as it is and the agent proposes the change instead.",
        "es": "Por qué: `{path}` es o contiene una guardia (`d-5ed7e8-c343b6`). Implica: el comando lo escribe, y una "
              "guardia cambiada cambia contra qué se revisa cada comando posterior. Si apruebas, se escribe. Si "
              "rechazas, la guardia queda como está y el agente propone el cambio."},
    "ansi_quote": {
        "en": "Why: an ANSI-C quote (`$'...'`) holding an escaped quote: the guard cannot tell where bash ends it, so it "
              "cannot read what runs (`d-5ed7e8-ca4f26`). It implies: the command is unchecked. If you approve, it "
              "runs as written. If you refuse, the agent rewrites it without that quote.",
        "es": "Por qué: una comilla ANSI-C (`$'...'`) con una comilla escapada: la guardia no sabe dónde la cierra bash, "
              "así que no puede leer qué se ejecuta (`d-5ed7e8-ca4f26`). Implica: el comando queda sin revisar. Si "
              "apruebas, se ejecuta tal cual. Si rechazas, el agente lo reescribe sin esa comilla."},
    "budget": {
        "en": "Why: I could not read the command in {seconds:g} s because the machine is loaded (load {load}) "
              "(`d-5ed7e8-ca4f26`). It implies: the command was not checked; it may be harmless. If you approve, it "
              "runs unchecked. If you refuse, the agent runs it again when the machine is less loaded, or splits it.",
        "es": "Por qué: no pude leer el comando en {seconds:g} s porque la máquina está cargada (carga {load}) "
              "(`d-5ed7e8-ca4f26`). Implica: el comando no fue revisado; puede ser inofensivo. Si apruebas, se ejecuta "
              "sin revisar. Si rechazas, el agente lo repite con la máquina menos cargada, o lo divide."},
    "unreadable": {
        "en": "Why: the guard could not read this command ({error}) (`d-5ed7e8-ca4f26`); the close lists it. It "
              "implies: the command was not checked. If you approve, it runs unchecked. If you refuse, the agent "
              "rewrites it in a form the guard reads.",
        "es": "Por qué: la guardia no pudo leer este comando ({error}) (`d-5ed7e8-ca4f26`); el cierre lo lista. "
              "Implica: el comando no fue revisado. Si apruebas, se ejecuta sin revisar. Si rechazas, el agente lo "
              "reescribe en una forma que la guardia lea."},
    "crashed": {
        "en": "Why: the guard could not run ({error}) (`d-5ed7e8-ca4f26`). It implies: no command is checked until it "
              "runs again. If you approve, this command runs unchecked. If you refuse, it does not run.",
        "es": "Por qué: la guardia no pudo ejecutarse ({error}) (`d-5ed7e8-ca4f26`). Implica: ningún comando se revisa "
              "hasta que vuelva a correr. Si apruebas, este comando corre sin revisar. Si rechazas, no corre."},
    "hooks_skipped": {
        "en": "Why: the gate always runs (`d-5ed7e8-5cedf9`). It implies: {what} skips the repository's git hooks, so "
              "the privacy check, the trailers and the gate would not see what it commits or pushes. Next: run it "
              "without that, and fix what the hook finds.",
        "es": "Por qué: el gate siempre corre (`d-5ed7e8-5cedf9`). Implica: {what} salta los hooks de git del "
              "repositorio, así que la revisión de privacidad, los trailers y el gate no verían lo que se commitea o "
              "sube. Después: ejecútalo sin eso y corrige lo que encuentre el hook."},
    "hooks_path_set": {
        "en": "Why: the gate always runs (`d-5ed7e8-5cedf9`). It implies: {what} points git at other hooks than "
              "`.githooks`, or none, for every later commit and push in this clone. Next: leave `core.hooksPath` at "
              "`.githooks`; a change to the hooks is the owner's.",
        "es": "Por qué: el gate siempre corre (`d-5ed7e8-5cedf9`). Implica: {what} apunta git a otros hooks que "
              "`.githooks`, o a ninguno, para cada commit y push posterior de este clon. Después: deja `core.hooksPath` "
              "en `.githooks`; cambiar los hooks lo decide el dueño."},
    "push_main_owner": {
        "en": "Why: on this machine the push of `main` is the owner's (`push_main = \"owner\"`, `d-5ed7e8-2a5a73`). It "
              "implies: the command would send `main` to `{remote}`. Next: after the gate, the trailers and "
              "`privacy --commits` have printed, hand the owner `git push {remote} main`.",
        "es": "Por qué: en esta máquina el push de `main` lo hace el dueño (`push_main = \"owner\"`, "
              "`d-5ed7e8-2a5a73`). Implica: el comando enviaría `main` a `{remote}`. Después: cuando el gate, los "
              "trailers y `privacy --commits` hayan impreso, entrega al dueño `git push {remote} main`."},
    "discard": {
        "en": "Why: uncommitted work is never discarded by the agent (`d-5ed7e8-5cedf9`). It implies: `git {sub}` would "
              "discard {what} ({count} path(s)), which git cannot bring back. Next: `git stash` or commit first, or "
              "ask the owner.",
        "es": "Por qué: el agente nunca descarta trabajo sin commitear (`d-5ed7e8-5cedf9`). Implica: `git {sub}` "
              "descartaría {what} ({count} ruta(s)), que git no puede recuperar. Después: haz `git stash` o un commit "
              "antes, o pregunta al dueño."},
    "discard_held": {
        "en": "Why: uncommitted work is never discarded without the owner (`d-5ed7e8-5cedf9`). It implies: `git "
              "{sub}` would discard {what} ({count} path(s)), and git holds every one of those contents in an "
              "object already, so `git cat-file` or `git fsck --lost-found` brings them back. Next: approve it if "
              "that is what you meant; the same command over content git holds nowhere is refused, not asked.",
        "es": "Por qué: el agente no descarta trabajo sin commitear sin el dueño (`d-5ed7e8-5cedf9`). Implica: `git "
              "{sub}` descartaría {what} ({count} ruta(s)), y git ya guarda todos esos contenidos en un objeto, así "
              "que `git cat-file` o `git fsck --lost-found` los recupera. Después: apruébalo si es lo que querías; "
              "la misma orden sobre contenido que git no guarda en ningún sitio se rechaza, no se pregunta."},
    "filtered_check": {
        "en": "Why: a check read through a filter is not that check (`i-5ed7e8-602fe4`, three incidents in three "
              "sessions). It implies: `{check}` is piped into `{filter}`, so the status the shell reports is "
              "`{filter}`'s and `{check}`'s is gone; a failure that printed its own verdict reads as a pass. "
              "Next: nothing is blocked — read the verdict it printed rather than the status, and where the "
              "status matters run it alone, redirect it to a file, or put `set -o pipefail` in this command.",
        "es": "Por qué: un check leído a través de un filtro no es ese check (`i-5ed7e8-602fe4`, tres incidentes "
              "en tres sesiones). Implica: `{check}` va canalizado a `{filter}`, así que el estado que informa el "
              "shell es el de `{filter}` y el de `{check}` se perdió; un fallo que imprimió su propio veredicto "
              "se lee como un pase. Después: no se bloquea nada — lee el veredicto que imprimió y no el estado, y "
              "donde el estado importe córrelo solo, redirígelo a un fichero, o pon `set -o pipefail` en esta orden.",
    },
    "rm_outside_ask": {
        "en": "Why: a recursive removal outside the repository is the owner's to approve (`d-5ed7e8-5cedf9`). It "
              "implies: `rm -r {target}` removes {path}, outside it, which no git can bring back; it is not the "
              "root, the home folder, a folder holding this repository or one of the system's, so you are the one "
              "who knows whether it matters. Next: approve it, or remove inside the repository instead.",
        "es": "Por qué: un borrado recursivo fuera del repositorio lo aprueba el dueño (`d-5ed7e8-5cedf9`). "
              "Implica: `rm -r {target}` borra {path}, fuera de él, y ningún git lo recupera; no es la raíz, ni la "
              "carpeta personal, ni una carpeta que contenga este repositorio, ni del sistema, así que eres tú "
              "quien sabe si importa. Después: apruébalo, o borra dentro del repositorio.",
    },
    "rm_unknown": {
        "en": "Why: a recursive removal names its path (`d-5ed7e8-5cedf9`). It implies: in `rm -r {target}` a value "
              "known only when the command runs could make the path anything, the home folder included. Next: name "
              "the path.",
        "es": "Por qué: un borrado recursivo nombra su ruta (`d-5ed7e8-5cedf9`). Implica: en `rm -r {target}` un valor "
              "que solo se conoce al ejecutar podría convertir la ruta en cualquiera, la carpeta personal incluida. "
              "Después: nombra la ruta."},
    "rm_outside": {
        "en": "Why: a recursive removal stays inside the repository (`d-5ed7e8-5cedf9`). It implies: `rm -r {target}` "
              "removes {path}, outside it, which no git can bring back. Next: remove inside the repository, or ask "
              "the owner.",
        "es": "Por qué: un borrado recursivo se queda dentro del repositorio (`d-5ed7e8-5cedf9`). Implica: "
              "`rm -r {target}` borra {path}, fuera de él, y ningún git puede recuperarlo. Después: borra dentro del "
              "repositorio, o pregunta al dueño."},
    "rm_history": {
        "en": "Why: a recursive removal never takes the repository's history (`d-5ed7e8-5cedf9`). It implies: "
              "`rm -r {target}` removes `.git`, every commit and branch not pushed, which no git can bring back. "
              "Next: ask the owner.",
        "es": "Por qué: un borrado recursivo nunca toca la historia del repositorio (`d-5ed7e8-5cedf9`). Implica: "
              "`rm -r {target}` borra `.git`, con cada commit y rama sin subir, sin vuelta atrás. Después: pregunta al "
              "dueño."},
    "upload": {
        "en": "Why: no outbound channel for a file from the disk (`d-5ed7e8-d58e6a`). It implies: `{name}` would send a "
              "file's contents off this machine, a secret's included, which cannot be called back. Next: ask the owner.",
        "es": "Por qué: no hay canal de salida para un archivo del disco (`d-5ed7e8-d58e6a`). Implica: `{name}` enviaría "
              "el contenido de un archivo fuera de esta máquina, el de un secreto incluido, sin poder recuperarlo. "
              "Después: pregunta al dueño."},
    "download_run": {
        "en": "Why: a download run as a program runs code nobody read (`d-5ed7e8-d58e6a`). It implies: what the server "
              "sends would run here, as `{runner}`, with this session's access. Next: download it, read it, then run it.",
        "es": "Por qué: una descarga ejecutada como programa corre código que nadie leyó (`d-5ed7e8-d58e6a`). Implica: lo "
              "que envíe el servidor correría aquí, como `{runner}`, con los permisos de esta sesión. Después: "
              "descárgalo, léelo y luego ejecútalo."},
    "home_search": {
        "en": "Why: a secret is never read by the agent (`d-5ed7e8-ed03e4`). It implies: `{name}` searching the home "
              "folder or the root recursively reads every secret on the machine into the transcript. Next: search the "
              "repository.",
        "es": "Por qué: el agente nunca lee un secreto (`d-5ed7e8-ed03e4`). Implica: `{name}` buscando recursivamente en "
              "la carpeta personal o la raíz lee cada secreto de la máquina hacia la transcripción. Después: busca en el "
              "repositorio."},
    "secret_source": {
        "en": "Why: a secret source is `keychain:SERVICE` or a file named like a dotenv file (`.env`, `.env.*`, `*.env`, "
              "`.envrc`) (`d-5ed7e8-89b299`). It implies: `{spec}` is neither, so its values could be any file's. "
              "Next: name a keychain service or a dotenv file.",
        "es": "Por qué: una fuente de secretos es `keychain:SERVICE` o un archivo con nombre de dotenv (`.env`, `.env.*`, "
              "`*.env`, `.envrc`) (`d-5ed7e8-89b299`). Implica: `{spec}` no es ninguno, así que sus valores podrían ser "
              "los de cualquier archivo. Después: nombra un servicio del llavero o un archivo dotenv."},
    "secret_run_shape": {
        "en": "Why: the guard admits only the known forms of `secret run` (`d-5ed7e8-737376`). It implies: {what}, so "
              "the guard cannot read which program would get the values. Next: write `secret run SOURCE... -- CMD...`.",
        "es": "Por qué: la guardia solo admite las formas conocidas de `secret run` (`d-5ed7e8-737376`). Implica: {what}, "
              "así que la guardia no puede leer qué programa recibiría los valores. Después: escribe "
              "`secret run FUENTE... -- CMD...`."},
    "secret_run_leaks": {
        "en": "Why: a secret's values never reach the output (`d-5ed7e8-737376`). It implies: `secret run` would hand "
              "them to {why}, which prints or exposes them into the transcript. Next: run the program, or a script file, "
              "that uses them.",
        "es": "Por qué: los valores de un secreto nunca llegan a la salida (`d-5ed7e8-737376`). Implica: `secret run` se "
              "los daría a {why}, que los imprime o expone hacia la transcripción. Después: ejecuta el programa, o un "
              "archivo de script, que los use."},
    "bundle_literal": {
        "en": "Why: the bundle's tool runs a literal subcommand, and a `secret` call holds no `$`, backtick or "
              "substitution (`d-5ed7e8-737376`). It implies: a value known only when the shell runs it could be any "
              "act, which the guard cannot read. Next: spell it out.",
        "es": "Por qué: la herramienta del bundle corre un subcomando literal, y una llamada `secret` no lleva `$`, "
              "comillas invertidas ni sustituciones (`d-5ed7e8-737376`). Implica: un valor que solo se conoce al "
              "ejecutar podría ser cualquier acto, que la guardia no puede leer. Después: escríbelo literal."},
    "secret_read": {
        "en": "Why: {what} holds a secret, and a secret is never read by the agent (`d-5ed7e8-ed03e4`). It implies: "
              "reading it would put its values "
              "in the transcript, sent to the model's provider and kept in the session's log, which cannot be taken "
              "back. Next: ask the owner for what it holds, or use `bundle.py secret run`, which puts the values in a "
              "command's environment and never in what you see.",
        "es": "Por qué: {what} guarda un secreto, y el agente nunca lee un secreto (`d-5ed7e8-ed03e4`). Implica: "
              "leerlo pondría sus valores en la "
              "transcripción, enviada al proveedor del modelo y guardada en el registro de la sesión, sin vuelta atrás. "
              "Siguiente: pide al dueño lo que contiene, o usa `bundle.py secret run`, que pone los valores en el "
              "entorno de una orden y nunca en lo que tú ves."},
    "secret_folder": {
        "en": "Why: {what} is a secret's folder, never entered by the agent (`d-5ed7e8-ed03e4`). It implies: every "
              "later command "
              "would run among its files, and a listing or a read would put them in the transcript. Next: ask the owner "
              "for what it holds, and run from somewhere else.",
        "es": "Por qué: {what} es la carpeta de un secreto, donde el agente nunca entra (`d-5ed7e8-ed03e4`). Implica: "
              "cada comando "
              "posterior correría entre sus archivos, y un listado o una lectura los pondría en la transcripción. "
              "Siguiente: pide al dueño lo que contiene, y corre desde otro sitio."},
}
_GUARD_LANGUAGE = ["en"]  # the language of the session being guarded, set by `hook_guard` for the call it answers


def guard_text(key: str, **fields: object) -> str:
    """A guard message from `GUARD_MESSAGES` in the language of the call being answered."""
    texts = GUARD_MESSAGES[key]
    return texts.get(_GUARD_LANGUAGE[0], texts["en"]).format(**fields)


def prefs_language(repo: Path, languages) -> str:
    """The owner's questions language (`bundle.py prefs`: questions, else conversation), when `languages` holds
    it; English otherwise. Every text an owner reads in a dialog picks its language here, and once."""
    try:
        tag = str(effective_prefs(repo).get("questions") or "en").split("-")[0].casefold()
    except Exception:  # noqa: BLE001 - a preference that cannot be read leaves the message in English
        return "en"
    return tag if tag in languages else "en"


def guard_language(repo: Path) -> str:
    """The language every guard message has, so one table is never half translated."""
    return prefs_language(repo, set.intersection(*(set(texts) for texts in GUARD_MESSAGES.values())))
GUARD_PATHS = (".claude/hooks/", ".claude/settings.json", ".claude/settings.local.json", ".githooks/")

# Where a change is judged by its direction rather than refused by its path (`d-5ed7e8-27df4f`, narrowed by the
# owner 2026-12-24). The rule exists so an agent cannot loosen its own net, and most edits to a hook do the
# opposite: they add a check. Only these paths are judged. The permission files are not among them, because a
# permission list grows by *adding*, so there an addition is itself the loosening act.
GUARD_JUDGED = (".githooks/",)
GUARD_PERMISSION_FILES = (".claude/settings.json", ".claude/settings.local.json")
# An added line holding one of these turns the net off while adding to the file, so an addition is not enough.
# Read for as a substring, lowercased: a false reading here costs a prompt, and a missed one costs the net.
GUARD_WEAKENING = ("--no-verify", "exit 0", "set +e", "|| true", "|| exit", "hookspath", "--no-gpg-sign",
                   "skip", "disable", "bypass", "return 0", "if false", "continue", "pass  #", ": #", "noqa",
                   "--force", "-f ", "chmod -x", "rm ", "unset ", "true  #", "2>/dev/null")


def guard_edit_decision(rel: str, old: str | None, new: str) -> tuple[str, str]:
    """`allow` or `ask` for one edit of a guard, judged by what it does to the net, with the reason.

    An edit that only *adds* to a judged guard passes; anything else asks, including anything this cannot read as
    an addition (`fail-closed-defaults`): a false reading costs a prompt, never an opening. A permission file
    always asks, since a permission list loosens by growing.
    """
    rel = rel[2:] if rel.startswith("./") else rel  # `lstrip("./")` eats the dot of `.githooks` too
    if any(rel == f or rel.endswith("/" + f) for f in GUARD_PERMISSION_FILES):
        return "ask", "a permission list loosens by growing, so an addition here is the act the rule stops"
    if not any(rel.startswith(g) or rel == g.rstrip("/") for g in GUARD_JUDGED):
        return "ask", f"{rel} is a guard whose edits are not judged by direction"
    if old is None:
        return "ask", "no before-text to compare, so the direction cannot be read"
    before, after = old.splitlines(), new.splitlines()
    index, missing = 0, None
    for line in before:  # every line of the old text survives, in order, or something was removed or rewritten
        while index < len(after) and after[index] != line:
            index += 1
        if index == len(after):
            missing = line
            break
        index += 1
    if missing is not None:
        return "ask", f"the edit removes or rewrites a line that is there now ({missing.strip()[:60]!r})"
    added = [line for line in after if line not in before]
    for line in added:
        low = line.lower()
        for token in GUARD_WEAKENING:
            if token in low:
                return "ask", f"an added line turns part of the net off ({token!r} in {line.strip()[:60]!r})"
    if not added:
        return "ask", "nothing added and nothing removed, so there is nothing to judge"
    return "allow", f"the edit only adds to this guard ({len(added)} line{'s' if len(added) > 1 else ''})"


GUARD_FALLBACK = (" || printf '%s\\n' '{\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"ask\", \"permissionDecisionReason\": \"guard: neither this repository\\u0027s tool nor its last working copy could start (no python3 of 3.11 or newer, or a tool that does not parse, such as one left mid-merge); the owner decides\"}}'")  # appended to the wired command: a guard that cannot start asks (`d-5ed7e8-ca4f26`), after its spare copy failed too
# A tool that cannot start must not leave a judged guard unguarded: a path judged by `hook edit` carries no
# blanket `ask` rule, since the host evaluates its own rules whatever a hook returns, so silence here is an
# opening. The shell answers `ask` when the tool does not run at all (`fail-closed-defaults`).
EDIT_FALLBACK = " || printf '%s\\n' " + shlex.quote(json.dumps({"hookSpecificOutput": {
    "hookEventName": "PreToolUse", "permissionDecision": "ask",
    "permissionDecisionReason": "guard: the edit check could not start, so this edit of a guard is the owner's"}}))
GUARD_BUDGET = 50.0  # seconds: under the hook's 60 s limit, so a read that slow asks instead of letting the host run it
# A secret's name counts only as a path token (`p-d2bd2de9fb`, a guard edit the owner approved): after the start, a
# space, `/`, `=`, `:`, a quote, a redirection or a brace list's `{` or `,`, and before the end, a space, `/`, a quote,
# a shell operator, a brace list's `,` or `}`, a glob (`*`, `?`, `[`) or a backup's `~`, so `cat ./x/.env`, `< .env`,
# `cat {x,.env}` and `head .aws/credentials*` are a file while `{...env}`, `process.env` and `os.environ` are code
# (the review of 2026-12-09 found the brace and glob forms let through). After an expansion's `}`, `)` or backtick
# too: `cat ${UNSET}.env` reads the secret when the expansion comes out empty (its second round).
SECRET_TEXT = re.compile(
    r"(?<![^\s/=:'\"`<>(|&;{,})])(?:\.ssh(?=/|$|[^\w.-])|\.aws/(?:credentials|config)(?![\w.-])|\.config/gcloud(?![\w.-])"
    r"|\.docker/config\.json|\.config/containers/auth\.json|\.config/agent-guides/secrets(?![\w.-])"
    r"|\.env(?:rc)?(?!\.(?:example|sample|template|dist)(?![\w.-]))(?:\.[\w-]+)?(?![\w.-]))"
    r"(?=$|[\s/'\"`;|&)<>,{}*?\[~])")
SECRET_PATH = re.compile(r"(?:^|/)(?:" + SECRET_TEXT.pattern + r")\S*$")  # a word with spaces: only a path's end
_STRING_LITERAL = re.compile(r"'([^'\n]*)'|\"([^\"\n]*)\"")


def _secret_used_as_path(body: str) -> bool:
    """Whether a heredoc's code acts on a secret path, rather than merely holding its name. A quoted string that
    *is* the path is an access; the same name inside a longer piece of text is data — a test fixture, a message,
    a line of prose — and the rule must not refuse the writer of that text (`refuse-only-on-unassertable-evidence`:
    the signal is one the content itself can plant). Measured 2026-12-29 over this repository's transcripts: four
    refusals, every one such a text, and a fifth while the test for this was being written. Anything outside a
    string literal still counts as an access, since nothing quotes it as data."""
    if SECRET_TEXT.search(_STRING_LITERAL.sub(" ", body)):
        return True
    return any(SECRET_PATH.search(word) for match in _STRING_LITERAL.finditer(body)
               if (word := (match.group(1) if match.group(1) is not None else match.group(2)).strip())
               and not re.search(r"\s", word))


_SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "fish"}
_INTERPRETERS = re.compile(r"^(?:python[\d.]*|node|ruby|perl|php|deno|bun)$")
_OPERATORS = {"&&", "||", ";", "&", "|", "(", ")", ";;", "|&"}
_KEYWORDS = {"if", "then", "else", "elif", "do", "while", "until", "{", "}", "!", "fi", "done", "esac"}
# A wrapper runs the command after it; each with its flags that take a value, so the value is not read as the command
_WRAPPERS = {
    "sudo": {"-u", "-g", "-h", "-p", "-C", "-D", "-r", "-t", "-U", "-T", "--user", "--group", "--host", "--prompt",
             "--chdir", "--close-from", "--other-user", "--role", "--type", "--command-timeout"},
    "doas": {"-u", "-C"}, "nice": {"-n", "--adjustment"}, "nohup": set(), "time": set(), "command": set(),
    "builtin": set(), "exec": {"-a"}, "caffeinate": {"-t", "-w"}, "setsid": set(), "stdbuf": {"-i", "-o", "-e"},
    "ionice": {"-c", "-n", "-p", "-P", "-u"}, "arch": {"-arch"}, "watch": {"-n", "--interval"},
    "timeout": {"-s", "--signal", "-k", "--kill-after"}, "env": {"-u", "--unset", "-C", "--chdir"},
    "xargs": {"-I", "-L", "-n", "-P", "-s", "-d", "-E", "-a", "--max-args", "--max-procs", "--delimiter",
              "--arg-file", "--max-lines", "--max-chars", "--replace"},
    "chrt": set(), "taskset": set(), "unbuffer": set(),
}
_HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_][\w-]*)\1")
_MKTEMP = re.compile(r"\$\(\s*mktemp\b[^)]*\)")
GUARD_TEMP = "/__mktemp__"  # a fresh `mktemp` folder: the command made it, so removing it loses nothing
GUARD_SUBST = "${__guard_subst__}"  # a substitution's value: unknown before the command runs
GUARD_FETCH = "${__guard_fetch__}"  # the same, when what it runs is a download
_GIT_ENV_HOOKS = re.compile(r"(?i)\bGIT_CONFIG_(?:KEY_\d+|PARAMETERS)=\S*core\.hookspath")
_GREPS = {"grep", "egrep", "fgrep", "rg", "ag", "ack"}
# `secret run` hands values to its command's environment: a command that prints an environment, or runs a program
# given inline, would put them in the output (`d-5ed7e8-737376`)
_ENV_PRINTERS = {"env", "printenv", "set", "export", "declare", "typeset", "eval", "source", ".", "compgen", "exec"}
_ENV_READERS = {"awk": "`ENVIRON`", "gawk": "`ENVIRON`", "mawk": "`ENVIRON`", "nawk": "`ENVIRON`",
                "jq": "`env` and `$ENV`", "gojq": "`env` and `$ENV`", "yq": "`env` and `$ENV`",
                "ps": "a process's environment (`ps e`)"}


def _guard_heredocs(text: str) -> tuple[str, list[tuple[str, str]]]:
    """The command without its heredoc bodies, and each body with the program that reads it."""
    lines, kept, bodies, i = text.split("\n"), [], [], 0
    while i < len(lines):
        line = lines[i]
        kept.append(line)
        i += 1
        for match in _HEREDOC.finditer(line):
            if _guard_quoted(line, match.start()):
                continue
            body = []
            while i < len(lines) and lines[i].strip() != match.group(2):
                body.append(lines[i])
                i += 1
            i += 1
            segment = re.split(r"&&|\|\||[;|(]", line[:match.start()])[-1].split()
            owner = (_guard_unwrap(segment)[0] or [""])[0]
            bodies.append((Path(owner).name, "\n".join(body)))
    return "\n".join(kept), bodies


def _guard_quoted(line: str, at: int) -> bool:
    """Whether position `at` of a line is text: inside quotes, or after an unquoted `#` that starts a comment."""
    quote, i = "", 0
    while i < at:
        ch = line[i]
        if ch == "\\" and quote != "'":
            i += 2
            continue
        if quote:
            quote = "" if ch == quote else quote
        elif ch in "'\"":
            quote = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t;&|("):
            return True
        i += 1
    return bool(quote)


def _guard_substitutions(text: str) -> tuple[str, list[str]]:
    """The command with each `$(...)`, backtick and `<(...)` replaced by a value unknown before it runs, and their
    bodies, each a command of its own; a body that runs a download leaves a mark a shell or `eval` is refused on."""
    out, bodies, i, quote = [], [], 0, ""
    while i < len(text):
        ch = text[i]
        if quote == "'":
            quote = "" if ch == "'" else quote
            out.append(ch)
            i += 1
            continue
        if ch == "\\" and i + 1 < len(text):
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch == "'" and not quote:
            quote = "'"
        elif ch == '"':
            quote = "" if quote == '"' else '"'
        if text.startswith(("$(", "<(", ">("), i) and not text.startswith("$((", i):
            depth, j = 1, i + 2
            while j < len(text) and depth:
                depth += {"(": 1, ")": -1}.get(text[j], 0)
                j += 1
            body = text[i + 2:j - 1 if not depth else j]
        elif ch == "`":
            j = text.find("`", i + 1)
            j = len(text) if j < 0 else j + 1
            body = text[i + 1:j - 1]
        else:
            out.append(ch)
            i += 1
            continue
        bodies.append(body)
        mark = GUARD_FETCH if _guard_fetches(body) else GUARD_SUBST
        out.append(mark if ch != ">" else "/dev/null")
        i = j
    return "".join(out), bodies


def _guard_fetches(body: str) -> bool:
    """Whether a command's first program is a download."""
    tokens = _guard_tokens(body)
    first = tokens[:next((k for k, t in enumerate(tokens) if t in _OPERATORS), len(tokens))]
    words = _guard_unwrap(first)[0]
    return bool(words) and Path(words[0]).name in ("curl", "wget")


def _guard_tokens(text: str) -> list[str]:
    """Shell words and operators; an unquoted newline separates commands. A text shlex cannot read is split plainly."""
    out, quote, comment, escaped, starts, dollars = [], "", False, False, True, 0
    for i, ch in enumerate(text):
        if comment:
            if ch != "\n":
                continue
            comment = False
        elif escaped:  # a backslash's character is text: an escaped quote closes nothing, an escaped space splits nothing
            escaped, starts, dollars = False, False, 0
            out.append(ch)
            continue
        elif ch == "\\" and quote != "'":
            escaped, dollars = True, 0  # outside quotes, in double quotes and in `$'...'`; never in single quotes
            out.append(ch)
            continue
        elif not quote and ch == "#" and starts:
            comment = True  # bash's comment: a `#` that starts a word; `a#b` is one word
            continue
        starts = not quote and ch in " \t\n;&|()"
        if quote:
            quote = "" if ch == quote[-1] else quote
        elif ch in "'\"":
            quote = "$'" if ch == "'" and dollars % 2 else ch  # `$'` opens it; `$$'` and `\$'` do not
        dollars = dollars + 1 if ch == "$" and not quote else 0
        if quote and ch in "()":
            out.append(_QUOTED_PAREN[ch])  # text, not an operator, once shlex has dropped the quotes
            continue
        out.append("\n ; " if ch == "\n" and not quote else ch)  # the newline ends a comment, the `;` the command
    flat = "".join(out).replace("$(", " ( ").replace("`", " ; ")
    try:
        lexer = shlex.shlex(flat, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        lexer.commenters = ""  # comments were dropped above, where a `#` inside a word stays text
        tokens = [part for token in lexer for part in _guard_split_punctuation(token)]
        return [t if t in _QUOTED_PAREN.values() else t.translate(_UNQUOTE_PAREN) for t in tokens]
    except ValueError:
        return [w.strip("'\"") for w in re.findall(r"&&|\|\||[;&|()<>]+|[^\s;&|()<>]+", flat)]


_QUOTED_PAREN = {"(": "\ue000", ")": "\ue001"}
_UNQUOTE_PAREN = str.maketrans({v: k for k, v in _QUOTED_PAREN.items()})
_PUNCTUATION = ("<<<", "&&", "||", ";;", "|&", ">>", "<<", ">&", "<&", "&>", ">|", "<>", ";", "&", "|", "(", ")", "<", ">")


def _guard_split_punctuation(token: str) -> list[str]:
    """shlex joins a run of punctuation (`);`, `)|`) into one token: split it into the operators it holds."""
    if not token or any(ch not in "();<>|&" for ch in token):
        return [token]
    out, i = [], 0
    while i < len(token):
        op = next((o for o in _PUNCTUATION if token.startswith(o, i)), token[i])
        out.append(op)
        i += len(op)
    return out


def _guard_unwrap(words: list[str]) -> tuple[list[str], set[str]]:
    """The command a line runs, and the wrappers it runs through: keywords, assignments, wrappers and their flags
    stripped; `env -S`'s string read as words."""
    seen: set[str] = set()
    while words:
        head = words[0]
        if head in _KEYWORDS or re.match(r"^[A-Za-z_]\w*=", head):
            words = words[1:]
            continue
        name = Path(head).name
        if name not in _WRAPPERS:
            break
        seen.add(name)
        takes, i = _WRAPPERS[name], 1
        while i < len(words) and words[i].startswith("-") and words[i] != "-":
            word = words[i]
            if word == "--":
                i += 1
                break
            if name == "env" and (word in ("-S", "--split-string") or word.startswith(("-S", "--split-string="))):
                split = word.split("=", 1)[1] if "=" in word else word[2:] if word.startswith("-S") and word != "-S" \
                    else (words[i + 1] if i + 1 < len(words) else "")
                rest = words[i + 1:] if (word != "-S" and word != "--split-string") else words[i + 2:]
                try:
                    return _guard_unwrap(shlex.split(split) + rest)[0], seen
                except ValueError:
                    return split.split() + rest, seen
            i += 2 if word in takes else 1
        if name == "timeout" and i < len(words):
            i += 1  # the duration
        if name == "chrt" and i < len(words):
            i += 1  # the priority
        if name == "taskset" and i < len(words):
            i += 1  # the mask
        words = words[i:]
    return words, seen


def _guard_expand(word: str, local: dict[str, str] | None = None) -> str | None:
    """`~`, the command's own assignments and the environment expanded; None when a variable has no value here."""
    if word == "~" or word.startswith("~/"):
        word = str(Path.home()) + word[1:]
    elif word.startswith("~"):
        word = os.path.expanduser(word)  # `~name`: that user's home, or the word unchanged when none
    if re.search(r"\{[^}]*,", word):
        return None  # brace expansion: several paths, known only to the shell
    unknown = False

    def value(match: re.Match) -> str:
        nonlocal unknown
        name = match.group(1) or match.group(2)
        known = {**os.environ, **(local or {})}
        if name not in known:
            unknown = True
            return ""
        return known[name]

    word = re.sub(r"\$\{(\w+)\}|\$(\w+)", value, word)
    return None if unknown else word


def _guard_path(word: str, cwd: Path, local: dict[str, str] | None = None) -> Path | None:
    expanded = _guard_expand(word, local)
    return None if expanded is None else Path(os.path.realpath(cwd / expanded))


def _guard_scratch(repo: Path) -> list[Path]:
    """The host's scratch folders for this repository's sessions. It has used two shapes for them — one named
    after the repository's path, one after the session — and a rule that knows only the shape it was written
    against refuses the agent's own workspace (measured 2026-12-29: thirteen refusals, every one a folder the
    agent had just made). Both are read, and a shape neither matches is asked about, not refused."""
    base = Path(os.path.realpath(f"/tmp/claude-{os.getuid()}"))
    return [base / _encoded(Path(os.path.realpath(repo))), base / "s"]


def _guard_inside(path: Path, repo: Path) -> bool:
    """Inside the repository, a fresh `mktemp` folder, or one of the host's scratch folders: what the agent may
    remove without asking."""
    root = Path(os.path.realpath(repo))
    return (path != root and path.is_relative_to(root)) or path.is_relative_to(GUARD_TEMP) or any(
        path != scratch and path.is_relative_to(scratch) for scratch in _guard_scratch(repo))


GUARD_NEVER_REMOVED = ("/etc", "/usr", "/var", "/bin", "/sbin", "/lib", "/lib64", "/boot", "/opt", "/srv",
                       "/sys", "/proc", "/dev", "/run", "/root")


def _guard_beyond_asking(path: Path, repo: Path) -> bool:
    """A removal nobody approves in passing: the root, the home folder itself, anything holding the repository,
    or a path of the system rather than of the person. Everywhere else outside the repository is asked about,
    since the owner is the one who knows whether that folder matters (the owner, 2026-12-29)."""
    home = Path(os.path.realpath(Path.home()))
    if path == path.parent or path == home or Path(os.path.realpath(repo)).is_relative_to(path):
        return True
    return not path.is_relative_to(home) and any(path.is_relative_to(d) or path == Path(d)
                                                 for d in GUARD_NEVER_REMOVED)


def _guard_git_dirty(cwd: Path, untracked: bool, ignored: bool = False,
                     paths: list[str] | None = None) -> list[str]:
    """The paths a discard would touch, named rather than counted, so each can be asked about by itself."""
    args = ["status", "--porcelain"] + (["--ignored"] if ignored else []) + (["--", *paths] if paths else [])
    try:
        lines = [l for l in git(cwd, *args).splitlines() if l.strip()]
    except (subprocess.CalledProcessError, OSError):
        return []
    named = [l[3:].split(" -> ")[-1].strip().strip('"') for l in lines if l.startswith(("??", "!!")) == untracked]
    return [n for n in named if n]


def _guard_beyond_recovery(cwd: Path, paths: list[str]) -> list[str]:
    """Those of the paths whose working-tree bytes git holds in no object of its own. Content git still holds is
    content a discard cannot lose — `git cat-file` or `git fsck --lost-found` brings it back — and the rule is
    about the loss, not about the command (`d-5ed7e8-5cedf9`). A path git cannot be asked about counts as lost:
    the doubt refuses rather than asks (the owner, 2026-12-29)."""
    lost = []
    for path in paths:
        try:
            blob = git(cwd, "hash-object", "--", path).strip()
            git(cwd, "cat-file", "-e", f"{blob}^{{blob}}")
        except (subprocess.CalledProcessError, OSError):
            lost.append(path)
    return lost


def _guard_branch(cwd: Path) -> str:
    try:
        return git(cwd, "symbolic-ref", "--short", "-q", "HEAD").strip()
    except (subprocess.CalledProcessError, OSError):
        return ""


def _guard_opt(words: list[str], option: str) -> bool:
    """Whether git could read one of the words as `option`: git takes any unambiguous prefix of a long option, down to
    `--x`, so every prefix is read as it; an ambiguous one is refused by git as well, and over-reading it costs
    nothing (the review of 0.0.42's fixes)."""
    for word in words:
        if word == "--":
            return False
        flag = word.split("=", 1)[0]
        if flag.startswith("--") and len(flag) >= 3 and option.startswith(flag):
            return True
    return False


def _guard_git(args: list[str], cwd: Path, raw: str) -> list[tuple[str, str]]:
    found, configs, i = [], [], 0
    while i < len(args) and args[i].startswith("-"):
        flag = args[i]
        if flag in ("-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env") and i + 1 < len(args):
            if flag == "-C":
                cwd = _guard_path(args[i + 1], cwd) or cwd
            elif flag in ("-c", "--config-env"):
                configs.append(args[i + 1])
            i += 2
            continue
        if flag.startswith("--config-env="):
            configs.append(flag.split("=", 1)[1])
        elif flag.startswith("-c") and len(flag) > 2:
            configs.append(flag[2:])
        i += 1
    if any(c.lower().startswith("core.hookspath") for c in configs):
        found.append(("deny", guard_text("hooks_skipped", what="a `core.hooksPath` override")))
    if i >= len(args):
        return found
    sub, rest = args[i], args[i + 1:]
    if _guard_opt(rest, "--no-verify"):
        found.append(("deny", guard_text("hooks_skipped", what=f"`git {sub} --no-verify`")))
    if sub == "commit":
        for word in rest:
            if word == "--":
                break
            if word.startswith("-") and not word.startswith("--"):
                for letter in word[1:]:
                    if letter == "n":
                        found.append(("deny", guard_text("hooks_skipped", what="`git commit -n`")))
                    if letter in "mFcCtSu":  # each takes a value: the rest of the word is it
                        break
    remote = re.compile(r"remote\.[^.]+\.(mirror|push)\b", re.I)  # a push the config makes forced, mirrored or to main
    reads = any(w.startswith("--get") or w in ("--list", "-l") for w in rest)
    if (sub == "push" and any(remote.match(c) for c in configs)
            or sub == "config" and not reads and any(remote.match(w) for w in rest)
            or sub == "remote" and rest[:1] == ["add"] and any(w.startswith("--mirror") for w in rest)):
        found.append(("ask", guard_text("remote_push_setting")))
    if sub == "push":
        found += _guard_push(rest, cwd)
    elif sub == "config":
        keys = [w for w in rest if w.lower() == "core.hookspath"]
        if keys:
            at = rest.index(keys[0])
            value = rest[at + 1] if at + 1 < len(rest) else None
            if any(w in ("--unset", "--unset-all", "unset") for w in rest) or (
                    value is not None and "--get" not in rest and value != ".githooks"):
                found.append(("deny", guard_text("hooks_path_set", what=f"`git config core.hooksPath{' ' + value if value else ''}`")))
    elif sub in ("reset", "checkout", "restore", "switch", "clean", "rm"):
        found += _guard_discard(sub, rest, cwd)
    return found


def _guard_push(rest: list[str], cwd: Path) -> list[tuple[str, str]]:
    takes = {"-o", "--push-option", "--receive-pack", "--exec"}
    words, i = [], 0
    while i < len(rest):
        if rest[i] in takes or (rest[i].startswith("--") and "=" not in rest[i] and _guard_opt([rest[i]], "--repo")):
            i += 2
            continue
        words.append(rest[i])
        i += 1
    flags = [w for w in words if w.startswith("-")]
    positional = [w for w in words if not w.startswith("-")]
    shorts = "".join(f[1:] for f in flags if not f.startswith("--"))
    forced = "f" in shorts or any(_guard_opt([f], o) for f in flags for o in ("--force", "--force-with-lease"))
    forced = forced or "d" in shorts or any(_guard_opt([f], o) for f in flags for o in ("--delete", "--prune"))  # deletes
    mirror = any(_guard_opt([f], "--mirror") for f in flags)  # makes the remote match this clone, deleting what it lacks
    forced = forced or mirror
    named_remote = _guard_opt(rest, "--repo")
    specs = positional if named_remote else positional[1:]
    main = mirror or any(_guard_opt([f], o) for f in flags for o in ("--all", "--branches"))
    main = main or (not specs and "--tags" not in flags and _guard_branch(cwd) in GUARD_PROTECTED)
    for spec in specs:
        if spec.lstrip("+") == ":":  # a matching push: every branch both sides have, `main` among them
            forced, main = forced or spec.startswith("+"), True
            continue
        forced = forced or spec.startswith(("+", ":"))  # `+` forces it, `:dst` deletes dst
        spec = spec.lstrip("+")
        dst = spec.split(":", 1)[1] if ":" in spec else spec
        if dst in ("HEAD", "@") or (not dst and ":" not in spec):
            dst = _guard_branch(cwd)
        dst = dst.removeprefix("refs/").removeprefix("heads/")  # git reads `heads/main` and `refs/heads/main` as main
        main = main or any(fnmatch.fnmatchcase(b, dst) or fnmatch.fnmatchcase(f"heads/{b}", dst) for b in GUARD_PROTECTED)
    if not main:
        return []
    if push_main_pref() == "owner":
        return [("deny", guard_text("push_main_owner",
                                    remote=named_remote or (positional[0] if positional else "origin")))]
    if forced:
        remote = named_remote or (positional[0] if positional else "origin")
        branch = next((b for b in GUARD_PROTECTED if any(b in spec for spec in specs)), GUARD_PROTECTED[0])
        return [("ask", guard_text("forced_push_main", remote=remote, branch=branch))]
    return []


def _guard_discard(sub: str, rest: list[str], cwd: Path) -> list[tuple[str, str]]:
    def lose(dirty: list[str], what: str) -> list[tuple[str, str]]:
        if not dirty:
            return []
        lost = _guard_beyond_recovery(cwd, dirty)
        if lost:
            return [("deny", guard_text("discard", sub=sub, what=what, count=len(lost)))]
        return [("ask", guard_text("discard_held", sub=sub, what=what, count=len(dirty)))]

    shorts = "".join(w[1:] for w in rest if w.startswith("-") and not w.startswith("--"))
    forced = _guard_opt(rest, "--force") or "f" in shorts
    if sub == "reset":
        hard = _guard_opt(rest, "--hard")
        return lose(_guard_git_dirty(cwd, untracked=False), "uncommitted changes") if hard else []
    if sub == "rm":
        if not forced or _guard_opt(rest, "--cached"):
            return []
        named = rest[rest.index("--") + 1:] if "--" in rest else [w for w in rest if not w.startswith("-")]
        return lose(_guard_git_dirty(cwd, untracked=False, paths=named), "uncommitted changes")
    if sub == "clean":
        dry = "n" in shorts or _guard_opt(rest, "--dry-run")
        if dry or not forced:
            return []
        return lose(_guard_git_dirty(cwd, untracked=True, ignored="x" in shorts or "X" in shorts), "untracked files")
    if sub == "restore":
        staged_only = (_guard_opt(rest, "--staged") or "S" in shorts) and not (
            _guard_opt(rest, "--worktree") or "W" in shorts)
        named = rest[rest.index("--") + 1:] if "--" in rest else [w for w in rest if not w.startswith("-")]
        return [] if staged_only else lose(_guard_git_dirty(cwd, untracked=False, paths=named), "uncommitted changes")
    if sub == "switch":
        forced = forced or _guard_opt(rest, "--discard-changes")
        return lose(_guard_git_dirty(cwd, untracked=False), "uncommitted changes") if forced else []
    # checkout: forced, or given paths (after `--`, or a word that names a path here)
    if "-b" in rest or "-B" in rest:
        return []
    paths = rest[rest.index("--") + 1:] if "--" in rest else [w for w in rest if not w.startswith("-") and (
        w == "." or (cwd / w).exists())]
    if forced:
        return lose(_guard_git_dirty(cwd, untracked=False), "uncommitted changes")
    if paths:
        return lose(_guard_git_dirty(cwd, untracked=False, paths=paths), "uncommitted changes")
    return []


def _guard_secret_dirs(resolved: bool = True) -> list[Path]:
    """The folders of `bundle.py secret`'s file keychain and index: this machine's, and the default one; as the disk
    resolves them, or also as spelt (a glob is matched against both)."""
    given = (_secrets_dir(), Path.home() / ".config/agent-guides/secrets")
    found = [Path(os.path.realpath(d)) for d in given]
    return found if resolved else list(dict.fromkeys(found + [Path(os.path.normpath(d)) for d in given]))


def _guard_glob_reaches(pattern: Path, folder: Path) -> bool:
    """Whether a glob, segment by segment, could expand to the folder or a path inside it."""
    want, have = folder.parts, pattern.parts
    return len(have) >= len(want) and all(fnmatch.fnmatchcase(w, h) for w, h in zip(want, have))


_SECRET_NAMES = (".env", ".envrc", ".env.local", ".ssh", ".aws", ".docker")


def _guard_secret_spot(word: str, cwd: Path, local: dict[str, str] | None = None) -> bool:
    """Whether a path names a secret once normalised (`.`, `..`, `//`, a link, the folder `cd` left), or a glob could
    expand to one: a hidden name's pattern that matches a secret's name, or a match on the disk now."""
    expanded = _guard_expand(word, local)
    if expanded is None or "\n" in expanded or len(expanded) > 4096:
        return False
    candidates = [expanded]
    if re.search(r"[*?\[]", expanded):
        if any(part.startswith(".") and re.search(r"[*?\[]", part) and any(
                fnmatch.fnmatchcase(n, part) for n in _SECRET_NAMES) for part in Path(expanded).parts):
            return True
        spelt = Path(os.path.normpath(cwd / expanded))
        if any(_guard_glob_reaches(spelt, d) for d in _guard_secret_dirs(resolved=False)):
            return True
        pattern = expanded if Path(expanded).is_absolute() else str(Path(glob.escape(str(cwd))) / expanded)
        candidates += glob.glob(pattern)[:200]
    for candidate in candidates:
        path = Path(os.path.realpath(cwd / candidate))
        if SECRET_TEXT.search(path.as_posix()) or any(path.is_relative_to(d) for d in _guard_secret_dirs()):
            return True
    return False


_GIT_READERS = {"show", "cat-file", "grep", "blame", "annotate", "diff", "difftool", "archive"}
_GIT_PATCH = {"-p", "-u", "--patch", "--patch-with-stat", "--patch-with-raw", "--full-diff"}


def _guard_git_reads_secret(args: list[str]) -> bool:
    """Whether git prints a dotenv or other secret file's content: a `REV:path` (or `:path`) naming one, or a path
    given to a subcommand that prints content (`show`, `cat-file`, `grep`, `blame`, `diff`, `log -p`)."""
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env") else 1
    if i >= len(args):
        return False
    sub, rest = args[i], args[i + 1:]
    log = sub in ("log", "whatchanged") and any(w in _GIT_PATCH or re.fullmatch(r"-[A-Za-z]*p[A-Za-z]*", w)
                                                for w in rest)
    if sub not in _GIT_READERS and not log:
        return False
    for word in rest:
        if word.startswith("-") and word != "-":
            continue
        path = word.rsplit(":", 1)[-1] if ":" in word else word
        if path and SECRET_TEXT.search(path):
            return True
    return False


def _guard_names_secret(name: str, args: list[str], cwd: Path | None = None,
                        local: dict[str, str] | None = None) -> bool:
    """Whether a command names a secret as something to read. What `echo`, `printf` and git write or name is data, and
    so is a search's pattern or glob; a word with spaces counts only when it ends in a secret's path."""
    if name in ("echo", "printf", "git", ":", "true"):
        return False
    skip, pattern = False, name in _GREPS
    for word in args:
        if skip:
            skip = False
            continue
        if name in _GREPS:
            if word in ("-g", "--glob", "--iglob", "--exclude", "--include", "--exclude-dir", "-e", "--regexp"):
                skip, pattern = True, pattern and word not in ("-e", "--regexp")
                continue
            if word.startswith(("--glob=", "--iglob=", "--exclude=", "--include=", "--exclude-dir=", "--regexp=")):
                pattern = pattern and not word.startswith("--regexp=")
                continue
            if pattern and not word.startswith("-"):
                pattern = False
                continue
        if re.search(r"\s", word):
            if SECRET_PATH.search(word):
                return True
        elif any(SECRET_TEXT.search(part) for part in word.split("=")):
            return True
        elif cwd is not None and not word.startswith("-") and _guard_secret_spot(word, cwd, local):
            return True
    return False


def _guard_inline_program(name: str, args: list[str]) -> str | None:
    """The program a shell or an interpreter is given on its command line (`-c`, `-e`, `--eval`), or None. A flag
    cluster is read letter by letter as the program reads it: a shell's `-co pipefail CMD` and `-eoc pipefail CMD`
    take `pipefail` as the option's value and CMD as the program (the review of 0.0.42's last fixes)."""
    if name in _SHELLS:
        given, skip = False, 0
        for word in args:
            if skip:
                skip -= 1
                continue
            if word == "--":
                continue
            if word in ("--rcfile", "--init-file"):
                skip = 1  # a long option's value, not the program
                continue
            if re.fullmatch(r"[-+][A-Za-z]+", word):
                given = given or (word[0] == "-" and "c" in word[1:])
                skip = sum(ch in "oO" for ch in word[1:])
                continue
            if word.startswith("--"):
                continue
            return word if given else None
        return None
    inline = {"perl": "eE", "node": "ep", "php": "r", "ruby": "e"}.get(name, "c" if _INTERPRETERS.match(name) else "")
    for i, word in enumerate(args[:-1]):
        if word in ("--eval", "--print") or (re.fullmatch(r"-[A-Za-z]+", word) and word[-1] in inline):
            return args[i + 1]
    return None


def _guard_reads_program(name: str, args: list[str]) -> bool:
    """Whether a shell or an interpreter takes its program from standard input, rather than from a script or flag."""
    if not (name in _SHELLS or _INTERPRETERS.match(name)):
        return False
    inline = {"perl": "eE", "node": "ep", "php": "r", "ruby": "e"}.get(name, "c" if name in _SHELLS else "cm")
    valued = "oO" if name in _SHELLS else "WX" if name.startswith("python") else ""
    skip = False
    for word in args:
        if skip:
            skip = False
            continue
        if valued and re.fullmatch(r"[-+][A-Za-z]+", word) and any(ch in valued for ch in word[1:]):
            if any(ch in inline for ch in word[1:]):
                return False  # `-co pipefail CMD`: the program is on the command line
            skip = True  # `-o pipefail`, `-eo pipefail`, `-EW ignore`: the flag takes the next word
            continue
        if word == "-":
            return True
        if word == "--":
            continue
        if word.startswith("--"):
            if word in ("--eval", "--print", "--command") or word.startswith(("--eval=", "--print=")):
                return False
            continue
        if word.startswith("-"):
            if name in _SHELLS and "s" in word[1:]:
                return True
            if any(ch in inline for ch in word[1:]):
                return False
            continue
        return False
    return True


def _guard_keychain_dump(name: str, args: list[str]) -> bool:
    """Whether a command prints a keychain's values: `security find-*-password -w` or `-g`, `dump-keychain`, `export`,
    its interactive mode (commands read from standard input); `secret-tool lookup` or `search`."""
    if name == "secret-tool":
        return bool(args) and args[0] in ("lookup", "search")
    if name != "security":
        return False
    i = 0
    while i < len(args) and args[i].startswith("-"):
        if "i" in args[i][1:] and not args[i].startswith("--"):
            return True  # `security -i`: the commands come from standard input, unread here
        i += 2 if args[i] == "-p" else 1
    if i >= len(args):
        return False
    sub, rest = args[i], args[i + 1:]
    if sub in ("dump-keychain", "export", "interactive"):
        return True
    return sub.startswith("find-") and sub.endswith("-password") and any(
        w.startswith("-") and not w.startswith("--") and set(w[1:]) & {"w", "g"} for w in rest)


def _guard_expands(word: str) -> bool:
    """Whether a word's value is known only when the shell runs it: a variable, a backtick, a substitution."""
    return "$" in word or "`" in word


def _guard_bundle_call(name: str, args: list[str]) -> list[str] | None:
    """The words after the bundle's tool when a command runs a file named `bundle.py` (directly or through `python`),
    or None. A script word the shell expands, followed by `secret`, counts as the tool: its subcommand then reads as
    an expansion, which is refused."""
    if name == "bundle.py":
        return args
    if not re.fullmatch(r"python[\d.]*", name):
        return None
    i = 0
    while i < len(args) and args[i].startswith("-"):
        if args[i] == "-" or (not args[i].startswith("--") and set(args[i][1:]) & {"c", "m"}):
            return None  # the program is inline, a module, or standard input: not the tool
        i += 2 if args[i] in ("-W", "-X") else 1
    if i >= len(args):
        return None
    if _guard_expands(args[i]) and "secret" in args[i + 1:]:
        return [GUARD_SUBST, *args[i + 1:]]
    return args[i + 1:] if Path(args[i]).name == "bundle.py" else None


_INLINE_FLAGS = {"bun": {"-e", "--eval", "-p", "--print"}, "deno": {"eval", "repl"}, "lua": {"-e", "-"},
                 "luajit": {"-e", "-"}, "rscript": {"-e", "--expr"}, "osascript": {"-e"},
                 "pwsh": {"-c", "-command", "-encodedcommand", "-ec", "-e"},
                 "powershell": {"-c", "-command", "-encodedcommand", "-ec", "-e"}}
_STDIN_PROGRAMS = {"-", "/dev/stdin", "/dev/fd/0"}
_GIT_RUNS = ("core.pager", "pager.", "alias.", "core.sshcommand", "core.editor", "core.fsmonitor", "sequence.editor",
             "diff.external", "core.hookspath")
_UV_VALUED = {"--with", "--python", "-p", "--from", "--env-file", "--directory", "--project", "--group", "--extra",
              "--with-requirements", "--index", "--index-url"}


def _guard_after_flags(args: list[str], valued: set[str] = frozenset()) -> list[str]:
    """The words after a program's leading flags, a valued flag's value skipped."""
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in valued else 1
    return args[i:]


def _guard_secret_command(cmd: list[str]) -> str | None:
    """Why `secret run`'s command would print the values it is handed, or None: a shell, an environment printer, an
    interpreter given its program inline or on standard input, a program whose own language reads the
    environment. A script file it runs is not read here; the redaction hook is the net behind it."""
    words, through = _guard_unwrap(list(cmd))
    if not words:
        return "`env` with no command, which prints the environment" if "env" in through else "no command"
    name, args = Path(words[0]).name, words[1:]
    low = name.lower()
    inline = "with its program inline or on standard input, which can print them"
    if name in _SHELLS:
        return f"a shell (`{name}`), which expands them into what it prints"
    if name in _ENV_PRINTERS:
        return f"`{name}`, which prints the environment"
    if _INTERPRETERS.match(name) or low in _INLINE_FLAGS:
        if (_INTERPRETERS.match(name) and (_guard_inline_program(name, args) is not None
                                           or _guard_reads_program(name, args))):
            return f"`{name}` {inline}"
        if low in _INLINE_FLAGS and (not args and low in ("osascript", "pwsh", "powershell") or any(
                a.lower().split("=", 1)[0] in _INLINE_FLAGS[low] for a in args)):
            return f"`{name}` {inline}"
        if any(a in ("-p", "--print", "--eval") or a.startswith(("--print=", "--eval=")) or a in _STDIN_PROGRAMS
               for a in args):
            return f"`{name}` {inline}"
    if name in _ENV_READERS:
        return f"`{name}`, whose program reads {_ENV_READERS[name]}"
    if any("/proc/" in w and re.search(r"env|[*?\[]", w.split("/proc/", 1)[1]) for w in words):
        return "a read of a process's `environ`"
    if name == "find":  # what `-exec` runs is a command of its own
        for at, word in enumerate(args):
            if word in ("-exec", "-execdir", "-ok", "-okdir"):
                inner = args[at + 1:]
                ends = [k for k, w in enumerate(inner) if w in (";", "\\;", "+")]
                inner = inner[:ends[0]] if ends else inner
                why = _guard_secret_command(inner) if inner else None
                if why:
                    return why
        return None
    if name == "script":
        if any(a == "-c" or (a.startswith("-") and not a.startswith("--") and "c" in a[1:]) for a in args):
            return "`script -c`, which runs its command through a shell"
        rest = _guard_after_flags(args, {"-F", "-t", "-T", "-E", "-I", "-O", "-B", "-m"})[1:]  # its log file first
        return _guard_secret_command(rest) if rest else "`script` with no command, which starts a shell"
    if name == "busybox":
        return _guard_secret_command(args) if args else None
    if name in ("npx", "bunx", "pnpx"):
        if any(a in ("-c", "--call") or a.startswith("--call=") for a in args):
            return f"`{name} -c`, which runs its command through a shell"
        rest = _guard_after_flags(args, {"-p", "--package"})
        return _guard_secret_command(rest) if rest else None
    if name == "uv" and args[:1] == ["run"]:
        rest = _guard_after_flags(args[1:], _UV_VALUED)
        return _guard_secret_command(rest) if rest else None
    if name == "git":
        configs = [args[k + 1] for k, a in enumerate(args[:-1]) if a in ("-c", "--config-env")]
        configs += [a[2:] for a in args if a.startswith("-c") and len(a) > 2]
        if any(c.lower().startswith(_GIT_RUNS) for c in configs):
            return "`git -c` with a setting that runs a command (a pager, an alias, an editor)"
    return None


def _guard_secret(rest: list[str], cwd: Path, repo: Path, raw: str, local: dict[str, str] | None,
                  stdin_file: bool) -> list[tuple[str, str]]:
    """`bundle.py secret`: its sources are read by the tool, which prints no value, so naming a dotenv file passes;
    `run`'s command after `--` is checked as any command is, and refused when it would print the environment."""
    named = rest[1:rest.index("--")] if rest[:1] == ["run"] and "--" in rest else rest[1:2]
    for spec in named:
        if not (spec.startswith("keychain:") or DOTENV_NAME.match(Path(spec).name)):
            return [("deny", guard_text("secret_source", spec=spec))]
    if rest[:1] != ["run"]:
        return []
    if "--" not in rest:
        return [("deny", guard_text("secret_run_shape", what="no `--` separates the sources from the command"))]
    at = rest.index("--")
    cmd = rest[at + 1:]
    if not cmd or at < 2:
        return [("deny", guard_text("secret_run_shape", what="a source before `--` or a command after it is missing"))]
    why = _guard_secret_command(cmd)
    if why:
        return [("deny", guard_text("secret_run_leaks", why=why))]
    return _guard_simple(cmd, cwd, repo, raw, local, stdin_file)


def _guard_simple(words: list[str], cwd: Path, repo: Path, raw: str,
                  local: dict[str, str] | None = None, stdin_file: bool = False) -> list[tuple[str, str]]:
    """The findings for one simple command, already split from its operators and redirections."""
    words = _guard_unwrap(words)[0]
    if not words:
        return []
    name, args = (words[0] if words[0] == "." else Path(words[0]).name), words[1:]
    found: list[tuple[str, str]] = []
    named = next((a for a in args if SECRET_TEXT.search(a)), "")
    secret = ("deny", guard_text("secret_read", what=f"`{named}`" if named else f"what `{name}` reads"))
    fetched = ("deny", guard_text("download_run", runner=name))
    tool = _guard_bundle_call(name, args)
    if tool is not None and ((tool[:1] and _guard_expands(tool[0]))
                             or (tool[:1] == ["secret"] and any(_guard_expands(w) for w in tool))):
        return [("deny", guard_text("bundle_literal"))]
    if tool is not None and tool[:1] == ["secret"]:
        return _guard_secret(tool[1:], cwd, repo, raw, local, stdin_file)
    if (_guard_names_secret(name, args, cwd, local) or _guard_keychain_dump(name, args)
            or (name == "git" and _guard_git_reads_secret(args))):
        found.append(secret)
    if "prefs" in args and "push_main" in args[args.index("prefs"):]:
        found.append(("ask", guard_text("push_main_pref")))
    inline = _guard_inline_program(name, args)
    if name in ("eval", "source", "."):
        if any(GUARD_FETCH in w for w in args):
            found.append(fetched)
        if name == "eval":
            found += guard_findings(" ".join(args), cwd, repo)
    elif name in _SHELLS or _INTERPRETERS.match(name):
        script = next((w for w in args if not w.startswith("-")), None) if inline is None else inline
        if script is not None and GUARD_FETCH in script:
            found.append(fetched)
    if inline is not None and name in _SHELLS:
        found += guard_findings(inline, cwd, repo)
    elif inline is not None and _INTERPRETERS.match(name) and SECRET_TEXT.search(inline):
        found.append(secret)
    if name == "git":
        found += _guard_git(args, cwd, raw)
    elif name == "rm":
        found += _guard_rm(args, cwd, repo, local)
    elif name in _GREPS or name == "find":
        recursive = name in ("rg", "ag", "ack") or (name == "find" and any(  # find lists names; it reads with these
            w in ("-exec", "-execdir", "-ok", "-okdir", "-delete") for w in args)) or any(
            w in ("--recursive", "-r", "-R") or (re.match(r"^-[a-zA-Z]+$", w) and set(w[1:]) & {"r", "R"})
            for w in args if name != "find")
        home, root = Path(os.path.realpath(Path.home())), Path("/")
        searched = [p for p in (_guard_path(w, cwd) for w in args if not w.startswith("-")) if p is not None]
        if recursive and any(p in (home, root) or any(d.is_relative_to(p) for d in _guard_secret_dirs())
                             for p in searched):
            found.append(("deny", guard_text("home_search", name=name)))
    elif name in ("curl", "wget"):
        found += _guard_upload(name, args, stdin_file)
    writers = {"tee", "cp", "mv", "rm", "chmod", "chown", "truncate", "ln", "install", "touch", "sponge"}
    in_place = (name == "sed" and any(re.match(r"^-[a-zA-Z]*i", w) or w.startswith("--in-place") for w in args)) or (
        name == "perl" and any(re.match(r"^-[a-zA-Z]*i", w) for w in args)) or (
        name in ("awk", "gawk") and ("inplace" in args or "-iinplace" in args))
    if name in writers or in_place:
        found += _guard_write([w for w in args if not w.startswith("-")], cwd, repo, local)
    elif name == "dd":
        found += _guard_write([w[3:] for w in args if w.startswith("of=")], cwd, repo, local)
    return found


def _guard_rm(args: list[str], cwd: Path, repo: Path, local: dict[str, str] | None = None) -> list[tuple[str, str]]:
    flags = [w for w in args if w.startswith("-") and w != "--"]
    recursive = any(w == "--recursive" or (not w.startswith("--") and set(w[1:]) & {"r", "R"}) for w in flags)
    if not recursive:
        return []
    targets = args[args.index("--") + 1:] if "--" in args else [w for w in args if not w.startswith("-")]
    expanded: list[str] = []
    for target in targets:
        word = _guard_expand(target, local)
        pattern = word if word and Path(word).is_absolute() else str(Path(glob.escape(str(cwd))) / (word or ""))
        matches = sorted(glob.glob(pattern)) if word and re.search(r"[*?\[]", word) else []
        expanded += matches or [target]
    for target in expanded:
        path = _guard_path(target, cwd, local)
        if path is None:
            return [("deny", guard_text("rm_unknown", target=target))]
        if not _guard_inside(path, repo):
            if _guard_beyond_asking(path, repo):
                return [("deny", guard_text("rm_outside", target=target, path=path))]
            return [("ask", guard_text("rm_outside_ask", target=target, path=path))]
        if path.is_relative_to(Path(os.path.realpath(repo)) / ".git"):
            return [("deny", guard_text("rm_history", target=target))]
    return []


def _guard_upload(name: str, args: list[str], stdin_file: bool = False) -> list[tuple[str, str]]:
    """Whether `curl` or `wget` sends a file from the disk: `@file`, `name@file`, `<file`, an upload flag, or
    standard input when the command reads it from a file."""
    upload = [("deny", guard_text("upload", name=name))]

    def from_disk(flag: str, value: str) -> bool:
        if flag in ("-T", "--upload-file", "--post-file", "--body-file"):
            return value != "-" or stdin_file
        if flag in ("-H", "--header"):
            return value.startswith("@") and (value != "@-" or stdin_file)
        if flag in ("-d", "--data", "--data-binary", "--data-ascii", "--json"):
            return value.startswith("@") and (value != "@-" or stdin_file)
        if flag == "--data-urlencode":
            return bool(re.match(r"^[^=@]*@", value)) and (not value.endswith("@-") or stdin_file)
        if flag in ("-F", "--form"):
            return bool(re.search(r"=[@<](?!-(?:;|$))", value)) or (bool(re.search(r"=[@<]-", value)) and stdin_file)
        return False

    longs = {"--upload-file", "--post-file", "--body-file", "--data", "--data-binary", "--data-ascii", "--json",
             "--data-urlencode", "--form", "--header"}
    shorts = {"d": "-d", "T": "-T", "F": "-F", "H": "-H"} if name == "curl" else {}
    valued = set("oXAeuUxEKbcwmrCPQyYz")  # curl's other short flags that take a value
    i = 0
    while i < len(args):
        word, nxt = args[i], args[i + 1] if i + 1 < len(args) else ""
        if word.startswith("--"):
            flag, eq, value = word.partition("=")
            if flag in longs:
                if from_disk(flag, value if eq else nxt):
                    return upload
                i += 1 if eq else 2
                continue
        elif word.startswith("-") and len(word) > 1:
            for k, ch in enumerate(word[1:], 1):
                if ch in shorts:
                    if from_disk(shorts[ch], word[k + 1:] or nxt):
                        return upload
                    break
                if ch in valued:
                    break
        i += 1
    return []


def _guard_user_settings() -> tuple[Path, ...]:
    """The host's user-level settings files, where a hook can be turned off for every repository."""
    base = Path(os.path.realpath(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"))
    return (base / "settings.json", base / "settings.local.json")


def _guard_write(paths: list[str], cwd: Path, repo: Path, local: dict[str, str] | None = None) -> list[tuple[str, str]]:
    root = Path(os.path.realpath(repo))
    for word in paths:
        path = _guard_path(word, cwd, local)
        if path is not None and path == Path(os.path.realpath(_prefs_file())):
            return [("ask", guard_text("push_main_pref_file", path=path))]
        if path is not None and path in _guard_user_settings():
            return [("ask", guard_text("user_settings", path=path))]
        if path is None or not path.is_relative_to(root) or path == root:
            continue
        rel = path.relative_to(root).as_posix()
        if any(rel == g.rstrip("/") or rel.startswith(g) or g.startswith(rel + "/") for g in GUARD_PATHS):
            return [("ask", guard_text("guard_path", path=rel))]
    return []


_ANSI_ESCAPED_QUOTE = re.compile(r"\$'(?:[^'\\]|\\.)*\\'", re.S)  # `$'...\'...`: shlex ends the quote where bash does not


def _guard_join(text: str) -> str:
    """Line continuations joined where bash joins them, read over the whole text with one quote state: a backslash
    before a newline joins outside quotes and in double quotes, never in single quotes, `$'...'` or a comment."""
    out, quote, comment, starts, dollars, i = [], "", False, True, 0, 0
    while i < len(text):
        ch = text[i]
        if comment:
            comment = ch != "\n"
            starts = not comment
            out.append(ch)
            i += 1
            continue
        if ch == "\\" and quote != "'":
            if i + 1 < len(text) and text[i + 1] == "\n" and quote != "$'":
                i += 2  # the continuation: bash removes both
                continue
            out.append(text[i:i + 2])  # an escaped character is text
            i += 2
            starts, dollars = False, 0
            continue
        if not quote and ch == "#" and starts:
            comment = True
        elif quote:
            quote = "" if ch == quote[-1] else quote
        elif ch in "'\"":
            quote = "$'" if ch == "'" and dollars % 2 else ch
        starts = not quote and ch in " \t\n;&|()"
        dollars = dollars + 1 if ch == "$" and not quote else 0
        out.append(ch)
        i += 1
    return "".join(out)


# A command whose exit status a reader or a gate acts on. Piped, its status is the filter's, and the check's is
# gone (`i-5ed7e8-602fe4`): three incidents in three sessions, twice with the rule already written down.
GUARD_CHECK_WORDS = ("check", "verify", "privacy", "tests", "close", "red-check", "trailers", "docs-drift",
                     "commit", "build", "unittest", "pytest", "align", "cycle", "author", "ids", "decisions")


def _guard_check_run(name: str, args: list[str]) -> str:
    """What this command is called, when it is one whose exit status something acts on; `` when it is not.
    One place decides it, so the note and anything that comes to read it say the same thing."""
    words = [name, *args]
    tool = next((Path(w).name for w in words if Path(w).name in ("release.py", "bundle.py")), "")
    said = next((w for w in words[1:] if not w.startswith("-") and w in GUARD_CHECK_WORDS), "")
    if tool and said:
        return f"{tool} {said}"
    return said if said in ("unittest", "pytest") else ""


def guard_findings(text: str, cwd: Path, repo: Path) -> list[tuple[str, str]]:
    """Every finding in a command line: each simple command, each pipeline, each substitution, each heredoc fed to
    an interpreter."""
    found: list[tuple[str, str]] = []
    if _GIT_ENV_HOOKS.search(text):
        found.append(("deny", guard_text("hooks_skipped", what="a `core.hooksPath` override in the environment")))
    text, bodies = _guard_heredocs(_MKTEMP.sub(GUARD_TEMP, text))
    for owner, body in bodies:
        if owner in _SHELLS:
            found += guard_findings(body, cwd, repo)
        elif _INTERPRETERS.match(owner) and _secret_used_as_path(body):
            found.append(("deny", guard_text("secret_read", what=f"a heredoc run by `{owner}`")))
    if _ANSI_ESCAPED_QUOTE.search(text):
        found.append(("ask", guard_text("ansi_quote")))
    text, inner = _guard_substitutions(_guard_join(text))
    for body in inner:
        found += guard_findings(body, cwd, repo)
    local: dict[str, str] = {}
    tokens = _guard_tokens(text)
    stage: list[str] = []
    pipeline: list[tuple[str, list[str], set[str]]] = []

    def end_stage() -> None:
        nonlocal cwd
        words, stdin_file, i = [], False, 0
        while i < len(stage):
            word = stage[i]
            redirect = i + 1 < len(stage) and re.fullmatch(r"[<>&]+\|?", stage[i + 1])
            if re.fullmatch(r"\d+", word) and redirect:
                i += 1  # a file descriptor's number, then its redirection
                continue
            if re.fullmatch(r"[<>&]+\|?", word) and ">" in word and not word.endswith("&"):
                if i + 1 < len(stage):
                    found.extend(_guard_write([stage[i + 1]], cwd, repo, local))
                i += 2
                continue
            if word in ("<", "<>") and i + 1 < len(stage):
                target = stage[i + 1]
                if SECRET_TEXT.search(target):
                    found.append(("deny", guard_text("secret_read", what=f"`{target}`")))
                stdin_file = stdin_file or target != "/dev/null"
                i += 2
                continue
            if re.fullmatch(r"[<>&]+", word):
                i += 2
                continue
            words.append(word)
            i += 1
        while words and (words[0] in _KEYWORDS or re.match(r"^\w+=", words[0])):
            head = words.pop(0)
            if "=" in head:
                name, value = head.split("=", 1)
                expanded = _guard_expand(value, local)
                if expanded is not None:
                    local[name] = expanded
        if words and words[0] in ("cd", "pushd"):
            target = words[1] if len(words) > 1 else "~"
            path = _guard_path(target, cwd, local)
            if SECRET_TEXT.search(target) or (path is not None and SECRET_TEXT.search(path.as_posix())):
                found.append(("deny", guard_text("secret_folder", what=f"`{target}`")))
            cwd = path or cwd
        elif words:
            found.extend(_guard_simple(words, cwd, repo, text, local, stdin_file))
            unwrapped, through = _guard_unwrap(words)
            if unwrapped:
                pipeline.append((Path(unwrapped[0]).name, unwrapped[1:], through))
        stage.clear()

    outer: list[Path] = []
    for token in tokens + [";"]:
        if token in _OPERATORS:
            end_stage()
            if token == "(":
                outer.append(cwd)
            elif token == ")" and outer:
                cwd = outer.pop()
            if token not in ("|", "|&"):
                fetch = next((k for k, (n, _, _) in enumerate(pipeline) if n in ("curl", "wget")), None)
                if fetch is not None and any(
                        _guard_reads_program(n, a) or ("xargs" in through and (n in _SHELLS or _INTERPRETERS.match(n)))
                        for n, a, through in pipeline[fetch + 1:]):
                    runner = next((n for n, a, t in pipeline[fetch + 1:] if _guard_reads_program(n, a)
                                   or ("xargs" in t and (n in _SHELLS or _INTERPRETERS.match(n)))), "a shell")
                    found.append(("deny", guard_text("download_run", runner=runner)))
                checked = _guard_check_run(pipeline[0][0], pipeline[0][1]) if len(pipeline) > 1 else ""
                if checked and "pipefail" not in text:
                    found.append(("note", guard_text("filtered_check", check=checked, filter=pipeline[1][0])))
                pipeline.clear()
        else:
            stage.append(token)
    return found


# --- the host's settings against the blocks table ----------------------------------------------------
# `d-5ed7e8-88af7c`: what the blocks table (`d-5ed7e8-d900ae`) says holds is read against the settings that would hold
# it. Each finding is a warning: the settings belong to the owner, and a row may be waiting for its enforcer.

BLOCKS_TABLES = ("meta/blocks.md", "docs/blocks.md")
_PERMISSION_RULE = re.compile(r"^(?:Bash|Read|Edit|Write|WebFetch|Agent)\(.+\)$")
_BROAD_ALLOW = re.compile(r"^Bash(?:\((?:\*|(?:curl|wget|ssh|scp|rsync|nc|rm|git|gh|python[\d.]*|node|ruby|perl|php|deno|bun"
                          r"|npx|sh|bash|zsh|sudo|docker|env|xargs|eval|exec|source|find|cat|awk|gawk|sed|time|nohup"
                          r"|timeout|nice)(?: \*|:\*))\))?$")
_EXCLUDED_READERS = {"cat", "head", "tail", "less", "more", "cp", "tar", "zip", "find", "grep", "rg", "curl", "wget",
                     "docker", "podman", "env", "xargs"}


def _as_dict(value: object) -> dict:
    return value if isinstance(value, dict) else {}


def _as_list(value: object) -> list:
    return value if isinstance(value, list) else []


def _settings_files(repo: Path) -> list[tuple[str, dict]]:
    out = []
    for shown, path in (("the user settings", user_settings_path()),
                        (".claude/settings.json", repo / ".claude/settings.json"),
                        (".claude/settings.local.json", repo / ".claude/settings.local.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        except (ValueError, OSError):
            data = {}
        out.append((shown, _as_dict(data)))
    return out


def _guard_wired(files: list[tuple[str, dict]]) -> bool:
    """Whether the guard runs before every Bash command: a PreToolUse hook whose matcher takes Bash, in a settings file
    or the installed and enabled core plugin, with no settings file turning every hook off."""
    if any(d.get("disableAllHooks") is True for _, d in files):
        return False

    def takes_bash(matcher: str) -> bool:
        try:
            return matcher in ("", "*") or bool(re.fullmatch(matcher, "Bash"))
        except re.error:
            return False

    for _, data in files:
        for entry in _as_list(_as_dict(data.get("hooks")).get("PreToolUse")):
            entry = _as_dict(entry)
            if takes_bash(str(entry.get("matcher") or "")) and any(
                    "hook guard" in str(_as_dict(h).get("command") or "") for h in _as_list(entry.get("hooks"))):
                return True
    enabled = [_as_dict(d.get("enabledPlugins")).get(PLUGIN_ID) for _, d in files]
    if next((e for e in reversed(enabled) if e is not None), True) is False:
        return False
    plugin = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "plugins/installed_plugins.json"
    try:
        return PLUGIN_ID in _as_dict(_as_dict(json.loads(plugin.read_text(encoding="utf-8"))).get("plugins"))
    except (OSError, ValueError):
        return False


def _empty_setting(value: object) -> bool:
    """No keys, or only empty containers all the way down (`{"permissions": {"allow": []}}`)."""
    if isinstance(value, dict):
        return all(_empty_setting(v) for v in value.values())
    return isinstance(value, list) and not value


_BUNDLE_HOOK = re.compile(r"bundle\.py\"?\s+hook\s+([\w-]+)")


def _bundle_hooks(data: dict) -> set[tuple[str, str]]:
    """The (host event, `bundle.py hook` subcommand) pairs a settings or hooks file wires."""
    return {(event, name) for event, name, _ in _bundle_hook_runs(data)}


def _bundle_hook_runs(data: dict) -> set[tuple[str, str, bool]]:
    """(host event, `bundle.py hook` subcommand, whether it runs as the plugin's copy, `--from-plugin`) for each
    command a settings or hooks file wires; a command's fallback after ` || ` is not read."""
    return {(str(event), m.group(1), " --from-plugin" in run)
            for event, entries in _as_dict(data.get("hooks")).items()
            for entry in _as_list(entries) for h in _as_list(_as_dict(entry).get("hooks"))
            for run in [str(_as_dict(h).get("command") or "").split(" || ")[0]]
            for m in _BUNDLE_HOOK.finditer(run)}


def _plugin_enabled(files: list[tuple[str, dict]]) -> bool | None:
    """The core plugin's `enabledPlugins` value in the most local settings layer that states one, or None."""
    return next((e for e in reversed([_as_dict(d.get("enabledPlugins")).get(PLUGIN_ID) for _, d in files])
                 if e is not None), None)


def _plugin_hooks(repo: Path, files: list[tuple[str, dict]]) -> set[tuple[str, str, bool]]:
    """What the installed core plugin wires for this repository (`_bundle_hook_runs` of its `hooks/hooks.json`), read
    under each install path the host's `plugins/installed_plugins.json` records for the user or for this project;
    empty when the plugin is disabled or nothing can be read, so nothing is guessed. The one reader of the plugin's
    wiring: the settings-layer warning and the project copy's yield (`plugin_runs_hook`) both use it."""
    if _plugin_enabled(files) is False:
        return set()
    registry = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "plugins/installed_plugins.json"
    out: set[tuple[str, str, bool]] = set()
    try:
        entries = _as_list(_as_dict(_as_dict(json.loads(registry.read_text(encoding="utf-8"))).get("plugins")).get(PLUGIN_ID))
        here = repo.resolve()
    except (OSError, ValueError):
        return out
    for entry in map(_as_dict, entries):
        if entry.get("scope") not in (None, "user") and not _same_path(entry.get("projectPath"), here):
            continue  # installed for another project
        try:
            out |= _bundle_hook_runs(_as_dict(json.loads((Path(str(entry.get("installPath"))) / "hooks/hooks.json")
                                                         .read_text(encoding="utf-8"))))
        except (OSError, ValueError, TypeError):
            continue
    return out


def _same_path(path: object, resolved: Path) -> bool:
    try:
        return bool(path) and Path(str(path)).resolve() == resolved
    except OSError:
        return False


def settings_layer_warnings(repo: Path) -> list[str]:
    """What sits in the wrong settings layer (`d-5ed7e8-ce1ea5`, the table in `method/templates/blocks.md`): an empty
    local file, a project key repeating the user layer's with the same value, and a `bundle.py hook` the project wires
    for an event the enabled core plugin wires too, so it runs twice."""
    files = _settings_files(repo)
    user, project = files[0][1], files[1][1]
    out = []
    local = repo / ".claude/settings.local.json"
    if local.is_file() and _empty_setting(files[2][1]):
        out.append(".claude/settings.local.json holds nothing: the local layer keeps this machine's and temporary "
                   "entries only, and is deleted when empty")
    for key in sorted(k for k in project if k in user and project[k] == user[k]):
        out.append(f".claude/settings.json: `{key}` repeats the user settings with the same value: the owner's "
                   "preference across repositories lives in the user layer only")
    # A plugin whose commands say `--from-plugin` runs its copy and the project's yields (`plugin_runs_hook`), so the
    # two run once; only an older plugin, without the flag, runs beside the project's copy.
    older = {(event, hook) for event, hook, flagged in _plugin_hooks(repo, files) if not flagged}
    for event, hook in sorted(_bundle_hooks(project) & older):
        out.append(f".claude/settings.json: `bundle.py hook {hook}` on {event} is wired by the enabled ag-core plugin "
                   "too, an older one that runs beside it, so it runs twice: update the plugin, or remove it from the "
                   "project")
    return out


def settings_warnings(repo: Path) -> list[str]:
    """What the blocks table says holds and the host's settings do not, and what the settings open that it does not name."""
    table = next((repo / t for t in BLOCKS_TABLES if (repo / t).is_file()), None)
    if table is None:
        return []
    rows = [line for line in table.read_text(encoding="utf-8").splitlines()
            if line.startswith("|") and not re.match(r"^\|[\s|:-]+\|$", line)][1:]
    files = _settings_files(repo)
    rules = {key: {str(r) for _, d in files for r in _as_list(_as_dict(d.get("permissions")).get(key))}
             for key in ("allow", "deny", "ask")}
    env = {k for _, d in files for k in _as_dict(d.get("env"))}
    guarded = _guard_wired(files)
    named: set[str] = set()
    out: list[str] = []
    for row in rows:
        cells = [c.strip() for c in row.strip("|").split("|")]
        spans = re.findall(r"`([^`]+)`", row)
        named |= set(spans)
        if len(cells) < 3 or not cells[2].lower().startswith("intended"):
            continue
        action = cells[0]
        for match in re.finditer(r"`([^`]+)`", row):
            rule = match.group(1)
            if not _PERMISSION_RULE.match(rule) or "..." in rule:
                continue
            said = re.findall(r"\b(deny|ask|allow)", row[:match.start()].lower())
            wanted = (said[-1],) if said else ("allow", "deny", "ask")
            if not any(rule in rules[key] for key in wanted):
                out.append(f"blocks: '{action}' names `{rule}`, which no settings file holds"
                           + (f" under `{wanted[0]}`" if said else ""))
        for name in sorted(set(re.findall(r"\bCLAUDE_CODE_[A-Z_]+\b", row))):
            if name not in env:
                out.append(f"blocks: '{action}' names `{name}`, which no settings file's `env` sets")
        if "guard hook" in row and not guarded:
            out.append(f"blocks: '{action}' is held by the guard hook, which no settings file nor installed plugin wires "
                       "(`bundle.py hook guard` as a PreToolUse hook on Bash)")
    for shown, data in files:
        for rule in _as_list(_as_dict(data.get("permissions")).get("allow")):
            if _BROAD_ALLOW.match(str(rule)) and rule not in named:
                out.append(f"settings: `{rule}` is allowed in {shown}, any argument with no prompt, and "
                           f"{table.relative_to(repo).as_posix()} has no row for it")
    if not any(_as_dict(d.get("permissions")).get("disableBypassPermissionsMode") == "disable" for _, d in files):
        out.append("settings: the bypass mode is reachable (`permissions.disableBypassPermissionsMode` is not "
                   "`\"disable\"`): it skips every prompt, the guards' included")
    sandbox: dict = {}
    for _, data in files:
        sandbox.update(_as_dict(data.get("sandbox")))
    if sandbox.get("enabled") is True:
        for pattern in _as_list(sandbox.get("excludedCommands")):
            program = Path((re.split(r"[\s:]", str(pattern).strip()) or [""])[0]).name
            if program in _SHELLS or _INTERPRETERS.match(program) or program in _EXCLUDED_READERS:
                out.append(f"settings: `{pattern}` runs outside the sandbox (`sandbox.excludedCommands`), where its "
                           "reads of secrets are not denied; name a narrower command")
    return list(dict.fromkeys(out))


# `i-88fb1d-d208c7`, and `d-5ed7e8-00d857` for how narrow this is kept. Three review rounds on 2026-12-23 found
# twenty-three defects in a wider version of this check, two of them false positives introduced while fixing the
# round before. Every one lived in a guess about shell syntax: which programs write a file, which flags mean a dry
# run, which stage merely navigates. So the check now guesses nothing. A write is a redirection, which the shell
# itself marks; a refusable stage is one the host's own `permissions` rules match, which the host itself declares.
# It catches less and is answerable from two tables. Anything it misses is as silent as it was before it existed.
# A target that is not a file to lose: the standard streams, a terminal, and any file descriptor.
_GUARD_SINKS = {"/dev/null", "/dev/stderr", "/dev/stdout", "/dev/stdin", "/dev/tty"}
_GUARD_DESCRIPTOR = re.compile(r"/dev/fd/\d+|/proc/(?:self|\d+)/fd/\d+")
_GUARD_STAGE_BREAKS = {"&&", "||", ";", "|", "|&", ";;", "&"}
_GUARD_REDIRECT = re.compile(r"(?:\d*|&)>>?\|?")


def _guard_blank_tests(text: str) -> str:
    """Every context where a `>` is not a redirection, blanked. The contexts are a closed set — a test
    expression, an arithmetic expansion, a parameter expansion, a quoted string, an escape — which is why this
    is completed against the set rather than patched case by case, and why it is the one thing in this check
    that reads shell syntax at all. Four review rounds on 2026-12-23 each found one more member: a pattern that
    could not nest, a scanner blind to quotes, then `$'...'`, an escaped `>` and `${...}`."""
    out, i, n = list(text), 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "\\":  # an escaped character is literal, an escaped `>` included
            out[i:i + 2] = " " * len(out[i:i + 2])
            i += 2
            continue
        if text.startswith("$'", i):  # a dollar-quote: backslash escapes work inside it, so `\\'` does not close
            j = i + 2
            while j < n and text[j] != "'":
                j += 2 if text[j] == "\\" else 1
            end = min(j + 1, n)
            out[i:end] = " " * (end - i)
            i = end
            continue
        if ch in "'\"":
            j, close = i + 1, -1
            while j < n:
                if text[j] == "\\" and ch == '"':
                    j += 2
                    continue
                if text[j] == ch:
                    close = j
                    break
                j += 1
            end = close + 1 if close != -1 else n
            out[i:end] = " " * (end - i)
            i = end
            continue
        if text.startswith("${", i):
            start, depth = i, 1
            i += 2
            while i < n and depth:
                depth += 1 if text[i] == "{" else -1 if text[i] == "}" else 0
                i += 1
            out[start:i] = " " * (i - start)
            continue
        if text.startswith("[[", i):
            close = text.find("]]", i + 2)
            end = close + 2 if close != -1 else n
            out[i:end] = " " * (end - i)
            i = end
            continue
        if text.startswith("$((", i) or text.startswith("((", i):
            start, depth = i, 2
            i += 3 if text.startswith("$((", i) else 2
            while i < n and depth:
                depth += 1 if text[i] == "(" else -1 if text[i] == ")" else 0
                i += 1
            out[start:i] = " " * (i - start)
            continue
        i += 1
    return "".join(out)


def _guard_stages(text: str) -> list[list[str]]:
    """The command line's stages, split on every operator that starts a new simple command."""
    stages: list[list[str]] = [[]]
    for token in _guard_tokens(text):
        if token in _GUARD_STAGE_BREAKS:
            stages.append([])
        elif token not in ("(", ")"):
            stages[-1].append(token)
    return [s for s in stages if s]


def _guard_stage_writes(words: list[str]) -> str:
    """The file a stage redirects into, or "". A redirection and nothing else: the shell marks it, so there is
    nothing to guess, and `sed -i` or `cp` is missed on purpose rather than guessed at wrongly."""
    for i, word in enumerate(words):
        if _GUARD_REDIRECT.fullmatch(word) and not word.endswith("&") and i + 1 < len(words) \
                and words[i + 1] not in _GUARD_SINKS and not _GUARD_DESCRIPTOR.fullmatch(words[i + 1]):
            return words[i + 1]
    return ""


def _guard_permission_rules(repo: Path) -> list[str]:
    """Every `Bash(...)` pattern the host's own settings mark `ask` or `deny`, across the files it merges."""
    out: list[str] = []
    for _, data in _settings_files(repo):
        for key in ("ask", "deny"):
            for rule in _as_list(_as_dict(data.get("permissions")).get(key)):
                match = re.fullmatch(r"Bash\((.+)\)", str(rule).strip())
                if match:
                    out.append(match.group(1).strip())
    return [p for p in dict.fromkeys(out) if p and p.strip("*: ")]


def _guard_rule_matches(line: str, rule: str) -> bool:
    """A rule against a command line the way the host reads it: `cmd:*` is a prefix, `*` elsewhere is the only
    wildcard, and a rule with neither matches only itself. `fnmatch` is not used, because it would give `?` and
    `[...]` a meaning a URL or a glob written into a rule does not intend (the fourth round, 2026-12-23)."""
    if rule.endswith(":*"):
        prefix = rule[:-2].strip()
        return line == prefix or line.startswith(prefix + " ")
    if "*" in rule:
        return re.fullmatch(".*?".join(re.escape(part) for part in rule.split("*")), line) is not None
    return line == rule


def _guard_stage_line(words: list[str]) -> str:
    """A stage as the host reads it: the words as written, without its redirections. Normalising it — stripping
    assignments, unwrapping `sudo` and `env`, naming the program rather than its path — made the guard match
    what the host would not and miss what it would, in both directions (the fourth round, 2026-12-23)."""
    out, i = [], 0
    while i < len(words):
        if _GUARD_REDIRECT.fullmatch(words[i]):
            i += 2
            continue
        out.append(words[i])
        i += 1
    return " ".join(out)


def guard_compound(text: str, cwd: Path, repo: Path) -> list[tuple[str, str]]:
    """A host answers a shell call whole, so an edit that shares a command with anything refusable never lands
    when the answer is no, and the work is lost rather than paused. Asked about, never denied: the owner may
    still approve it, and the reason says what to send on its own instead."""
    text, _ = _guard_heredocs(_MKTEMP.sub(GUARD_TEMP, text))
    text, _ = _guard_substitutions(_guard_join(_guard_blank_tests(text)))
    stages = _guard_stages(text)
    if len(stages) < 2:
        return []
    writes = [(i, _guard_stage_writes(s)) for i, s in enumerate(stages)]
    writes = [(i, w) for i, w in writes if w]
    if not writes:
        return []
    rules = _guard_permission_rules(repo)
    written = {i for i, _ in writes}
    for i, stage in enumerate(stages):
        if i in written:
            continue
        line = _guard_stage_line(stage)
        for rule in rules:
            if _guard_rule_matches(line, rule):
                part = rule.removesuffix(":*").strip().rstrip("*").strip() or rule
                return [("ask", guard_text("compound_edit", edit=writes[0][1], part=part))]
    return []


def guard_verdict(repo: Path, command: str, cwd: Path | None = None) -> tuple[str, str]:
    """`deny`, `ask` or ``, with the reasons: the strictest finding wins, and each reason is said once."""
    found = guard_findings(command or "", Path(cwd or repo), Path(repo))
    compound = guard_compound(command or "", Path(cwd or repo), Path(repo))
    for level in ("deny", "ask"):
        reasons = list(dict.fromkeys(r for l, r in found + compound if l == level))
        if not reasons:
            continue
        if level == "deny":
            # A deny used to take the split advice with it, and that advice is the one sentence this check
            # exists to say: the whole command is refused and the edit inside it is lost anyway.
            reasons += [r for _, r in compound if r not in reasons]
        return level, " ".join(reasons)
    # A `note` is said and not acted on: the command runs, and what the agent would otherwise misread is named
    # beside it. It exists because a refusal is the wrong instrument for a command that is correct and only its
    # reading is at risk (`i-5ed7e8-602fe4`, the owner 2026-12-29).
    return "", " ".join(dict.fromkeys(r for l, r in found + compound if l == "note"))


def guard_spare() -> Path:
    """Where the guard keeps a copy of the last version of the tool that ran: outside every repository, so a merge, an
    edit half made or a checkout cannot break both (2026-12-08: conflict markers left in the repository's copy made
    every command an owner's question)."""
    return Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "agent-guides/guard/bundle.py"


def refresh_guard_spare() -> None:
    """Copies this running tool to the spare when it differs in size or time: a tool that is running parses."""
    spare, me = guard_spare(), Path(__file__)
    stamp, mine = spare.parent / "VERSION", _tool_version() or ""
    try:
        held = stamp.read_text(encoding="utf-8").strip() if stamp.is_file() else ""
        if spare.is_file() and SEMVER.match(held) and (not SEMVER.match(mine) or semver_key(mine) < semver_key(held)):
            return  # one spare serves every repository on the machine: an older release never replaces a newer one
        if spare.is_file() and spare.read_bytes() == me.read_bytes():
            return
        spare.parent.mkdir(parents=True, exist_ok=True)
        part = spare.with_suffix(".part")
        part.write_bytes(me.read_bytes())
        os.replace(part, spare)
        if SEMVER.match(mine):
            stamp.write_text(mine + "\n", encoding="utf-8")
    except OSError:
        pass  # a spare that cannot be written leaves the guard as it was: it still runs from the repository's copy


def hook_guard(repo: Path, event: dict) -> str:
    """The host's PreToolUse answer for a Bash command, or nothing when the command passes."""
    if event.get("tool_name") != "Bash":
        return ""
    command = str((event.get("tool_input") or {}).get("command") or "")
    _GUARD_LANGUAGE[0] = guard_language(repo)
    budget = guard_budget(repo)
    try:
        decision, reason = _guard_timed(repo, command, Path(event.get("cwd") or repo), budget)
    except GuardTimeout as exc:
        _guard_failed(repo, str(event.get("session_id") or ""), command, exc)
        try:
            load = f"{os.getloadavg()[0]:.0f}"
        except OSError:
            load = "?"
        decision, reason = "ask", guard_text("budget", seconds=budget, load=load)
    except Exception as exc:  # noqa: BLE001 - `d-5ed7e8-ca4f26`: a guard that cannot read a command asks about it
        _guard_failed(repo, str(event.get("session_id") or ""), command, exc)
        decision, reason = "ask", guard_text("unreadable", error=f"{type(exc).__name__}: {exc}")
    finally:
        _GUARD_LANGUAGE[0] = "en"
    guard_log("guard", command, decision or "pass", reason or "none", str(event.get("session_id") or ""))
    if not decision:
        # A note: the command runs and the host is handed the sentence beside it, with no decision in the
        # payload, so nothing stops and nothing is approved (`i-5ed7e8-602fe4`).
        return "" if not reason else json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "additionalContext": f"guard (`meta/blocks.md`): {reason}"}})
    return json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                              "permissionDecisionReason": f"guard (`meta/blocks.md`): {reason}"}})


class GuardTimeout(Exception):
    """The guard ran past its budget."""


def guard_budget(repo: Path) -> float:
    """The guard's budget under the limit its wiring gives it (the second review of 2026-12-09): a release's settings
    may wire the guard with less than `GUARD_BUDGET` needs (0.0.44 wrote 10 s), and a guard the host kills lets the
    command run unchecked. The smallest `timeout` on a wired `hook guard` less 2 s, never under 3 s; `GUARD_BUDGET`
    when none can be read."""
    limits = [h["timeout"] for _, data in _settings_files(repo)
              for entry in _as_list(_as_dict(data.get("hooks")).get("PreToolUse"))
              for h in map(_as_dict, _as_list(_as_dict(entry).get("hooks")))
              if " hook guard " in str(h.get("command") or "").split(" || ")[0] + " "
              and isinstance(h.get("timeout"), (int, float)) and not isinstance(h.get("timeout"), bool)]
    return min(GUARD_BUDGET, max(3, min(limits) - 2)) if limits else GUARD_BUDGET


def _guard_timed(repo: Path, command: str, cwd: Path, budget: float | None = None) -> tuple[str, str]:
    """The verdict within `budget` seconds (`guard_budget`), or `GuardTimeout`: a slow read asks, never lets the host
    run it."""
    import signal
    import threading
    if threading.current_thread() is not threading.main_thread() or not hasattr(signal, "setitimer"):
        return guard_verdict(repo, command, cwd)
    budget = GUARD_BUDGET if budget is None else budget

    def expire(signum: int, frame: object) -> None:
        raise GuardTimeout(f"no verdict within {budget:g} s")

    previous = signal.signal(signal.SIGALRM, expire)
    started = time.monotonic()
    delay, interval = signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        return guard_verdict(repo, command, cwd)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous if previous is not None else signal.SIG_DFL)
        if delay:  # an earlier timer, less the time this took
            signal.setitimer(signal.ITIMER_REAL, max(delay - (time.monotonic() - started), 0.001), interval)


def _guard_failures_file(repo: Path) -> Path:
    git_dir = Path(git(repo, "rev-parse", "--path-format=absolute", "--git-dir").strip())
    return git_dir / "agent-guides" / "guard-failures.jsonl"


def _guard_failed(repo: Path, session: str, command: str, exc: BaseException) -> None:
    """One line per failure, in the clone's git folder: local, never committed, read by the close."""
    try:
        path = _guard_failures_file(repo)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as out:
            # Both fields pass the redactor, as the guard log's do: this is the second place the guard writes a
            # command to disk, and the command here is by definition the one it could not read — the least
            # ordinary one in the session, and the error often quotes it back (`two-doors-are-not-a-guard`).
            out.write(json.dumps({"session": session, "command": redact_credentials(command)[:GUARD_LOG_COMMAND],
                                  "error": redact_credentials(f"{type(exc).__name__}: {exc}")[:200]}) + "\n")
    except (subprocess.CalledProcessError, OSError):
        pass


def guard_failures(repo: Path, session: str | None = None) -> list[str]:
    """The commands the guard could not read, in one session or in every one."""
    try:
        lines = _guard_failures_file(repo).read_text(encoding="utf-8").splitlines()
    except (subprocess.CalledProcessError, OSError):
        return []
    out = []
    for line in lines:
        try:
            entry = _as_dict(json.loads(line))
        except ValueError:
            continue
        if session is None or entry.get("session") == session:
            out.append(str(entry.get("command") or ""))
    return out


def guard_failures_step(repo: Path) -> "CloseStep":
    session = os.environ.get("CLAUDE_CODE_SESSION_ID") or None
    failed = guard_failures(repo, session) if session else []
    return CloseStep("guard failures", False, tuple(
        [f"{len(failed)} command(s) the guard could not read, each asked of the owner; each becomes a failing test "
         "and a fix:"] + [f"  `{c[:160]}`" for c in failed]) if failed else ("none this session",))


def plugin_runs_hook(repo: Path, host_event: str, name: str) -> bool:
    """Whether the enabled core plugin runs `hook NAME` on `host_event` here, so the project's copy, wired by
    `activate --wire` (`d-5ed7e8-232dd8`), stays silent and the hook runs once (the owner, 2026-12-09). Anything that
    cannot be read answers no, so the project's copy runs: a hook is never skipped on a guess, and the plugin must be
    enabled in so many words. Only a plugin whose commands say `--from-plugin` counts, since an older one yields to
    the project's copy itself."""
    files = _settings_files(repo)
    if _plugin_enabled(files) is not True:
        return False
    # the review of 2026-12-09: a plugin older than the project's own tool would run an older hook in its place.
    # A tie goes to the project's copy (2026-12-29): a tree declares the version it was last released at and
    # holds everything written since, so at the same number the plugin is the older of the two whenever the
    # tree has moved. Seen that day — the plugin was brought level with the tree and every hook written that
    # day went silent, the guard's own log among them, with nothing anywhere to say so.
    plugin, own = _plugin_version() or "", _tool_version() or ""
    if not (SEMVER.match(plugin) and SEMVER.match(own)) or semver_key(plugin) <= semver_key(own):
        return False
    return any(hook == name and flagged and (event == host_event or not host_event)
               for event, hook, flagged in _plugin_hooks(repo, files))


# --- the question rules, where the question is asked ---------------------------------------------------
# Principle 15: up to four questions in one message, and on every decision question one more answer, *review more*
# (`d-5ed7e8-0fec6e`). The session that wrote the rule broke it on its next question, so it is held on the question
# tool itself; the home ran it as a hook of its own, and every carrier now runs it with the bundle's hooks
# (`d-5ed7e8-2cf493`). It fails open on input it cannot read: a hook must never be why the owner is not asked.

QUESTION_TOOL = "AskUserQuestion"
QUESTIONS_AT_ONCE = 4
REVIEW_MORE = re.compile(r"\b(review|revisar|ver)\s+m[aá]s\b|\breview more\b", re.I)
QUESTION_EXEMPT = re.compile(r"\b(pre-?flight|pre-?vuelo|fact|hecho|confirm(a|e)?r?\b)", re.I)  # read from the header


HEADER_CAP = 12  # the host shows the header as a chip and cuts it here
FIDELITY_RATIO = 3  # one answer explained this many times as fully as another is not the same fidelity
RECOMMENDED = re.compile(r"\((?:recommended|recomendad[ao])\)|\b(?:recommended|recomendad[ao])\b", re.I)


def question_shape(questions: list) -> list[str]:
    """What is wrong with a question's shape, judged without guessing at its meaning. Principle 15 asks for the
    recommendation first and the same fidelity for every answer; the host caps the header and renders the question
    as a question. Each of those is a fact about the object, so each is said plainly and none of them is taste.
    Nothing here reads a description for whether it is *good* — a word search standing in for that judgement was
    wrong in both directions, passing `for example X` with no case and failing a case that never says the word."""
    out = []
    for index, question in enumerate(_as_list(questions), 1):
        question = _as_dict(question)
        header = str(question.get("header") or "")
        asked = str(question.get("question") or "")
        where = f"question {index} ({header or asked[:40]!r})"
        options = [_as_dict(o) for o in _as_list(question.get("options"))]
        own = [o for o in options if not REVIEW_MORE.search(str(o.get("label") or ""))]
        if len(header) > HEADER_CAP:
            out.append(f"{where}: the header is {len(header)} characters and the host shows {HEADER_CAP}, so it "
                       f"is cut where you cannot see it; shorten it yourself")
        if asked and not asked.rstrip().endswith(("?", "？")):
            out.append(f"{where}: it does not end in a question mark, so what is being asked is left to be "
                       f"inferred from a statement")
        lengths = [len(str(o.get("description") or "")) for o in own]
        if any(n == 0 for n in lengths):
            out.append(f"{where}: an answer with no description at all; every answer says what it means")
        elif lengths and max(lengths) >= FIDELITY_RATIO * min(lengths):
            out.append(f"{where}: one answer is explained {max(lengths) // max(min(lengths), 1)} times as fully "
                       f"as another ({max(lengths)} characters against {min(lengths)}); principle 15 asks for the "
                       f"same fidelity for every answer, and the fuller one reads as the intended choice")
        said = [i for i, o in enumerate(own) if RECOMMENDED.search(
            f"{o.get('label') or ''} {o.get('description') or ''}")]
        if said and said[0] != 0:
            out.append(f"{where}: the recommended answer is not the first one; principle 15 puts it first, where "
                       f"it is read before the alternatives")
        seen: dict[str, str] = {}
        for option in own:
            label = str(option.get("label") or "")
            key = re.sub(r"[^\w]+", "", label).casefold()
            if key and key in seen:
                out.append(f"{where}: {label!r} and {seen[key]!r} read as the same answer, so the choice between "
                           f"them is not one a reader can make")
            seen[key] = label
    return out


def question_refusals(questions: list) -> list[str]:
    """What principle 15 forbids in one message of questions: too many, or a decision question with no way to
    ask for more review. The header alone says a question is a fact or a run's opening one."""
    questions = [q for q in questions if isinstance(q, dict)]
    out = []
    if len(questions) > QUESTIONS_AT_ONCE:
        out.append(f"{len(questions)} questions in one message; the cap is {QUESTIONS_AT_ONCE}: split the batch, never squeeze it")
    for index, question in enumerate(questions, 1):
        header = str(question.get("header") or "")
        labels = " | ".join(str(_as_dict(o).get("label") or "") for o in _as_list(question.get("options")))
        if not QUESTION_EXEMPT.search(header) and not REVIEW_MORE.search(labels):
            out.append(f"question {index} ({header or str(question.get('question') or '')[:40]!r}): no *review more* "
                       "answer among its options; every decision question carries it (a fact question says so in its "
                       "header) (`d-5ed7e8-0fec6e`)")
    return out


# The answer the hook adds, in the owner's questions language: the dialog it lands in is the one text of the
# bundle a person reads in their own language, as the guard's messages are (`prefs_language`).
REVIEW_MORE_OPTIONS = {
    "en": {"label": "Review more",
           "description": "Open more detail on these options before deciding: examples, prices, risks"},
    "es": {"label": "Revisar más",
           "description": "Abrir más detalle de estas opciones antes de decidir: ejemplos, precios, riesgos"},
}
OPTIONS_AT_MOST = 4  # the host's own cap on one question's options ("Other" is added by the host, not counted)


def repair_questions(questions: list, option: dict) -> tuple[list, list[str]]:
    """The decision questions given the one answer they lack, where the host's cap on options leaves room.
    Returns the questions, repaired where possible, and what could not be repaired (`i-5ed7e8-a33a53`): the rule
    holds at composition, which the host's PreToolUse `updatedInput` allows, instead of costing a turn at refusal."""
    out, unfixed = [], []
    for index, question in enumerate(questions, 1):
        if not isinstance(question, dict):
            out.append(question)
            continue
        header = str(question.get("header") or "")
        options = _as_list(question.get("options"))
        labels = " | ".join(str(_as_dict(o).get("label") or "") for o in options)
        if QUESTION_EXEMPT.search(header) or REVIEW_MORE.search(labels):
            out.append(question)
        elif len(options) < OPTIONS_AT_MOST and not question.get("multiSelect"):
            out.append({**question, "options": options + [dict(option)]})
        else:
            out.append(question)
            unfixed.append(f"question {index} ({header or str(question.get('question') or '')[:40]!r}) already holds "
                           f"{len(options)} options, the most the host shows: replace the least decisive one with "
                           f'{{"label": "{option["label"]}", "description": "{option["description"]}"}}')
    return out, unfixed


def reformulate_questions(questions: list) -> tuple[list, bool]:
    """The questions with every defect mended that can be mended **without inventing a word**: a statement
    given its question mark, and a recommended answer moved to the front, which only reorders what the author
    already wrote. Nothing here rewrites a description: a machine that rewords an answer hands the owner a
    sentence nobody decided to write. Returns the questions and whether anything was mended."""
    out, mended = [], False
    for question in questions:
        if not isinstance(question, dict):
            out.append(question)
            continue
        question = dict(question)
        asked = str(question.get("question") or "")
        if asked and not asked.rstrip().endswith(("?", "？")):
            question["question"] = asked.rstrip().rstrip(".") + "?"
            mended = True
        options = [_as_dict(o) for o in _as_list(question.get("options"))]
        said = [i for i, o in enumerate(options)
                if RECOMMENDED.search(f"{o.get('label') or ''} {o.get('description') or ''}")]
        if said and said[0] != 0:
            first = said[0]
            question["options"] = [options[first], *options[:first], *options[first + 1:]]
            mended = True
        out.append(question)
    return out, mended


def hook_question(repo: Path, event: dict) -> str:
    """The host's PreToolUse answer for the question tool. It stops the question only for what the host cannot
    show — more questions than the dialog holds, or an answer that cannot be added because the options are full.
    Everything else is **reformulated** where that takes no invented word, and what is left is said beside the
    question, which still reaches the owner (the owner, 2026-12-29)."""
    if event.get("tool_name") != QUESTION_TOOL:
        return ""
    tool_input = _as_dict(event.get("tool_input"))
    questions = _as_list(tool_input.get("questions"))
    refusals = question_refusals(questions)
    unfixed: list[str] = []
    repaired, mended = reformulate_questions(questions)
    if refusals and len(questions) <= QUESTIONS_AT_ONCE:
        repaired, unfixed = repair_questions(repaired, REVIEW_MORE_OPTIONS[prefs_language(repo, REVIEW_MORE_OPTIONS)])
        mended = mended or not unfixed
        refusals = [r for r in refusals if "no *review more*" not in r] + unfixed
    if refusals:
        return json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                  "permissionDecisionReason": "; ".join(refusals) + ". Fix the question "
                                                  "and ask again; nothing was shown to the owner."}})
    notes = question_shape(repaired)
    if not mended and not notes:
        return ""
    out: dict = {"hookEventName": "PreToolUse"}
    if mended:
        # "ask", not "allow": the question's own dialog is still the owner's to answer
        out |= {"permissionDecision": "ask", "updatedInput": {**tool_input, "questions": repaired},
                "permissionDecisionReason": "the question was reformulated where that took no invented word "
                                            "(`d-5ed7e8-0fec6e`)"}
    if notes:
        out["additionalContext"] = ("question shape, said and not acted on — the owner sees the question either "
                                    "way: " + "; ".join(notes))
    return json.dumps({"hookSpecificOutput": out})


def questions_asked(folders: list[Path], session: str) -> dict[str, int]:
    """One session's questions to the owner, from its transcript: the calls, the questions in them, and how many
    calls a hook refused or the owner answered. A measure the close reports, never a target."""
    counts = {"calls": 0, "questions": 0, "refused": 0, "answered": 0}
    calls: set[str] = set()
    for folder in folders:
        for path in sorted(folder.glob(f"{session}.jsonl")):
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                try:
                    message = _as_dict(_as_dict(json.loads(line)).get("message"))
                except ValueError:
                    continue
                for item in _as_list(message.get("content")):
                    item = _as_dict(item)
                    if item.get("type") == "tool_use" and item.get("name") == QUESTION_TOOL:
                        calls.add(str(item.get("id")))
                        counts["calls"] += 1
                        counts["questions"] += len(_as_list(_as_dict(item.get("input")).get("questions")))
                    elif item.get("type") == "tool_result" and str(item.get("tool_use_id")) in calls:
                        counts["refused" if item.get("is_error") else "answered"] += 1
    return counts


# --- the delegate ceiling, where the delegate is launched -------------------------------------------------
# `p-d335dc3d59`: the ceiling `carrier.toml [delegates] at_once` declares was counted only by the close, after the
# fact, when an excess can no longer be undone. A PreToolUse hook on the agent-launch tool (`Agent`, and `Task`, its
# older name) refuses the launch that would pass it. The hook sees the call, not how many delegates are alive, so
# the count is kept from the host's own lifecycle events: SubagentStart adds the agent (it fires on a spawn and on a
# resume, so a resumed agent counts as running), SubagentStop removes it (the host's hooks page, read 2026-12-08).
# The transcripts the close reads have no end marker, so a background agent and a finished one look alike there.
# Launches in one message are allowed before any of them has started, so each allowed launch holds a slot for
# `DELEGATE_PENDING_S`, released by the next start or by time. Every unreadable input passes: the hook may refuse a
# launch only on a count it read.

DELEGATE_TOOLS = ("Agent", "Task")
DELEGATE_PENDING_S = 60  # how long an allowed launch holds its slot before its SubagentStart arrives
DELEGATE_STALE_S = 6 * 60 * 60  # an agent silent this long, its stop missed (a crash, a killed host), stops counting


def _delegate_file(repo: Path) -> Path:
    """The live count, in the repository's common git folder, so every worktree of a session shares it."""
    common = Path(git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    return common / "agent-guides" / "delegates.json"


def _delegate_id(raw: object) -> str:
    """The host names one agent `agent-<id>` at its start and `<id>` at its stop; the bare id is the key."""
    text = str(raw or "")
    return text[len("agent-"):] if text.startswith("agent-") else text


def _delegate_alive(entry: dict, transcript: Path | None, now: float) -> bool:
    last = float(entry.get("since") or 0)
    if transcript is not None:
        try:
            last = max(last, transcript.stat().st_mtime)
        except OSError:
            pass
    return now - last <= DELEGATE_STALE_S


def _launch_key(event: dict) -> str:
    """One launch, named so that the host firing `PreToolUse` more than once for it is seen as one
    (`i-5ed7e8-3eb141`). The host's own id for the call when it sends one; otherwise the call itself,
    since two delegates of one batch differ in their brief and the same call repeated does not."""
    told = str(event.get("tool_use_id") or event.get("toolUseID") or "")
    if told:
        return told
    body = json.dumps([str(event.get("tool_name") or ""), _as_dict(event.get("tool_input"))],
                      sort_keys=True, default=str)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]


def hook_delegate(repo: Path, event: dict, now: float | None = None) -> str:
    """The host's answer at a delegate's launch, start or stop: a refusal when the session already runs the ceiling's
    number of delegates, the live count when it passes, nothing otherwise."""
    name = str(event.get("hook_event_name") or "")
    session = str(event.get("session_id") or "")
    launching = name in ("PreToolUse", "") and event.get("tool_name") in DELEGATE_TOOLS
    if not launching and name not in ("SubagentStart", "SubagentStop"):
        return ""
    if not session or not (repo / ".agents" / CARRIER_FILE).is_file():
        return ""
    ceiling = delegate_ceiling(repo)
    if launching and ceiling < 1:
        return ""
    now = time.time() if now is None else now
    try:
        path = _delegate_file(repo)
        path.parent.mkdir(parents=True, exist_ok=True)
        lock = open(path.with_suffix(".lock"), "a+", encoding="utf-8")
    except (OSError, subprocess.CalledProcessError):
        return ""
    with lock:
        try:
            import fcntl  # noqa: PLC0415 - absent on Windows, where launches in one message may race
            fcntl.flock(lock, fcntl.LOCK_EX)
        except (ImportError, OSError):
            pass
        try:
            state = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        except (OSError, ValueError):
            state = {}
        state = state if isinstance(state, dict) else {}
        own = _as_dict(state.get(session))
        running = {k: _as_dict(v) for k, v in _as_dict(own.get("running")).items()}
        # Written as a list before `i-5ed7e8-3eb141`, when a slot was counted and not named.
        raw = own.get("pending")
        pending = {str(k): float(v) for k, v in _as_dict(raw).items() if isinstance(v, (int, float))} \
            if isinstance(raw, dict) \
            else {f"old-{i}": float(v) for i, v in enumerate(_as_list(raw)) if isinstance(v, (int, float))}
        pending = {k: v for k, v in pending.items() if now - v <= DELEGATE_PENDING_S}
        answer = ""
        if name == "SubagentStart":
            agent = _delegate_id(event.get("agent_id"))
            if agent:
                running[agent] = {"type": str(event.get("agent_type") or "?"), "since": now}
                # The start does not name the launch that asked for it, so the oldest slot is the one it fills.
                for oldest in sorted(pending, key=lambda k: pending[k])[:1]:
                    pending.pop(oldest)
        elif name == "SubagentStop":
            running.pop(_delegate_id(event.get("agent_id")), None)
        elif launching:
            folder = Path(str(event.get("transcript_path") or "")).with_suffix("") / "subagents" \
                if event.get("transcript_path") else None
            running = {k: v for k, v in running.items()
                       if _delegate_alive(v, folder / f"agent-{k}.jsonl" if folder else None, now)}
            key = _launch_key(event)
            count = len(running) + len(pending) - (1 if key in pending else 0)
            kinds = ", ".join(f"{n} {t}" for t, n in sorted(collections.Counter(
                str(v.get("type") or "?") for v in running.values()).items()))
            if count >= ceiling:
                answer = json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse", "permissionDecision": "deny",
                    "permissionDecisionReason": (
                        f"{count} delegates already run in this session ({kinds or 'launched in this message'}), "
                        f"the ceiling this repository declares in carrier.toml [delegates] at_once is {ceiling}. "
                        "Wait for one to finish (its notification says so) and launch this one then, or do it in "
                        "the main thread; only the owner raises the ceiling.")}})
            else:
                pending.setdefault(key, now)
                answer = json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "additionalContext": f"Delegates: this launch makes {count + 1} of {ceiling} running in this "
                                         f"session" + (f" (already: {kinds})" if kinds else "") + "."}})
        if running or pending:
            state[session] = {"running": running, "pending": pending}
        else:
            state.pop(session, None)
        for other in [s for s in state if s != session]:  # a session long gone leaves nothing behind
            entries = _as_dict(_as_dict(state[other]).get("running"))
            kept = _as_dict(state[other]).get("pending")  # named since `i-5ed7e8-3eb141`, a list before it
            held = [t for t in (_as_dict(kept).values() if isinstance(kept, dict) else _as_list(kept))
                    if isinstance(t, (int, float)) and now - t <= DELEGATE_PENDING_S]
            if not held and not any(_delegate_alive(_as_dict(v), None, now) for v in entries.values()):
                state.pop(other)
        try:
            path.write_text(json.dumps(state), encoding="utf-8")
        except OSError:
            pass
    return answer


def hook_edit(repo: Path, event: dict) -> str:
    """PreToolUse on an edit: `allow` for a change that only adds to a judged guard, `ask` for every other one.

    The host evaluates its own `ask` rules whatever a hook returns, so a path judged here carries no blanket rule
    and this is its only gate (the permissions page, read 2026-12-24). It therefore answers `ask` wherever it
    cannot read the direction, and its caller answers `ask` when it raises.
    """
    data = event.get("tool_input") if isinstance(event.get("tool_input"), dict) else {}
    where = str(data.get("file_path") or "")
    if not where:
        return ""
    try:
        path = Path(os.path.realpath(where))
        rel = path.relative_to(Path(os.path.realpath(repo))).as_posix()
    except (ValueError, OSError):
        return ""  # outside this repository: the host's own rules speak for it
    if not any(rel.startswith(g) or rel == g.rstrip("/") for g in GUARD_JUDGED):
        return ""  # not a guard this judges; a guard that is not judged keeps its blanket rule
    tool = str(event.get("tool_name") or "")
    if tool == "Edit" and isinstance(data.get("old_string"), str) and isinstance(data.get("new_string"), str):
        if data.get("replace_all"):  # one spelling, every occurrence: the count is not in the payload
            decision, why = "ask", "`replace_all` changes every occurrence, so the edit is not one addition"
        else:
            decision, why = guard_edit_decision(rel, data["old_string"], data["new_string"])
    else:  # a `Write` replaces the file whole, and `MultiEdit`'s payload is not pinned by the host's own reference
        decision, why = "ask", f"a {tool or 'tool'} edit of a guard is not read as a direction"
    return json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": decision,
        "permissionDecisionReason": f"guard: {why} (`d-5ed7e8-27df4f`, narrowed 2026-12-24)"}})


HOOKS = {"session-start": hook_session_start, "edit": hook_edit, "prompt": hook_prompt, "after-edit": hook_after_edit, "stop": hook_stop,
         "guard": hook_guard, "question": hook_question, "redact": hook_redact, "delegate": hook_delegate}


def hook_output(name: str, text: str) -> str:
    """What the host reads from a hook: plain context at the start and at a request, a JSON message otherwise."""
    if not text:
        return ""
    if name == "after-edit":
        return json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": text}})
    if name in ("stop", "guard", "delegate", "edit"):
        return text  # already the host's JSON answer
    return text


# --- the close's deterministic part ----------------------------------------------------------------
# A close is mostly judgement (the entry's words, what went wrong, the hand-off); the checks around it are not,
# and were run by hand one by one. `bundle.py close` runs them in order and fails on any (`method/skills/close`).

@dataclass(frozen=True)
class CloseStep:
    name: str
    failed: bool
    lines: tuple[str, ...]


# A review finding or an owner's observation with no destination is lost at the close (p-2787bdee2a, step 6): the
# close skill's *Findings* table, `| Finding | Severity | Destination |`, read from the session log and from every
# Markdown file the range changed, outside fences and the release. A destination is one of three forms.
FINDING_DESTINATION = re.compile(r"\s*(?:fixed in\s+`?(?P<sha>[0-9a-f]{7,40})`?"
                                 r"|(?:roadmap|parked)\s+`?[dis]-[0-9a-f]{6}-[0-9a-f]{3,6}`?"
                                 r"|declined:\s*\S)", re.I)


def findings_step(repo: Path, rev: str | None) -> CloseStep:
    """The close's `findings`: fails on a row of a *Findings* table whose destination is none of the three forms."""
    paths = carrier_logs(repo)
    if rev:
        try:
            paths += [repo / p for p in sorted(_changed_in(repo, rev)) if p.endswith(".md") and not p.startswith(".agents/")]
        except subprocess.CalledProcessError:
            pass  # a base git cannot read: the log alone is read
    problems, rows = [], 0
    for path in dict.fromkeys(p for p in paths if p.is_file()):
        lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
        prose, table = _prose(lines), None
        for n, line in enumerate(lines, 1):
            if not prose[n - 1] or not line.lstrip().startswith("|"):
                table = None
                continue
            cells = [c.lower() for c in split_row(line)]
            if table is None:
                table = (cells.index("finding"), cells.index("destination")) if {"finding", "destination"} <= set(cells) else ()
                continue
            if not table or set(line.strip()) <= set("|-: "):
                continue
            row = split_row(line)
            what = row[table[0]] if len(row) > table[0] else ""
            where = row[table[1]] if len(row) > table[1] else ""
            rows += 1
            m = FINDING_DESTINATION.match(where)
            label = f"{path.relative_to(repo) if path.is_relative_to(repo) else path}:{n}"
            if not m:
                problems.append(f"{label}: {what!r} has no destination (fixed in <commit>, roadmap <i-id>, declined: <reason>)")
            elif m.group("sha"):
                try:
                    git(repo, "rev-parse", "--verify", "--quiet", m.group("sha") + "^{commit}")
                except subprocess.CalledProcessError:
                    problems.append(f"{label}: {what!r} is fixed in {m.group('sha')}, which names no commit here")
    if problems:
        return CloseStep("findings", True, tuple(problems))
    return CloseStep("findings", False, (f"{rows} findings, each with its destination" if rows else "no findings table read",))


def close_verdict(repo: Path, steps: list[CloseStep]) -> str:
    """The one line a close ends in: is this repository closed, and if not, what stops it.

    Counted 2026-12-23: the close was asked for three times in one session, and ended each time in a report of what
    every step did — from which a reader cannot tell a close that found nothing from a close that was not run
    (`i-5ed7e8-15711c`). The checks above say whether each check passed; this says whether the work is done. It
    judges only what is deterministic — the tree, the remote, the checks — and never claims the writer's part."""
    stopped = []
    failed = [s.name for s in steps if s.failed]
    if failed:
        stopped.append(f"{len(failed)} check{'s' if len(failed) > 1 else ''} failed ({', '.join(failed)})")
    dirty = [ln for ln in str(git(repo, "status", "--porcelain")).splitlines() if ln.strip()]
    if dirty:
        stopped.append(f"{len(dirty)} uncommitted file{'s' if len(dirty) > 1 else ''}")
    try:  # a branch with no upstream has nothing to be behind, and says nothing about it
        ahead = [ln for ln in str(git(repo, "rev-list", "@{u}..HEAD")).splitlines() if ln.strip()]
    except Exception:  # noqa: BLE001 - no upstream, no remote, or a detached head
        ahead = []
    if ahead:
        stopped.append(f"{len(ahead)} commit{'s' if len(ahead) > 1 else ''} not pushed")
    if stopped:
        return "verdict: not closed - " + "; ".join(stopped)
    return ("verdict: closed as far as a check reaches - the tree is clean, nothing waits to be pushed, every check "
            "passed; what the writer owes is listed above and no check can see it")


def close_report(repo: Path, base: str | None = None, fast: bool = False) -> list[CloseStep]:
    """Every check a close runs that needs no judgement, over the session's range when `base` is given. `fast`, the
    stop hook's, leaves out what reads every file or every transcript or asks the forge (verify and its privacy scan,
    local memory, the hand-off, delegate and question counts, the forge, the red-check): the close and the gate run them."""
    tree = repo / ".agents"
    steps = []
    if not fast:
        problems = verify_problems(tree) if tree.is_dir() else [f"{tree}: no bundle"]
        steps.append(CloseStep("verify", bool(problems), tuple(problems)))
    rev = f"{base}..HEAD" if base else None
    found, read, _ = trailer_problems(repo, rev)
    steps.append(CloseStep("trailers", bool(found), tuple(found) or (f"no attribution line over {read}",)))
    records = [p for p in (*carrier_logs(repo), repo / "docs/decisions.md", repo / "docs/roadmap.md",
                           repo / "meta/decisions.md", repo / "meta/roadmap.md") if p.is_file()]
    carrier = stored_carrier_id(repo) if (tree / CARRIER_FILE).is_file() else None
    errors, warnings, _ = record_id_check(records, carrier) if records else ([], [], {})
    steps.append(CloseStep("ids", bool(errors), tuple(errors + warnings) or (f"{len(records)} records read",)))
    logs = [p for p in (repo / "docs/decisions.md", repo / "meta/decisions.md") if p.is_file()]
    d_errors, d_warnings, _ = decision_check(logs) if logs else ([], [], {})
    steps.append(CloseStep("decisions", bool(d_errors), tuple(d_errors + d_warnings) or ("no proposed or unconfirmed row",)))
    steps.append(findings_step(repo, rev))
    if (repo / DOCS_MAP).is_file() and rev:
        fails, warns = docs_drift_range(repo, rev)
        steps.append(CloseStep("docs-drift", bool(fails), tuple(f"{d.doc}: not changed, while {', '.join(d.changed[:3])} did"
                                                                for d in fails + warns) or ("no document left behind",)))
    else:
        steps.append(CloseStep("docs-drift", False, ("no docs-map.toml, or no base given",)))
    if not fast:
        memory = memory_dir(repo.resolve())
        lone = [m for m in memory_report(memory, repo.resolve()) if m.searched and not m.found_in and not m.partly] \
            if memory.is_dir() else []
        steps.append(CloseStep("memory", False, tuple(f"only on this machine: {m.name}" for m in lone) or ("nothing only on this machine",)))
    steps.append(machine_step(repo))
    if not fast:
        steps.append(delegates_step(repo))
    session = os.environ.get("CLAUDE_CODE_SESSION_ID") or None
    if not fast:
        steps.append(CloseStep("handed to the owner", False,
                               (handoff_line(handoffs(repo, session=session)) if session else "no session named by the host",)))
    if session and not fast:
        asked = questions_asked(transcript_dirs(repo), session)
        steps.append(CloseStep("questions", False, (
            f"{asked['questions']} questions in {asked['calls']} messages to the owner, {asked['refused']} refused by the "
            "question rules; a measure, never a target: each one a reversible decision could have spared goes in the "
            "entry's *What went wrong*" if asked["calls"] else "none asked",)))
    if rev:
        steps.append(CloseStep("notes disagreed with", False, tuple(note_disagreements(repo, rev)) or ("none",)))
    if not fast:
        steps.append(CloseStep("the forge", False, (main_protection(repo),)))
    steps.append(guard_failures_step(repo))
    steps.append(lanes_step(repo, base, lanes_plan(repo)))
    if rev and not fast:
        red = red_check(repo, rev)
        steps.append(CloseStep("red-check", bool(red.failed), tuple(red.lines())))
    else:
        steps.append(CloseStep("red-check", False, ("no base given",)))
    return steps


# --- skills, and the bookkeeping a close runs -------------------------------------------------------
# The method's procedures ship as skills: a base in `method/skills/<name>/SKILL.md`, installed into the
# carrier's assistant folder merged with the carrier's own `LOCAL.md` beside it. The repository's
# procedure wins (its sections replace the base's), and no release file is edited to get there. Never
# shipped as `.agents/skills/`, which an assistant may load directly, past the carrier's override.

SKILLS = "method/skills"
SKILLS_INTO = ".claude/skills"
SKILL_BANNER = ("Installed by bundle.py install-skills from the bundle's base and the LOCAL.md beside it; "
                "edit LOCAL.md, never this file")


def _sections(body: str) -> tuple[str, list[tuple[str, str]]]:
    """(preamble, [(heading line, text after it)]): a body cut at its level-2 headings outside fences."""
    lines = body.split("\n")
    prose = _prose(lines)
    cuts = [i for i, line in enumerate(lines) if prose[i] and line.startswith("## ")]
    preamble = "\n".join(lines[: cuts[0]] if cuts else lines)
    parts = [(lines[i].rstrip(), "\n".join(lines[i + 1: end])) for i, end in zip(cuts, [*cuts[1:], len(lines)])]
    return preamble, parts


def merge_skill(base: str, local: str | None, comment: str | None = None) -> str:
    """A base skill with a carrier's `LOCAL.md` applied, frontmatter included; `comment` heads the frontmatter.

    The local frontmatter wins key by key; its preamble follows the base's; a local section replaces the
    base section with the same heading, an empty one drops it, and a new one is appended in its order.
    """
    meta, body = read_frontmatter(base, "the base skill")
    local_meta, local_body = read_frontmatter(local, "LOCAL.md") if local and local.startswith("---\n") else ({}, local or "")
    if "name" in local_meta and local_meta["name"] != meta.get("name"):
        raise RefusedError(f"LOCAL.md names the skill {local_meta['name']!r}; the base is {meta.get('name')!r}")
    preamble, parts = _sections(body)
    local_preamble, local_parts = _sections(local_body)
    replaced, ours = dict(local_parts), dict(parts)
    out = "\n" + preamble.strip("\n") + "\n"
    if local_preamble.strip():
        out += "\n" + local_preamble.strip("\n") + "\n"
    for heading, text in [*parts, *[p for p in local_parts if p[0] not in ours]]:
        text = replaced.get(heading, text)
        if text.strip():
            out += "\n" + heading + "\n\n" + text.strip("\n") + "\n"
    return dump_frontmatter({**meta, **local_meta}, comment=comment, plain=True) + out


def base_skills(tree: Path) -> dict[str, str]:
    """{name: base text} for every skill the bundle ships (a frontmatter comment, such as the release banner, is
    not part of what is merged)."""
    return {p.parent.name: p.read_text(encoding="utf-8") for p in sorted((tree / SKILLS).glob("*/SKILL.md"))}


ORIGINAL_SKILLS = "sources/bundle/" + SKILLS


def _base_of(repo: Path, name: str, base: str) -> str:
    """The text a skill is installed from: the original where the repository holds one, else the release.

    Only the home holds originals. A skill's original carries the full description, worked on there and
    kept there, while the release ships the short `release_description` the carriers load every turn; so
    the home installs its own skills from the original and reads the full one.
    """
    original = repo / ORIGINAL_SKILLS / name / "SKILL.md"
    if not original.is_file():
        return base
    text = original.read_text(encoding="utf-8")
    return "\n".join(l for l in text.split("\n") if not l.startswith("release_description:"))


def _render_skill(repo: Path, name: str, base: str, into: str) -> str:
    local = repo / into / name / "LOCAL.md"
    return merge_skill(_base_of(repo, name, base), local.read_text(encoding="utf-8") if local.is_file() else None,
                       SKILL_BANNER)


def _installed(text: str) -> bool:
    return text.startswith("---\n# " + SKILL_BANNER)


# The banner of an installed skill ends with the hash of what was written, so a later install tells a file it
# wrote from one edited by hand under that banner. The old base the file was made from is gone after an update,
# so it cannot be rendered again to compare; the hash needs nothing but the file. A banner without one (written
# before 0.0.37) cannot be told apart and is refreshed as before.
SKILL_HASH = re.compile(r"; sha256 ([0-9a-f]{16})$", re.M)


def _skill_digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def _sealed(text: str) -> str:
    """A rendered skill with its hash at the end of the banner line."""
    first, banner, rest = text.split("\n", 2)
    return f"{first}\n{banner}; sha256 {_skill_digest(text)}\n{rest}"


def _unsealed(text: str) -> tuple[str, str | None]:
    """(the text without the hash in its banner, the hash or None)."""
    lines = text.split("\n", 2)
    if len(lines) < 3 or not (m := SKILL_HASH.search(lines[1])):
        return text, None
    return f"{lines[0]}\n{lines[1][: m.start()]}\n{lines[2]}", m.group(1)


def _hand_edited(text: str) -> bool:
    """An installed skill whose content is not what its banner's hash says was written."""
    body, digest = _unsealed(text)
    return digest is not None and digest != _skill_digest(body)


def declined_skills(tree: Path) -> set[str]:
    """The skills a bundle's `carrier.toml` `declined` refuses: `{"*"}` for all, else the names.

    An entry begins, case-folded, with `skill <name>` or `skill:<name>` (the name may be backtick-quoted and ends
    at whitespace, a colon, a comma, a backtick or the end), or with `skills` and then a space, a colon or the end.
    What follows is the reason and is ignored. An entry that is not a string is skipped.
    """
    out: set[str] = set()
    for entry in (read_carrier(tree) or {}).get("declined", []):
        if not isinstance(entry, str):
            continue
        text = entry.strip().casefold()
        if (m := re.match(r"skills(?:[\s:]|$)", text)):
            out.add("*")
        elif (m := re.match(r"skill(?:\s+|:\s*)`?([^\s:,`]+)", text)):
            out.add(m.group(1))
    return out


# A `declined` entry declines now, whatever its reason says: `skills: pending a decision` stopped every skill's
# install in one carrier while it meant "not decided yet" (`d-5ed7e8-46d08d`, from `p-99ebd75c8d`). The format gains
# no `pending` field; a reason that reads as one is warned instead, in English and in Spanish.
_PENDING_REASON = re.compile(r"\b(?:pending|deferred|defer|undecided|not (?:yet )?decided|to be decided|tbd|later|"
                             r"pendientes?|por decidir|sin decidir|diferid[oa]s?|postergad[oa]s?)\b|m[aá]s adelante",
                             re.IGNORECASE)


def declined_pending_warnings(tree: Path) -> list[str]:
    """`declined` entries of the carrier file whose reason reads as pending, deferred or undecided."""
    out = []
    for entry in (read_carrier(tree) or {}).get("declined", []):
        if isinstance(entry, str) and _PENDING_REASON.search(entry):
            whole = " (`skills` declines every skill)" if re.match(r"skills(?:[\s:]|$)", entry.strip().casefold()) else ""
            out.append(f"{CARRIER_FILE}: declined \"{entry}\" reads as not decided yet, but a declined entry declines "
                       f"now{whole}: remove it until the owner decides, or say why it is declined")
    return out


def _is_declined(name: str, declined: set[str]) -> bool:
    return "*" in declined or name.casefold() in declined


def install_skills(repo: Path, tree: Path, names: list[str] | None = None, *, force: bool = False,
                   into: str = SKILLS_INTO) -> list[str]:
    """Writes each named base skill (all of them by default) merged with its `LOCAL.md`; returns the paths.

    A `SKILL.md` the repository wrote itself, or one installed and then edited by hand (its banner's hash no
    longer matches), is refused unless `force`: its rules belong in `LOCAL.md` first.
    A skill its `carrier.toml` declines is skipped, and one already installed is left where it is.
    """
    declined = declined_skills(tree)
    bases = base_skills(tree)
    unknown = [n for n in names or [] if n not in bases]
    if unknown:
        raise RefusedError(f"no base skill named {', '.join(unknown)} in {tree / SKILLS} (it has: {', '.join(bases) or 'none'})")
    written = []
    for name in names or list(bases):
        if _is_declined(name, declined):
            continue
        target = repo / into / name / "SKILL.md"
        current = target.read_text(encoding="utf-8") if target.is_file() else None
        if current is not None and not _installed(current) and not force:
            raise RefusedError(f"{target}: a skill this repository wrote; move what it says into LOCAL.md beside it, "
                               "then install with --force")
        if current is not None and _hand_edited(current) and not force:
            raise RefusedError(f"{target}: installed, then edited by hand (its banner's hash no longer matches); "
                               "move the edit into LOCAL.md beside it, or install with --force to drop it")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(_sealed(_render_skill(repo, name, bases[name], into)), encoding="utf-8")
        written.append(target.relative_to(repo).as_posix())
    return written


def declined_installed_skills(repo: Path, tree: Path, into: str = SKILLS_INTO) -> list[str]:
    """Skills installed by `install-skills` though `carrier.toml` declines them; never removed, only reported."""
    declined = declined_skills(tree)
    return [p.parent.name for p in sorted((repo / into).glob("*/SKILL.md"))
            if _is_declined(p.parent.name, declined) and _installed(p.read_text(encoding="utf-8"))]


def installed_skill_problems(repo: Path, tree: Path, into: str = SKILLS_INTO) -> list[str]:
    """Every installed skill that is not what its base and `LOCAL.md` produce now; the repository's own are skipped."""
    bases = base_skills(tree)
    declined = declined_skills(tree)
    problems = []
    for path in sorted((repo / into).glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8")
        if not _installed(text) or _is_declined(path.parent.name, declined):
            continue
        rel, name = path.relative_to(repo).as_posix(), path.parent.name
        if name not in bases:
            problems.append(f"{rel}: installed from a base the bundle no longer ships; remove it, or keep it as the repository's own")
        elif _unsealed(text)[0] != _render_skill(repo, name, bases[name], into) or _hand_edited(text):
            problems.append(f"{rel}: not what its base and LOCAL.md produce (edited, or behind them); "
                            "run `bundle.py install-skills`, and move any hand edit into LOCAL.md")
    return problems


# --- the other assistants' surfaces, generated from what Claude Code reads ------------------------------
# Cursor and Copilot read `AGENTS.md`, and Claude Code's skill and subagent folders for compatibility
# (`prompt-context.md`, *What each surface can actually do*). What has no common place is generated here:
# per-area rules (one glob in three spellings), a subagent's tool limit, and Copilot's pointer to `AGENTS.md`.
# The source is always the file Claude Code reads; each copy names it, and `verify` fails a stale or edited
# copy when the carrier lists the assistant in `surfaces`. Experimental from 0.0.30.

SURFACE_KINDS = ("cursor", "copilot")
SURFACE_MARK = re.compile(r"Generated by bundle\.py surfaces from (.+?); edit that file, never this one")
RULES_FROM, AGENTS_FROM = ".claude/rules", ".claude/agents"
COPILOT_POINTER = ".github/copilot-instructions.md"
COPILOT_TOOLS = {"Read": "read", "Grep": "search", "Glob": "search", "Bash": "execute", "Edit": "edit", "Write": "edit",
                 "MultiEdit": "edit", "NotebookEdit": "edit", "WebFetch": "web", "WebSearch": "web", "Agent": "agent",
                 "Task": "agent"}
WRITING_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}


def _surface_mark(source: str) -> str:
    return f"Generated by bundle.py surfaces from {source}; edit that file, never this one"


def _generated_from(text: str) -> str | None:
    """The source a generated copy names, or None for a file written by hand: only the mark's exact line where
    this command writes it counts (the frontmatter's first comment, or an HTML comment heading the file), so a
    file that merely quotes the mark is never taken for a copy, and never removed."""
    lines = text.split("\n", 2)
    if len(lines) > 1 and lines[0] == "---" and (m := SURFACE_MARK.fullmatch(lines[1][2:])) and lines[1].startswith("# "):
        return m.group(1)
    m = re.fullmatch(r"<!-- (.+) -->", lines[0])
    return (n.group(1) if m and (n := SURFACE_MARK.fullmatch(m.group(1))) else None)


def _rule_description(meta: dict, body: str, stem: str) -> str:
    heading = next((line[2:].strip() for line in body.split("\n") if line.startswith("# ")), None)
    return str(meta.get("description") or heading or stem.replace("-", " "))


def _tool_names(tools: object) -> list[str]:
    names = tools if isinstance(tools, list) else str(tools or "").split(",")
    return [str(n).strip() for n in names if str(n).strip()]


def _surface_build(repo: Path, kinds: list[str]) -> tuple[dict[str, str], dict[str, str]]:
    """({path: text} of every copy, {source: why it could not be read}) — a source that does not parse is a
    problem to fix, and its copies stay as they are."""
    out: dict[str, str] = {}
    broken: dict[str, str] = {}

    def read(path: Path) -> tuple[str, dict, str] | None:
        source = path.relative_to(repo).as_posix()
        try:
            meta, body = read_frontmatter(path.read_text(encoding="utf-8"), source)
        except (FrontmatterError, UnicodeDecodeError) as error:
            broken[source] = str(error)
            return None
        return source, meta, body

    for path in sorted((repo / RULES_FROM).rglob("*.md")):
        if (got := read(path)) is None:
            continue
        source, meta, body = got
        stem = path.relative_to(repo / RULES_FROM).with_suffix("").as_posix()
        paths = meta.get("paths")
        globs = [paths] if isinstance(paths, str) else [str(p) for p in paths or []]
        description = _yaml_str(_rule_description(meta, body, path.stem))
        if "cursor" in kinds:  # globs unquoted, as Cursor's documentation and its users write them
            globs_line = f"globs: {', '.join(globs)}\n" if globs else ""
            out[f".cursor/rules/{stem}.mdc"] = (f"---\n# {_surface_mark(source)}\ndescription: {description}\n"
                                                f"{globs_line}alwaysApply: {'false' if globs else 'true'}\n---\n{body}")
        if "copilot" in kinds:
            out[f".github/instructions/{stem}.instructions.md"] = (
                f"---\n# {_surface_mark(source)}\ndescription: {description}\n"
                f"applyTo: {_yaml_str(', '.join(globs) or '**')}\n---\n{body}")
    for path in sorted((repo / AGENTS_FROM).glob("*.md")):
        if (got := read(path)) is None:
            continue
        source, meta, body = got
        name, tools = str(meta.get("name") or path.stem), _tool_names(meta.get("tools"))
        head = f"---\n# {_surface_mark(source)}\nname: {_yaml_str(name)}\ndescription: {_yaml_str(str(meta.get('description', '')))}\n"
        if "cursor" in kinds:  # Cursor limits a subagent only by `readonly`; a reader of the repository gets it
            readonly = bool(tools) and not WRITING_TOOLS & set(tools)
            out[f".cursor/agents/{path.stem}.md"] = f"{head}model: inherit\nreadonly: {'true' if readonly else 'false'}\n---\n{body}"
        if "copilot" in kinds:
            aliases = list(dict.fromkeys(COPILOT_TOOLS[t] for t in tools if t in COPILOT_TOOLS))
            tools_line = f"tools: {_yaml_flow(aliases)}\n" if tools else ""
            out[f".github/agents/{path.stem}.agent.md"] = f"{head}{tools_line}---\n{body}"
    if "copilot" in kinds and (repo / "AGENTS.md").is_file():
        out[COPILOT_POINTER] = (f"<!-- {_surface_mark('AGENTS.md')} -->\n# Instructions for GitHub Copilot\n\n"
                                "This repository's instructions are in `AGENTS.md`, at its root and nearest to the file you work "
                                "on: read them first. They hold its rules, its commands, its gate and where its knowledge lives.\n")
    return out, broken


def _surface_targets(repo: Path, kinds: list[str]) -> list[Path]:
    """Every file in the folders the named assistants read that this command could have written."""
    globs = {"cursor": [".cursor/rules/**/*.mdc", ".cursor/agents/*.md"],
             "copilot": [".github/instructions/**/*.instructions.md", ".github/agents/*.agent.md", COPILOT_POINTER]}
    return sorted({p for kind in kinds for g in globs.get(kind, []) for p in repo.glob(g) if p.is_file() and not p.is_symlink()})


def hand_written_surfaces(repo: Path, kinds: list[str]) -> list[str]:
    """The files in those folders that this command did not write: the repository's own, never touched."""
    return [p.relative_to(repo).as_posix() for p in _surface_targets(repo, kinds)
            if _generated_from(p.read_text(encoding="utf-8", errors="replace")) is None]


def surface_problems(repo: Path, kinds: list[str]) -> list[str]:
    """Each copy that is missing, stale or edited by hand, and each whose source is gone."""
    expected, broken = _surface_build(repo, kinds)
    problems = [f"{source}: does not parse ({why}); its copies are kept until it does" for source, why in broken.items()]
    own = set(hand_written_surfaces(repo, kinds))
    for rel, text in expected.items():
        path = repo / rel
        if rel in own:
            if rel != COPILOT_POINTER:  # the pointer is only offered; a hand-written one stands
                problems.append(f"{rel}: written by hand where a copy of {_generated_from(text)} belongs; compare the two, "
                                "keep what the source lacks there, then `bundle.py surfaces --write --force`")
        elif not path.is_file():
            problems.append(f"{rel}: missing; run `bundle.py surfaces --write`")
        elif path.is_symlink():
            problems.append(f"{rel}: a link where a generated copy belongs; replace it with a file")
        elif path.read_text(encoding="utf-8", errors="replace") != text:
            problems.append(f"{rel}: not what {_generated_from(text)} produces (edited, or behind it); edit the source, "
                            "then `bundle.py surfaces --write`")
    for path in _surface_targets(repo, kinds):
        rel = path.relative_to(repo).as_posix()
        source = _generated_from(path.read_text(encoding="utf-8", errors="replace"))
        if source and rel not in expected and source not in broken:
            problems.append(f"{rel}: generated from {source}, whose source is gone; `bundle.py surfaces --write` removes it")
    return problems


def write_surfaces(repo: Path, kinds: list[str], *, force: bool = False) -> tuple[list[str], list[str]]:
    """Writes every copy the named assistants get, and removes the generated ones whose source is gone.

    A file the repository wrote at a copy's path is refused unless `force`; its rules belong in the source
    first. Copilot's pointer is the exception: a hand-written one is left as it is.
    """
    expected, broken = _surface_build(repo, kinds)
    if broken:
        raise RefusedError("these sources do not parse, so nothing is written: "
                           + "; ".join(f"{s} ({why})" for s, why in broken.items()))
    root = repo.resolve()
    links = sorted(rel for rel in expected if (repo / rel).is_symlink()
                   or not (repo / rel).parent.resolve().is_relative_to(root))
    if links:
        raise RefusedError("a link where a generated copy belongs, never written through: " + ", ".join(links))
    own = set(hand_written_surfaces(repo, kinds))
    clash = sorted(rel for rel in expected if rel in own and rel != COPILOT_POINTER)
    if clash and not force:
        raise RefusedError("written by hand where a generated copy belongs: " + ", ".join(clash)
                           + "; move what they hold into their sources, then run with --force")
    written = []
    for rel, text in expected.items():
        path = repo / rel
        if rel == COPILOT_POINTER and rel in own:
            continue
        if not path.is_file() or path.read_text(encoding="utf-8", errors="replace") != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written.append(rel)
    removed = []
    for path in _surface_targets(repo, kinds):
        rel = path.relative_to(repo).as_posix()
        if rel not in expected and _generated_from(path.read_text(encoding="utf-8", errors="replace")):
            path.unlink()
            removed.append(rel)
    return written, removed


def carrier_surface_problems(repo: Path, kinds: object) -> list[str]:
    """`surfaces` in carrier.toml: known assistants only, each one's copies current."""
    if kinds is None:
        return []
    if not isinstance(kinds, list):
        return [f"{CARRIER_FILE}: `surfaces` must be a list of assistants ({', '.join(SURFACE_KINDS)})"]
    unknown = [k for k in kinds if k not in SURFACE_KINDS]
    return [f"{CARRIER_FILE}: `surfaces` names `{k}`; known: {', '.join(SURFACE_KINDS)}" for k in unknown] \
        + surface_problems(repo, [k for k in kinds if k in SURFACE_KINDS])


ENTRY_HEADING = re.compile(r"^(#{2,3}) \d{4}-\d{2}-\d{2}\b")  # a log may keep its entries at level two or three
FORMAT_HEADING = re.compile(r"^#{2,6} .*\bformat\b", re.IGNORECASE)
CHANGELOG_ARTIFACT = "5. The session log — `.claude/logs/agent-changelog.md` by default"  # its heading, exactly


def _first_fence(text: str) -> str | None:
    lines = text.split("\n")
    prose = _prose(lines)
    start = next((i for i, line in enumerate(lines) if not prose[i]), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if prose[i]), len(lines))
    return "\n".join(lines[start + 1: end - 1]) + "\n"


def entry_template_text(log: str) -> str | None:
    """The entry format a log states for itself: the first fenced block under a heading that names a format,
    or else the first fenced block holding at least two fields, whatever its heading is called (2026-10-07)."""
    lines = log.split("\n")
    prose = _prose(lines)
    at = next((i for i, line in enumerate(lines) if prose[i] and FORMAT_HEADING.match(line)), None)
    if at is not None:
        return _first_fence("\n".join(lines[at + 1:]))
    start = 0
    while (block := _first_fence("\n".join(lines[start:]))) is not None:
        if sum(bool(ENTRY_FIELD.match(line)) for line in block.split("\n")) >= 2:
            return block
        rest = lines[start:]
        fences = [i for i, line in enumerate(rest) if line.startswith("```")]
        if len(fences) < 2:
            return None
        start += fences[1] + 1
    return None


def entry_level(log: str) -> int:
    """The heading level a log's entries use: its newest entry's, else its format's, else two."""
    lines = log.split("\n")
    prose = _prose(lines)
    for i, line in enumerate(lines):
        if prose[i] and (m := ENTRY_HEADING.match(line)):
            return len(m.group(1))
    template = entry_template_text(log) or ""
    heading = next((line for line in template.split("\n") if line.startswith("#")), "")
    return len(heading) - len(heading.lstrip("#")) if heading.startswith(("## ", "### ")) else 2


ENTRY_FIELD = re.compile(r"^(?:\s*[-*]\s+)?\*\*(.+?)\*\*\s*(.*)$")  # bold labels, bulleted or not
FROM_METHOD = "from the method's entry format, which this log's lacks:"


def _field_key(label: str) -> str:
    return re.sub(r"[^\w ]", "", label).strip().casefold()


def _field_keys(label: str) -> set[str]:
    """The keys a label answers to: `A / B` is the alternatives `A` and `B`."""
    return {key for part in re.split(r"\s*/\s*", label) if (key := _field_key(part))}


def entry_format(log: Path, tree: Path = OWN_BUNDLE) -> tuple[str, list[str], list[str]]:
    """The entry format to write with, the labels of the fields the method's adds to the log's own, and those it lacks.

    The log's own format wins, but it was copied from some release, and a newer release may have added a
    field to the method's (`prompt-context.md`, its changelog artifact): taking the log's alone kept every
    such field away from a carrier, silently. So each field of the method's that the log's lacks is
    appended, its description marked as coming from the method, and named in the second value.

    A label written `A / B` answers to either. A log whose labels match fewer than half of the method's fields
    is in another language, or follows another method: appending the method's would put English fields beside
    its own words, so none is appended and the third value names the ones it lacks.
    """
    own = entry_template_text(log.read_text(encoding="utf-8")) if log.is_file() else None
    method = section(tree / "method/prompt-context.md", CHANGELOG_ARTIFACT)
    template = _first_fence(method) if method else None
    if not own:
        if not template:
            raise RefusedError(f"{log}: states no entry format, and the method's changelog template was not found")
        return template, [], []
    if not template:
        return own, [], []
    have: set[str] = set()
    for line in own.split("\n"):
        if m := ENTRY_FIELD.match(line):
            have |= _field_keys(m.group(1))
    added: list[tuple[str, str]] = []
    for line in template.split("\n"):
        if m := ENTRY_FIELD.match(line):
            added.append((m.group(1), m.group(2).strip()))
        elif added and line.strip() and not line.startswith("#"):
            added[-1] = (added[-1][0], (added[-1][1] + " " + line.strip()).strip())
    missing = [(label, text) for label, text in added if not _field_keys(label) & have]
    if len(added) - len(missing) < len(added) / 2:
        return own, [], [label for label, _ in missing]
    added = missing
    lines = [f"**{label}** {FROM_METHOD} {text}".rstrip() for label, text in added]
    return own.rstrip("\n") + "\n" + "".join(line + "\n" for line in lines), [label for label, _ in added], []


def new_entry(title: str, carrier: str, today: str, template: str, level: int = 2) -> str:
    """An entry skeleton: the heading with its minted id at the log's own level, then each field of the template
    with its description in a comment, which the writer replaces; bulleted when the template's fields are."""
    bullet = "- " if any(re.match(r"^\s*[-*]\s+\*\*", line) for line in template.split("\n")) else ""
    fields: list[list[str]] = []
    for line in template.split("\n"):
        if m := ENTRY_FIELD.match(line):
            fields.append([m.group(1), m.group(2).strip()])
        elif fields and line.strip() and not line.startswith("#"):
            fields[-1][1] = (fields[-1][1] + " " + line.strip()).strip()
    heading = f"{'#' * level} {today} · {record_id('s', title, carrier)} — {title}"
    joiner = "\n" if bullet else "\n\n"
    return heading + "\n\n" + joiner.join(f"{bullet}**{label}** <!-- {text} -->" if text else f"{bullet}**{label}**"
                                           for label, text in fields) + "\n"


# The session log out of git, by the carrier's choice (records step a): `log_store = "machine"` in its carrier file
# sends new entries to this machine's store, outside every repository, one folder per carrier id, so parallel
# branches never meet in the log. The log the repository kept stays as read-only history, read beside the store;
# what another machine needs travels in the roadmap's hand-off.
LOG_STORE_FIELD = "log_store"
LOG_STORE_MACHINE = "machine"
LOG_STORE_HEAD = ("# Session log\n\nThis machine's session log for one carrier, kept outside every repository "
                  f"(`{LOG_STORE_FIELD} = \"{LOG_STORE_MACHINE}\"` in its carrier file). Newest entry first.\n")


def machine_log(carrier: str) -> Path:
    """This machine's session log store for one carrier id, in the configuration folder of the moment."""
    return _config_dir() / "logs" / carrier / "session-log.md"


def carrier_logs(repo: Path) -> list[Path]:
    """Every session log a reader reads, the one new entries go to first: this machine's store when the carrier opted
    in (`log_store`), then the repository's own — the `log` its carrier file names, relative to the repository, or
    the default — which is kept as history once the store is used."""
    try:
        own = read_carrier(repo / ".agents") or {}
    except RefusedError:
        own = {}
    named = own.get("log")
    kept = repo / named if isinstance(named, str) and named.strip() else repo / ".claude/logs/agent-changelog.md"
    if own.get(LOG_STORE_FIELD) == LOG_STORE_MACHINE and own.get(CARRIER_FIELD):
        return [machine_log(own[CARRIER_FIELD]), kept]
    return [kept]


def carrier_log(repo: Path) -> Path:
    """Where a carrier's new session entries go (`carrier_logs`, first)."""
    return carrier_logs(repo)[0]


def log_store_offer(carrier: dict) -> list[str]:
    """The activation's line on the session log store: settled when applied or declined, else offered as a change to
    apply or a refusal to record, never skipped (the owner's rule: the activation attempts every change)."""
    if carrier.get(LOG_STORE_FIELD) == LOG_STORE_MACHINE:
        return [f"  . {LOG_STORE_FIELD}: applied; new session entries go to this machine's store"]
    if any(str(d).startswith(LOG_STORE_FIELD) for d in _as_list(carrier.get("declined"))):
        return [f"  . {LOG_STORE_FIELD}: declined in {CARRIER_FILE}; left as it is"]
    return [f"  ? {LOG_STORE_FIELD}: the session log can leave git for this machine's store: apply it with "
            f"`{LOG_STORE_FIELD} = \"{LOG_STORE_MACHINE}\"` in .agents/{CARRIER_FILE} (the old log stays, read as history), "
            f"or record the refusal in `declined` as `{LOG_STORE_FIELD}: <reason>`"]


def insert_entry(log: str, entry: str) -> str:
    """The log with `entry` above its newest entry; with none yet, above its format; else at its end."""
    lines = log.split("\n")
    prose = _prose(lines)
    at = next((i for i, line in enumerate(lines) if prose[i] and ENTRY_HEADING.match(line)), None)
    if at is None:
        at = next((i for i, line in enumerate(lines) if prose[i] and FORMAT_HEADING.match(line)), None)
    if at is None:
        return log.rstrip("\n") + "\n\n" + entry
    return "\n".join(lines[:at]) + "\n" + entry + "\n" + "\n".join(lines[at:])


@dataclass(frozen=True)
class Mention:
    file: str
    line: int
    where: str


def _mention_text(line: str) -> str:
    """A line as a copy of it reads: case, spacing and a list or quote marker set aside."""
    return " ".join(re.sub(r"^\s*(?:[-*+>]|\d+[.)])\s+", "", line).casefold().split())


def count_report(symptom: str, files: list[Path]) -> tuple[list[Mention], list[Mention]]:
    """(counted, repeats): every entry that mentions a symptom, and those of them whose every mentioning line
    repeats, word for word, a line of an earlier entry.

    Case-insensitive; once per entry of a log (a level-2 heading), once per line of a file with no entries.
    A repeat is counted, never subtracted: it may be one event copied into a later entry (a summary, a
    carried-over item) or the same friction recorded again in the same words, and only a reader can tell.
    What is counted is entries that mention the symptom, not incidents.

    The match is on word boundaries (0.0.32, p-5ed6279a27): a short symptom matched inside longer words and
    a close read a count whose hits were almost all one unrelated word. A symptom whose own edges are not
    word characters (a path, a flag, a punctuated phrase) is matched as written."""
    needle = symptom.lower()
    edge = (r"\b" if needle[:1].isalnum() or needle[:1] == "_" else "",
            r"\b" if needle[-1:].isalnum() or needle[-1:] == "_" else "")
    pattern = re.compile(edge[0] + re.escape(needle) + edge[1])
    entries: list[tuple[Mention, list[str]]] = []
    for path in files:
        lines = path.read_text(encoding="utf-8").split("\n")
        heading, at = None, {}
        for number, line in enumerate(lines, 1):
            if line.startswith("## "):
                heading = line[3:].strip()
            if pattern.search(line.lower()):
                where = heading or f"line {number}"
                if where not in at:
                    at[where] = len(entries)
                    entries.append((Mention(str(path), number, where), []))
                entries[at[where]][1].append(_mention_text(line))
    repeats, seen = [], set()
    for mention, texts in entries:
        if all(t in seen for t in texts):
            repeats.append(mention)
        seen.update(texts)
    return [mention for mention, _ in entries], repeats


@dataclass(frozen=True)
class Memory:
    """One local memory: where the repository holds its rule (`found_in`), and where it holds only a code
    span the memory names (`partly`, with the spans in `matched`). `searched` is false when the memory
    gives neither enough words of a rule nor a code span to look for."""

    name: str
    description: str
    found_in: list[str]
    searched: bool
    partly: list[str]
    matched: list[str]


# Words too common to tell one rule from another; with every word under four letters, never matched.
COMMON_WORDS = frozenset("""
about above after again against also always another anything because been before being below between both
cannot could does doing done down each either else even ever every first from have having here into just
keep kept last less like made make many more most much must never next none only other over same should
since some still such than that their them then there these they thing this those through under until upon
very want were what when where whether which while will with within without would your yours
""".split())
MEMORY_HELD = 0.6  # the share of a rule's words one passage must hold for the repository to hold the rule
# Below this, words cannot tell a rule from a coincidence: a short rule ("run the lint and test gate before
# any commit") shares three words with any file that names the scripts, so a passage must hold four.
MEMORY_MIN_WORDS = 4
# Files that are not prose: a manifest, a lockfile or a configuration names scripts and keys, never states a
# rule, so a rule's words are not matched in them (a code span the memory names still is).
NON_PROSE_SUFFIXES = frozenset({".json", ".jsonc", ".lock", ".toml", ".yaml", ".yml", ".ini", ".cfg", ".sum"})


def _stems(text: str) -> set[str]:
    """The distinctive words of a text, cut to a crude stem so `trailers` meets `trailer`."""
    words = (w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'-]*[A-Za-z]", text))
    return {(w[:-1] if w.endswith("s") and not w.endswith("ss") else w)[:6]
            for w in words if len(w) >= 4 and w not in COMMON_WORDS}


def _passages(text: str) -> list[set[str]]:
    """A document's passages, as stems: paragraphs, with each heading, list item and table row its own."""
    passages: list[list[str]] = []
    for line in text.split("\n"):
        if not line.strip():
            passages.append([])
        elif re.match(r"^\s*(?:#|[-*+]\s|\d+[.)]\s|\|)", line) or not passages:
            passages.append([line])
        else:
            passages[-1].append(line)
    return [s for p in passages if p and (s := _stems(" ".join(p)))]


def _memory_rule(description: str, body: str) -> set[str]:
    """What a memory claims, as stems: its description and its body's first paragraph, code spans left out
    (a command or a name the rule mentions is not the rule)."""
    first = next((p for p in re.split(r"\n\s*\n", body.strip()) if p.strip()), "")
    return _stems(re.sub(r"`[^`\n]*`", " ", description + "\n" + first))


def memory_dir(repo: Path, home: Path | None = None) -> Path:
    """The assistant's local memory for a repository: its path with every other character a dash.

    From a linked git worktree it is the main repository's path, where the assistant keeps that repository's
    memory: the worktree's own folder is empty. Outside git, or in the main checkout, the path given."""
    return (home or Path.home()) / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", _main_checkout(repo).as_posix()) / "memory"


def _main_checkout(repo: Path) -> Path:
    """The main repository a linked worktree belongs to (`git rev-parse --git-common-dir`); else `repo`."""
    try:
        result = subprocess.run(["git", "-C", str(repo), "rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir"],
                                capture_output=True, text=True, check=False)
    except OSError:  # no git on this machine: the path given is the only one known
        return repo
    dirs = result.stdout.split("\n")
    if result.returncode != 0 or len(dirs) < 2 or dirs[0] == dirs[1] or Path(dirs[1]).name != ".git":
        return repo
    return Path(dirs[1]).parent


def memory_report(memory: Path, repo: Path) -> list[Memory]:
    """Each local memory, and the tracked files of the repository that hold its rule.

    A file holds the rule when one of its passages holds most of the rule's words (`MEMORY_HELD`), and at
    least `MEMORY_MIN_WORDS` of them; a manifest, lockfile or configuration (`NON_PROSE_SUFFIXES`) never
    does. A file
    that shares only a code span the memory names (a command, a script) holds it partly, and the span is
    reported, because a rule that merely mentions the gate is not recorded wherever the gate is. None
    found means it lives only on this machine: another machine, or another assistant, never sees it. A
    memory with too few words and no code span is not searched (`searched` false): only a reader can
    place it. The bundle is not searched either: what it says is the method's, not what this repository
    recorded.
    """
    tracked = [repo / rel for rel in git(repo, "ls-files").split("\n") if rel and not rel.startswith(".agents/")]
    texts, passages = {}, {}
    for path in tracked:
        try:
            rel = path.relative_to(repo).as_posix()
            texts[rel] = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        passages[rel] = [] if path.suffix.lower() in NON_PROSE_SUFFIXES else _passages(texts[rel])
    found = []
    for path in sorted(memory.glob("*.md")):
        if path.name == "MEMORY.md":
            continue
        # Read loosely: the assistant writes this frontmatter, nested keys included, not the bundle.
        front, body = split_frontmatter(path.read_text(encoding="utf-8"))
        meta = {k: v.replace('\\"', '"') for k, v in
                re.findall(r"^(name|description):[ \t]*\"?(.*?)\"?[ \t]*$", front or "", re.MULTILINE)}
        spans = {s.strip() for s in re.findall(r"`([^`\n]{4,})`", body)}
        rule = _memory_rule(meta.get("description", ""), body)
        if len(rule) < MEMORY_MIN_WORDS:
            rule = set()
        need = max(MEMORY_MIN_WORDS, math.ceil(MEMORY_HELD * len(rule)))
        held = sorted(rel for rel in texts if rule and any(len(rule & p) >= need for p in passages[rel]))
        partly = [] if held else sorted(rel for rel, content in texts.items() if any(s in content for s in spans))
        matched = sorted(s for s in spans if any(s in texts[rel] for rel in partly))
        found.append(Memory(meta.get("name") or path.stem, meta.get("description", ""), held, bool(spans or rule),
                            partly, matched))
    return found


# --- what the human said: the assistant's local session transcripts ------------------------------------
# A harvest reads what was said and never recorded (`prompt-harvest.md`, Phase 1 step 1): the typed turns,
# the messages sent while the assistant worked, and the answers to question tools, whose free text
# overrides the options. Claude Code keeps each session as JSON lines under `~/.claude/projects/<the
# repository's path, every other character a dash>/`. Read here, printed, never written anywhere: a
# transcript carries the logged-in account's identity.

# What the host writes into the human's side of a transcript: reminders, notifications, another agent's
# messages, the editor's context. A part that starts with one of these is not the human's.
TRANSCRIPT_NOISE = ("<system-reminder>", "<task-notification>", "<agent-message", "<local-command", "<ide_", "Caveat:",
                    "Base directory for this skill")
TURN_LIMIT = 4000  # characters of one message shown; a pasted log is not what the harvest reads for


def _encoded(path: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", path.as_posix())


def transcript_dirs(repo: Path, home: Path | None = None) -> list[Path]:
    """The transcript folders of a repository: its own, the assistant's worktrees under it, and every git
    worktree of it, those that exist, in that order."""
    projects = (home / ".claude" if home else Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")) \
        / "projects"
    own = _encoded(repo)
    found = [projects / own, *sorted(projects.glob(own + "--claude-worktrees-*"))]
    try:
        listed = git(repo, "worktree", "list", "--porcelain")
    except (subprocess.CalledProcessError, OSError):
        listed = ""
    found += [projects / _encoded(Path(line[9:])) for line in listed.split("\n") if line.startswith("worktree ")]
    return [p for i, p in enumerate(found) if p.is_dir() and p not in found[:i]]


def delegates(repo: Path, home: Path | None = None, session: str | None = None) -> dict:
    """How many subagents this repository's sessions launched, and the most that ran at once.

    With `session`, the host's id for one session, only that session's are counted: the ceiling binds a
    controller, and summing every session's agents failed one close over another session's nine (found
    2026-12-04). Without it, every session's are counted, and the report says `"scope": "every session"`.

    The ceiling a controller works under is the owner's, and it used to live only in one machine's
    instruction file, where every other machine silently lacks it (`p-f6936c42e5`, admitted 2026-12-01).
    A ceiling nobody can read is a habit, not a limit. The host writes one metadata file and one
    transcript per subagent, with `spawnDepth` and timestamps, so the count is there to be taken.

    Only `spawnDepth` 1 counts: those are the ones the controller itself launched. An agent a subagent
    launched is that subagent's business, and the host caps nesting on its own.

    **It prints nothing it read**: a delegate's description and its prompt stay in the transcript.
    """
    kinds: collections.Counter = collections.Counter()
    spans: list[tuple[str, str]] = []
    for folder in transcript_dirs(repo, home):
        for meta_path in sorted(folder.glob(f"{session or '*'}/subagents/*.meta.json")):
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if meta.get("spawnDepth") != 1:
                continue
            kinds[str(meta.get("agentType") or "?")] += 1
            stamps = []
            lines = meta_path.with_suffix("").with_suffix(".jsonl")
            try:
                for line in lines.read_text(encoding="utf-8").splitlines():
                    try:
                        when = json.loads(line).get("timestamp")
                    except ValueError:
                        continue
                    if when:
                        stamps.append(str(when))
            except OSError:
                pass
            if stamps:
                spans.append((min(stamps), max(stamps)))
    # The most that overlapped: a sweep over starts and ends, ends first so a span that closes as
    # another opens is not counted twice.
    events = sorted([(s, 0) for _, s in spans] + [(s, 1) for s, _ in spans])
    at_once = most = 0
    for _, kind in events:
        at_once += 1 if kind else -1
        most = max(most, at_once)
    return {"launched": sum(kinds.values()), "most_at_once": most, "by_type": dict(kinds),
            "scope": "this session" if session else "every session"}


def delegate_ceiling(repo: Path) -> int:
    """The ceiling `carrier.toml [delegates] at_once` declares, or 0 when none is declared or it does not read."""
    try:
        carrier = read_carrier(repo / ".agents") or {}
    except RefusedError:
        return 0
    # Written `at_once = 3` or, as before 0.0.44, `at_once = "3"`; `read_carrier` refuses any other kind.
    raw = _as_dict(carrier.get("delegates")).get("at_once")
    if isinstance(raw, int) and not isinstance(raw, bool):
        return raw
    return int(raw) if isinstance(raw, str) and raw.strip().isdigit() else 0


def delegate_problems(repo: Path, home: Path | None = None, session: str | None = None) -> list[str]:
    """The sessions' delegates against the ceiling this repository declares, in `carrier.toml`:

        [delegates]
        at_once = 3

    No ceiling declared is no problem reported: this check holds a repository to its own number, and
    never to one the tool invented.
    """
    ceiling = delegate_ceiling(repo)
    if ceiling < 1:
        return []
    report = delegates(repo, home, session)
    if report["most_at_once"] <= ceiling:
        return []
    return [f"{report['most_at_once']} delegates ran at once ({report['scope']}), over the {ceiling} this "
            f"repository declares in carrier.toml [delegates]; {report['launched']} were launched in all"]


def _content_text(content: object) -> str:
    """The text parts of a message that are not the host's (`TRANSCRIPT_NOISE`), joined."""
    parts = [content] if isinstance(content, str) else [
        c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"] if isinstance(content, list) else []
    return "\n".join(p for p in parts if p.strip() and not p.lstrip().startswith(TRANSCRIPT_NOISE))


# Credential shapes `turns` redacts before printing (0.0.34): a harvest copies what it prints into scratch files
# a delegate reads, and once a live token was copied with the assistant's words before a turn. The well-known
# prefixed shapes, a private-key block, a JSON web token, and a `key=value` whose key names a secret. A bare long
# hex run is left alone: commit hashes are the most common one in a transcript.
CREDENTIAL_SHAPES = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)"
    r"|\b(?:sk|pk|rk)-[A-Za-z0-9_-]{20,}"
    r"|\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"
    r"|\bxox[abprs]-[A-Za-z0-9-]{10,}"
    r"|\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"
    r"|\bAIza[0-9A-Za-z_-]{35}"
    r"|\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
    r"|(?i:\b[\w.-]*(?:api[_-]?key|secret|token|passw(?:or)?d|credential)[\w.-]*\s*[:=]\s*)[\"']?[^\s\"',;]{8,}",
    re.DOTALL)


def redact_credentials(text: str) -> str:
    """The text with every credential-shaped run replaced by `[redacted]`."""
    return CREDENTIAL_SHAPES.sub("[redacted]", text)


def _short(text: str, limit: int = TURN_LIMIT) -> str:
    text = redact_credentials(text.strip())
    return text if len(text) <= limit else text[:limit] + f" [... {len(text) - limit} more characters]"


def _answer_lines(result: dict) -> list[str]:
    """A question tool's round: each question with its options, then each answer, free text marked."""
    questions = [q for q in result.get("questions") or [] if isinstance(q, dict)]
    labels = {q.get("question"): {o.get("label") for o in q.get("options") or [] if isinstance(o, dict)} for q in questions}
    lines = [f"    Q: {q.get('question')} [{' | '.join(str(o.get('label')) for o in q.get('options') or [] if isinstance(o, dict))}]"
             for q in questions]
    for question, answer in (result.get("answers") or {}).items():
        chosen = {part.strip() for part in str(answer).split(",")}
        free = not (chosen <= labels.get(question, set()) or str(answer) in labels.get(question, set()))
        lines.append(f"    A: {_short(str(answer))}" + ("  (free text)" if free else ""))
    for question, note in (result.get("annotations") or {}).items():
        if isinstance(note, dict) and note.get("notes"):
            lines.append(f"    note on {str(question)[:80]!r}: {_short(str(note['notes']))}  (free text)")
    return lines


def read_turns(path: Path, since: str = "", context: bool = False) -> list[tuple[str, list[str]]]:
    """What the human said in one transcript, in order, as (timestamp, lines): typed turns, messages sent
    mid-turn, question rounds and the skills invoked. The assistant's own words, tool results, reminders
    and a delegated agent's prompts are left out; with `context`, the assistant's last words before each
    typed turn are kept, shortened."""
    said: list[tuple[str, list[str]]] = []
    last, when = "", ""
    for raw in path.read_text(encoding="utf-8", errors="replace").split("\n"):
        try:
            record = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if not isinstance(record, dict) or record.get("isSidechain"):
            continue
        when = str(record.get("timestamp") or when)
        stamp = when[:16].replace("T", " ")
        message = record.get("message") if isinstance(record.get("message"), dict) else {}
        kind = record.get("type")
        found: list[str] = []
        if kind == "assistant":
            for part in message.get("content") or []:
                if not isinstance(part, dict):
                    continue
                if part.get("type") == "text" and part.get("text", "").strip():
                    last = part["text"].strip()
                if part.get("type") == "tool_use" and part.get("name") == "Skill":
                    found.append(f"- {stamp} skill: {(part.get('input') or {}).get('skill')}")
        elif kind == "user" and not record.get("isMeta") and not _is_summary(record) and not (
                isinstance(record.get("origin"), dict) and record["origin"].get("kind", "human") != "human"):
            result = record.get("toolUseResult")
            if isinstance(result, dict) and "answers" in result:
                found = [f"- {stamp} questions:", *_answer_lines(result)]
            elif isinstance(result, str) and "doesn't want to proceed" in result:
                reason = result.partition("the user said:")[2].strip()
                found.append(f"- {stamp} rejected a tool call" + (f": {_short(reason)}" if reason else ""))
            elif result is None:
                text = _content_text(message.get("content")).strip()
                command = re.search(r"<command-name>(.*?)</command-name>", text)
                if command:
                    args = re.search(r"<command-args>(.*?)</command-args>", text, re.DOTALL)
                    found.append(f"- {stamp} command: {command.group(1)}" + (f" {_short(args.group(1))}" if args and args.group(1).strip() else ""))
                elif text.startswith("[Request interrupted"):
                    found.append(f"- {stamp} interrupted the assistant")
                elif text.startswith("<bash-input>"):
                    # a `!` command the human ran (0.0.34): the command is theirs, and its output, which the next
                    # record carries, is the machine's and may name a remote or a path, so it is not shown
                    shell = re.search(r"<bash-input>(.*?)</bash-input>", text, re.DOTALL)
                    found.append(f"- {stamp} ran in the shell: {_short(shell.group(1) if shell else text)}")
                elif text.startswith(("<bash-stdout>", "<bash-stderr>")):
                    pass
                elif text and not text.startswith(TRANSCRIPT_NOISE):
                    if context and last:
                        found.append(f"  (after the assistant said: {_short(last, 300)!r})")
                    found.append(f"- {stamp} human: {_short(text)}")
        elif kind == "attachment":
            attachment = record.get("attachment") or {}
            if isinstance(attachment, dict) and attachment.get("type") == "queued_command" \
                    and attachment.get("commandMode") in (None, "prompt"):
                text = _content_text(attachment.get("prompt")).strip()
                if text and not text.startswith(TRANSCRIPT_NOISE):
                    found.append(f"- {stamp} human, mid-turn: {_short(text)}")
        if found and (not since or when[:10] >= since):
            said.append((when, found))
    return said


def turns_report(dirs: list[Path], since: str = "", context: bool = False, labels: dict[Path, str] | None = None) -> list[str]:
    """Every session of the given transcript folders with something the human said, the oldest first,
    each under a heading with its first timestamp, its short id and its folder."""
    sessions = []
    for folder in dirs:
        for path in folder.glob("*.jsonl"):
            said = read_turns(path, since, context)
            if said:
                sessions.append((said[0][0], path.stem[:8], (labels or {}).get(folder, folder.name), said))
    lines = []
    for first, sid, where, said in sorted(sessions, key=lambda s: (s[0], s[1])):
        lines += ["", f"## {first[:16].replace('T', ' ')} · session {sid} ({where})", ""]
        lines += [line for _, found in said for line in found]
    return lines


# Every refusal the tool raises on purpose. Caught in `main`, printed as one line, exit 2: a refusal
# is an answer, not a crash.
REFUSALS = (NotACarrierError, OutsideWorkspaceError, DirtyTreeError, UndeclaredScopeError, RefusedError, FrontmatterError)


# --- consented local usage data -------------------------------------------------------------------------
# Everything stays on this machine, outside every repository, and serves to improve how the user works with
# the tool. The bundle's checks read none of it; they only refuse a usage file found in a repository.

USAGE_CATEGORIES = {
    "agent_costs": "estimate against actual cost of delegated work",
    "frictions": "counts of gate failures, repeated or skipped steps",
    "preferences": "paraphrased ways you work, kept between sessions",
    "ablation": "preferences on or off per session, to test whether they help",
}
USAGE_LEVELS = {"none": (), "counts": ("agent_costs", "frictions"), "full": tuple(USAGE_CATEGORIES)}
USAGE_ACTIONS = ("show", "set", "add", "use", "forget", "brief", "summary", "report", "measure", "needs-consent")
USAGE_RETENTION, USAGE_SOON, USAGE_BRIEF_BYTES, USAGE_MIN_SESSIONS, USAGE_TEXT_MAX = 90, 7, 2048, 20, 300
USAGE_TOKEN_RISE = 1 + 10 / 100
USAGE_RULES = {"tok": r"[\w.:+-]{1,60}", "num": r"\d+(?:\.\d+)?", "int": r"\d+", "text": rf"[^\n]{{3,{USAGE_TEXT_MAX}}}",
               "steps": r"[\w.:+-]{1,60}(?:,[\w.:+-]{1,60})*", "source": "stated|inferred", "arm": "on|off"}
USAGE_FIELDS = {
    "agent_costs": "kind:tok! model:tok! est_min:num est_ktok:num act_s:num! act_ktok:num! act_tools:int!",
    "frictions": "session:tok! gate_fail:int review_more:int step_repeated:int step_skipped:int steps:steps",
    "preferences": "text:text! why:text! source:source!",
    "ablation": "arm:arm! repeats:int! corrections:int! ktok:num! prefs:int",
}


def _usage_spec(category):
    return {name: kind for name, _, kind in (field.partition(":") for field in USAGE_FIELDS[category].split())}


def _usage_counts():
    return [name for name, kind in _usage_spec("frictions").items() if kind == "int"]


def usage_fields(category):
    kinds = {"tok": "word", "num": "number", "int": "count", "text": "text", "steps": "comma list", "source": "stated|inferred", "arm": "on|off"}
    units = (("_s", ", seconds"), ("_min", ", minutes"), ("ktok", ", thousands of tokens"))
    return [f"{name}: {kinds[kind.rstrip('!')]}{next((u for end, u in units if name.endswith(end)), '')}, {'required' if kind[-1] == '!' else 'optional'}"
            for name, kind in _usage_spec(_usage_category(category)).items()]


def _usage_category(name):
    if name not in USAGE_CATEGORIES:
        raise RefusedError(f"usage: category is one of {', '.join(USAGE_CATEGORIES)}")
    return name


def usage_consent_path():
    return default_terms_path().with_name("consent.toml")


def usage_state_dir(repo):
    """Where a carrier's usage data lives: the user's state folder, never a repository. An `XDG_STATE_HOME` the
    user set is honoured on every platform but Windows, which has its own variable (0.0.35: macOS ignored it)."""
    name = str(((read_carrier(repo / ".agents") if (repo / ".agents").is_dir() else None) or {}).get(CARRIER_FIELD, ""))
    home = Path.home()
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA") or home / "AppData/Local")
    elif os.environ.get("XDG_STATE_HOME") and Path(os.environ["XDG_STATE_HOME"]).is_absolute():
        base = Path(os.environ["XDG_STATE_HOME"])  # a relative one is ignored, as the XDG specification says
    else:
        base = home / ("Library/Application Support" if sys.platform == "darwin" else ".local/state")
    return base / "agent-guides" / (name if CARRIER_ID.match(name) else "_none")


@functools.lru_cache(maxsize=None)
def _usage_warn(path):
    print(f"  ! {path} sits in the repository at your home folder; ignore it there", file=sys.stderr)


def _usage_write(path, text, append=False):
    """Writes outside every repository but one at the home folder (warned), and leaves a `.gitignore` holding `*`
    in the tool's own folder, so a repository rooted at the home folder cannot commit what is kept there
    (d-5ed7e8-011bc5). A rewrite can lose an append made
    at the same instant: a single-user local tool accepts that."""
    resolved, home = path.expanduser().resolve(), Path.home().resolve()
    tops = [p for p in resolved.parents if (p / ".git").exists()]
    if any(p != home or p == OWN_REPO for p in tops):
        raise RefusedError(f"{path}: inside a repository; usage data is kept outside every repository")
    if tops:
        _usage_warn(str(resolved))
    resolved.parent.mkdir(parents=True, exist_ok=True)
    # the folder is looked for in the path as given, never in the resolved one: a symlinked file resolves into
    # somewhere else entirely, and a `*` written there would silence a folder this tool does not own
    folder = next((p for p in path.expanduser().absolute().parents if p.name == "agent-guides"), None)
    if folder is not None:
        ignore = folder / ".gitignore"
        if not ignore.exists():  # once: a hand edit of it is kept, a deletion is the owner's to make
            folder.mkdir(parents=True, exist_ok=True)
            ignore.write_text("*\n", encoding="utf-8")
    with resolved.open("a" if append else "w", encoding="utf-8") as out:
        out.write(text)


def usage_consent():
    """The consent file as read, or None when never asked; a hand edit of the wrong type is refused."""
    path = usage_consent_path()
    if not path.is_file():
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        raise RefusedError(f"{path}: not valid TOML ({error}); `usage set` rewrites it") from error
    retention, known = data.get("retention", {}), data.get("categories_known", [])
    days = retention.get("days", USAGE_RETENTION) if isinstance(retention, dict) else 0
    bad = [key for key, fits in (
        ("level", data.get("level") in USAGE_LEVELS), ("categories", isinstance(data.get("categories", {}), dict)),
        ("retention", isinstance(retention, dict)), ("retention.days", type(days) is int and days > 0),
        ("categories_known", isinstance(known, list) and all(isinstance(c, str) for c in known))) if not fits]
    if bad:
        raise RefusedError(f"{path}: `{'`, `'.join(bad)}` wrong; `usage set` rewrites the file")
    return data


def usage_days(consent):
    return ((consent or {}).get("retention") or {}).get("days", USAGE_RETENTION)


def usage_effective(consent):
    """Which categories may be stored: the level's, each overridable; ablation only with preferences."""
    chosen, overrides = USAGE_LEVELS.get((consent or {}).get("level"), ()), (consent or {}).get("categories") or {}
    state = {c: bool(consent) and bool(overrides.get(c, c in chosen)) for c in USAGE_CATEGORIES}
    state["ablation"] &= state["preferences"]
    return state


def usage_set(args, today, repo=None):
    try:
        consent = usage_consent() or {}
    except RefusedError:
        consent = {}
    level, overrides, days = consent.get("level", "none"), dict(consent.get("categories") or {}), usage_days(consent)
    key, value = args if len(args) == 2 else ("", "")
    if key == "level" and value in USAGE_LEVELS:
        level = value
    elif key in USAGE_CATEGORIES and value in ("on", "off"):
        overrides[key] = value == "on"
    elif key == "retention" and value.isdigit() and int(value) > 0:
        days = int(value)
    else:
        raise RefusedError("usage set level <none|counts|full> | <category> <on|off> | retention <days>")
    lines = [CONSENT_FIRST, f'level = "{level}"  # none | counts | full', f"asked = {today}",
             "categories_known = [" + ", ".join(f'"{c}"' for c in USAGE_CATEGORIES) + "]",
             "[categories]  # optional overrides of the level", *[f"{c} = {str(on).lower()}" for c, on in overrides.items()],
             "[retention]  # days a record is kept", f"days = {days}", ""]
    _usage_write(usage_consent_path(), "\n".join(lines))
    held = bool(repo) and any(_usage_file(repo, c).is_file() for c in USAGE_CATEGORIES)
    said = ("nothing more is stored; existing data is kept, and `usage forget` erases it" if held
            else "nothing is stored")
    return [*usage_states(usage_consent()), *([said] if key == "level" and level == "none" and repo else [])]


def usage_states(consent, repo=None, today=None):
    """The level and each category's state; with a repository, also its record count and purpose."""
    effective = usage_effective(consent)
    return [f"level: {(consent or {}).get('level', 'none')}; retention {usage_days(consent)} days",
            *[f"  {c}: {'on' if effective[c] else 'off'}" + (f", {len(usage_records(repo, c, today))} records; {why}" if repo else "")
              for c, why in USAGE_CATEGORIES.items()]]


def _usage_file(repo, category):
    return usage_state_dir(repo) / f"{category}.jsonl"


def _usage_header(category):
    return json.dumps({"agent-guides-usage": 1, "category": category, "local_only": True}) + "\n"


def usage_save(repo, category, records):
    _usage_write(_usage_file(repo, category), _usage_header(category) + "".join(json.dumps(r, sort_keys=True) + "\n" for r in records))


def _usage_valid(category, record):
    """Whether a stored line is a record of this category: the required fields present and of their type."""
    if not isinstance(record, dict) or "agent-guides-usage" in record or not isinstance(record.get("at"), str):
        return False
    types = {"num": (int, float), "int": int, "steps": list}
    needs = {name: kind for name, kind in _usage_spec(category).items() if kind[-1] == "!" or name in record}
    if category == "preferences":
        needs |= {"id": "text!", "last_used": "text!", "uses": "int!"}
    if not all(name in record and isinstance(record[name], types.get(kind.rstrip("!"), str)) and not isinstance(record[name], bool)
               for name, kind in needs.items()):
        return False
    try:
        for name in ("at", "last_used"):
            if name in record:
                datetime.date.fromisoformat(record[name])
    except (TypeError, ValueError):
        return False
    return True


def usage_records(repo, category, today):
    """A category's records within the retention window; older ones are deleted from the file as it is read."""
    path = _usage_file(repo, category)
    records = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines() if path.is_file() else []:
        try:
            records.append(json.loads(line))
        except ValueError:
            pass
    records = [r for r in records if _usage_valid(category, r)]
    cutoff = str(today - datetime.timedelta(days=usage_days(usage_consent())))
    kept = [r for r in records if str(r.get("last_used" if category == "preferences" else "at", "")) >= cutoff]
    if len(kept) != len(records):
        usage_save(repo, category, kept)
    return kept


def _usage_norm(text):
    return " ".join(re.sub(r"[^\w\s]", "", text.casefold()).split())


def _usage_terms(text):
    path = default_terms_path()
    return ["private-term" for _ in term_hits(text, read_terms(path) if path.is_file() else [])]


def usage_privacy_problems(text):
    """What the privacy rules and this machine's private terms find in one line; the term itself is not named."""
    return [f"{name}: {hit}" for name, rule in PRIVACY_RULES.items() if rule.level == "FAIL" for hit in rule.find(text)] + _usage_terms(text)


def usage_add(repo, category, given, today):
    """Stores one record when the category is consented to; says so, and stores nothing, when it is not."""
    _usage_category(category)
    if not usage_effective(usage_consent())[category]:
        return f"not stored: no consent for {category}"
    spec, record = _usage_spec(category), {"v": 1, "at": str(today)}
    problems = [f"unknown {k}" for k in sorted(set(given) - set(spec))] + [f"missing {k}" for k, kind in spec.items() if kind[-1] == "!" and k not in given]
    for key in set(given) & set(spec):
        kind, value = spec[key].rstrip("!"), ",".join(map(str, given[key])) if isinstance(given[key], list) else str(given[key]).strip()
        if not re.fullmatch(USAGE_RULES[kind], value):
            problems.append(f"`{key}` must match {USAGE_RULES[kind]}")
        elif kind in ("tok", "steps") and _usage_terms(value):
            problems.append(f"`{key}` names a private term")
        elif kind in ("num", "int"):
            record[key] = float(value) if "." in value else int(value)
        else:
            record[key] = value.split(",") if kind == "steps" else value
    if problems:
        raise RefusedError(f"usage add {category}: " + "; ".join(problems))
    if category == "frictions":
        record = {**dict.fromkeys(_usage_counts(), 0), **record}
    if category == "preferences":
        for key in ("text", "why"):
            if found := usage_privacy_problems(record[key]):
                raise RefusedError(f"usage add preferences: `{key}` refused: " + "; ".join(found))
        record.update(id="u-" + hashlib.sha256(_usage_norm(record["text"]).encode("utf-8")).hexdigest()[:6], last_used=record["at"], uses=0)
        records = usage_records(repo, category, today)
        for old in records:
            if old.get("id") == record["id"]:
                old["last_used"] = record["at"]
                usage_save(repo, category, records)
                return f"renewed {record['id']}: already stored"
        usage_save(repo, category, [*records, record])
        return f"stored {category} {record['id']}"
    usage_records(repo, category, today)
    path = _usage_file(repo, category)
    _usage_write(path, ("" if path.is_file() else _usage_header(category)) + json.dumps(record, sort_keys=True) + "\n", append=True)
    return f"stored {category}"


def _usage_prefs(repo, today):
    return sorted(usage_records(repo, "preferences", today), key=lambda r: (r.get("uses", 0), r.get("last_used", ""), r.get("at", "")), reverse=True)


def usage_use(repo, pref_id, today):
    records = usage_records(repo, "preferences", today)
    for record in records:
        if record.get("id") == pref_id:
            record.update(last_used=str(today), uses=int(record.get("uses", 0)) + 1)
            usage_save(repo, "preferences", records)
            return f"renewed {pref_id} until {today + datetime.timedelta(days=usage_days(usage_consent()))}"
    raise RefusedError(f"usage use: no stored preference {pref_id}")


def usage_forget(repo, category):
    paths = [_usage_file(repo, c) for c in ([_usage_category(category)] if category else USAGE_CATEGORIES)]
    measures = usage_state_dir(repo) / "measures.jsonl"
    if category and measures.is_file():
        path, rows = _measures(repo, datetime.date.today())
        kept = [r for r in rows if USAGE_QUESTIONS.get(r.get("question"), ("",))[0] != category]
        if len(kept) != len(rows):
            _usage_write(path, _usage_header("measures") + "".join(json.dumps(r, sort_keys=True) + "\n" for r in kept))
            dropped = len(rows) - len(kept)
            said = [f"dropped {dropped} measure{'s' if dropped > 1 else ''} of {category} from {path}"]
        else:
            said = []
    else:
        said = []
    gone = [p for p in paths + ([] if category else [usage_consent_path(), usage_state_dir(repo) / "measures.jsonl"]) if p.is_file()]
    for path in gone:
        path.unlink()
    return said + [f"deleted {p}" for p in gone] or ["nothing to delete"]


def usage_show(repo, today):
    consent = usage_consent()
    never = consent is None and not any(_usage_file(repo, c).is_file() for c in USAGE_CATEGORIES)
    lines = ["usage data: everything stays on this machine, outside every repository, and serves to improve how you work with the tool.",
             *(["It was never configured. Nothing is stored, and no file in this repository is usage data."] if never
               else usage_states(consent, repo, today)), f"consent: {usage_consent_path()}", f"data: {usage_state_dir(repo)}"]
    for pref in _usage_prefs(repo, today):
        expires = datetime.date.fromisoformat(pref["last_used"]) + datetime.timedelta(days=usage_days(consent))
        lines.append(f"  {pref['id']}  last used {pref['last_used']}  expires {expires}" + ("  EXPIRES SOON" if (expires - today).days <= USAGE_SOON else "")
                     + f"  {pref['text']} ({pref['why']})")
    return lines


def usage_brief(repo, today, memory=None):
    """The stored preferences for a session's start, most used first, at most `USAGE_BRIEF_BYTES`; each one printed is renewed."""
    effective = usage_effective(usage_consent())
    if not effective["preferences"]:
        return []
    lines = ["(ablation: on)"] if effective["ablation"] else []
    if effective["ablation"] and (usage_records(repo, "ablation", today) or [{}])[-1].get("arm") == "on":
        return ["(ablation: off) preferences withheld this session"]
    folder = memory or memory_dir(repo)
    held = _usage_norm(" ".join(p.read_text(encoding="utf-8", errors="replace") for p in sorted(folder.glob("*.md"))
                                if p.name != "MEMORY.md")) if folder.is_dir() else ""
    size, prefs, shown = sum(len(line) + 1 for line in lines), _usage_prefs(repo, today), []
    for pref in prefs:
        line = f"- {pref['text']} ({pref['why']}) [{pref['id']}]"
        if held and _usage_norm(pref["text"]) in held:
            continue
        size += len(line.encode("utf-8")) + 1
        if size > USAGE_BRIEF_BYTES:
            break
        lines.append(line)
        shown.append(pref)
    for pref in shown:
        pref.update(last_used=str(today), uses=int(pref.get("uses", 0)) + 1)
    if shown:
        usage_save(repo, "preferences", prefs)
    return lines


def usage_summary(repo, today):
    """Aggregates only, never a preference's text: what a harvest may show the user."""
    costs, frictions = usage_records(repo, "agent_costs", today), usage_records(repo, "frictions", today)

    def spread(values):
        return f"median {statistics.median(values):.2f}, range {min(values):.2f} to {max(values):.2f}" if values else "none"
    lines = ["agent_costs, actual over estimate per kind:"]
    for kind in sorted({r["kind"] for r in costs}):
        mine = [r for r in costs if r["kind"] == kind]
        lines.append(f"  {kind} (n={len(mine)}): tokens " + spread([r["act_ktok"] / r["est_ktok"] for r in mine if r.get("est_ktok")])
                     + "; time " + spread([r["act_s"] / 60 / r["est_min"] for r in mine if r.get("est_min")]))
    steps, arms = Counter(s for r in frictions for s in r.get("steps", [])), Counter(r["arm"] for r in usage_records(repo, "ablation", today))
    return [*lines, f"frictions over {len(frictions)} sessions: " + ", ".join(f"{k} {sum(r.get(k, 0) for r in frictions)}" for k in _usage_counts()),
            "  per step: " + (", ".join(f"{s} {n}" for s, n in sorted(steps.items())) or "none"),
            f"ablation sessions: on {arms['on']}, off {arms['off']}"]


def usage_report(repo, today):
    """The ablation per arm and its verdict by the rule registered before the first measurement."""
    records, lines, means = usage_records(repo, "ablation", today), [], {}
    for arm in ("on", "off"):
        mine = [r for r in records if r["arm"] == arm]
        means[arm] = [len(mine), *[sum(r[k] for r in mine) / max(len(mine), 1) for k in ("repeats", "corrections", "ktok")]]
        lines.append("  {}: {} sessions, mean repeats {:.2f}, corrections {:.2f}, ktok {:.1f}".format(arm, *means[arm]))
    (n_on, repeats_on, _, ktok_on), (n_off, repeats_off, _, ktok_off) = means["on"], means["off"]
    verdict = ("insufficient data" if min(n_on, n_off) < USAGE_MIN_SESSIONS else "keep on"
               if repeats_on < repeats_off and ktok_on <= USAGE_TOKEN_RISE * ktok_off else "turn off by default")
    unused = [p["id"] for p in usage_records(repo, "preferences", today) if not p.get("uses") and p["at"] != str(today)]
    return ["ablation, preferences on against off:", *lines, f"verdict: {verdict}",
            "preferences never used since stored (candidates to stop storing): " + (", ".join(unused) or "none")]


# --- a measurement, generalised in the tool, entering one named record ---------------------------------------
# Usage data stays on its machine; a figure from it may enter a record only through this step (d-5ed7e8-7b6df4):
# a named question, answered already generalised (one significant figure, counts as orders of magnitude), the raw
# figure shown to the owner alone, and an approval that names the one record it enters. A refusal leaves a trace
# with no figure. One machine at a time: nothing here reads or combines another machine's records.

def _sig1(value):
    """One significant figure: what a record may carry of a ratio."""
    rounded = float(f"{value:.1g}")
    if not rounded:
        return "0"
    digits = -int(math.floor(math.log10(abs(rounded))))
    return f"{rounded:.{max(digits, 0)}f}"


def _order(n):
    return "fewer than ten" if n < 10 else "tens" if n < 100 else "hundreds" if n < 1000 else "thousands"


def _order_of(n, noun):
    """An order of magnitude before a noun: "fewer than ten cuts", "hundreds of cuts"."""
    return f"{_order(n)} {noun}" if n < 10 else f"{_order(n)} of {noun}"


def _measure_costs(records):
    time = [r["act_s"] / 60 / r["est_min"] for r in records if r.get("est_min")]
    tokens = [r["act_ktok"] / r["est_ktok"] for r in records if r.get("est_ktok")]
    if not time and not tokens:
        return None
    counted = {"time": len(time), "tokens": len(tokens)}
    time, tokens = (v if len(v) >= MEASURE_MIN else [] for v in (time, tokens))
    if not time and not tokens:
        return "too few"

    def general(values, what):
        if values:
            return f"{what} ×{_sig1(statistics.median(values))} (×{_sig1(min(values))} to ×{_sig1(max(values))})"
        return f"{what} too few to generalise" if counted[what] else f"{what} not estimated"
    def raw(values, what):
        return f"{what} median {statistics.median(values):.2f}, range {min(values):.2f} to {max(values):.2f}, n={len(values)}" if values else f"{what} none"
    n = max(len(time), len(tokens))
    return (f"actual over estimate, {general(time, 'time')}, {general(tokens, 'tokens')}, over {_order(n)} delegations",
            f"{raw(time, 'time')}; {raw(tokens, 'tokens')}")


def _measure_frictions(records):
    if not records:
        return None
    if len(records) < MEASURE_MIN:
        return "too few"
    means = {k: sum(r.get(k, 0) for r in records) / len(records) for k in _usage_counts()}
    return (", ".join(f"{k} about {_sig1(v)} per session" for k, v in means.items()) + f", over {_order(len(records))} sessions",
            ", ".join(f"{k} {v:.2f}" for k, v in means.items()) + f", n={len(records)}")


def _measure_ablation(records):
    arms = {a: [r for r in records if r["arm"] == a] for a in ("on", "off")}
    if not all(arms.values()):
        return None
    if min(len(a) for a in arms.values()) < MEASURE_MIN:
        return "too few"
    mean = {a: sum(r["repeats"] for r in rs) / len(rs) for a, rs in arms.items()}
    ratio = mean["on"] / mean["off"] if mean["off"] else None
    general = (f"repeats with preferences on at ×{_sig1(ratio)} the rate with them off" if ratio is not None else
               "no repeats with preferences off" + ("; some with them on" if mean["on"] else ""))
    return (general + f", over {_order(len(arms['on']))} sessions on and {_order(len(arms['off']))} off",
            f"mean repeats on {mean['on']:.2f} (n={len(arms['on'])}), off {mean['off']:.2f} (n={len(arms['off'])})")


# --- the bundle's share of a real session, over this machine's transcripts --------------------------------
# Counts only, and nothing else leaves a transcript. A transcript carries the logged-in account's identity,
# the names of private repositories and whatever was pasted into a session, so no text read here is ever
# printed, written or stored: a session leaves numbers, and the numbers are generalised before they may
# enter a record (`d-5ed7e8-7b6df4`).
#
# How an operation is attributed, which is the discussable part: a tool call is read for the paths its input
# names, and counts as the bundle's when it names a path under the release or runs the carrier's tool. The
# same calls are counted twice over, once by count and once weighted by the bytes the call returned, because
# an index read returns thousands of characters while a gate run returns four lines: by count alone the gate
# looks large and the knowledge base small.

USAGE_SOURCE_EXT = frozenset("""bash c cc cfg cjs conf cpp css csv go gradle h hpp html ini java js json jsx kt
    kts lock md mjs php py rb rs scss sh sql swift toml ts tsv tsx txt xml yaml yml""".split())
_USAGE_FILE_TOKEN = re.compile(r"[\w./-]*\.(\w{1,6})\b")
USAGE_RELEASE, USAGE_KNOWLEDGE, USAGE_GATE = ".agents/", ".agents/knowledge/", "bundle.py"
USAGE_PARTS = ("knowledge", "gate", "rest")
USAGE_TRANSCRIPTS = "this machine's session transcripts"


def _usage_names_a_file(text: str) -> bool:
    """An operation names a file when its input holds a path-like token with a source extension."""
    return any(match.group(1).lower() in USAGE_SOURCE_EXT for match in _USAGE_FILE_TOKEN.finditer(text))


def _usage_part(text: str) -> str | None:
    """Which part of the bundle an operation is — the knowledge base, the gate (the carrier's tool), or the
    rest of the release — and None for an operation that is not the bundle's at all."""
    if USAGE_KNOWLEDGE in text:
        return "knowledge"
    if USAGE_GATE in text:
        return "gate"
    return "rest" if USAGE_RELEASE in text else None


def _usage_returned(entry: dict) -> int:
    """How many characters a result handed back: a string, or the text of each of its parts."""
    content = entry.get("content")
    if isinstance(content, str):
        return len(content)
    if isinstance(content, list):
        return sum(len(part["text"]) for part in content
                   if isinstance(part, dict) and isinstance(part.get("text"), str))
    return 0


def session_usage(path: Path) -> dict[str, int] | None:
    """One session's counts, or None when it did no file work at all.

    Every tool call whose input names a file is one operation, tied to the bytes its result returned, and
    split into the bundle's parts. Nothing read from the transcript is kept beyond these numbers.
    """
    ops: list[tuple[str, str | None]] = []
    returned: dict[str, int] = {}
    for record in _probe_records(path):
        message = record.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for entry in content if isinstance(content, list) else []:
            if not isinstance(entry, dict):
                continue
            if entry.get("type") == "tool_use":
                text = json.dumps(entry.get("input", {}), sort_keys=True, default=str)
                if _usage_names_a_file(text):
                    ops.append((str(entry.get("id")), _usage_part(text)))
            elif entry.get("type") == "tool_result":
                returned[str(entry.get("tool_use_id"))] = _usage_returned(entry)
    if not ops:
        return None
    row = {"ops": len(ops), "bytes": sum(returned.get(ident, 0) for ident, _ in ops)}
    for part in USAGE_PARTS:
        row[part + "_ops"] = sum(1 for _, found in ops if found == part)
        row[part + "_bytes"] = sum(returned.get(ident, 0) for ident, found in ops if found == part)
    row["bundle_ops"] = sum(row[part + "_ops"] for part in USAGE_PARTS)
    row["bundle_bytes"] = sum(row[part + "_bytes"] for part in USAGE_PARTS)
    return row


def bundle_home(manifest: Path | None = None) -> Path | None:
    """Where the bundle's home is on this machine, or None when it is not here.

    A meta-session no longer pushes a carry into anybody (`d-5ed7e8-d66427`): a carrier takes the newest tagged
    release in its own session, which is when it can also merge it and run its gate. To do that it has to find the
    home, and paths never travel — this machine's manifest is the only thing that knows, which is why it lives
    outside every repository. A machine with no home says so rather than guessing, and the carrier takes the
    release another way (its `incoming/`, or a session on the machine that has it).
    """
    homes = bundle_homes(manifest)
    # More than one home on a machine is an ordinary state once a line is forked (the owner, 2026-12-29), and
    # homes do not know each other: nothing in a repository says which one a carrier means. Returning the first
    # of the manifest named one of them in silence, which is the worst answer available. A caller that must
    # choose asks the person; `bundle_homes` is what shows them the choice.
    return homes[0] if len(homes) == 1 else None


def bundle_homes(manifest: Path | None = None) -> list[Path]:
    """Every home of the bundle on this machine, in manifest order: a forked line is a home of its own."""
    path = manifest or (_config_dir() / "carriers.toml")
    if not path.is_file():
        return []
    return [repo for name in manifest_carriers(path)
            if (repo := Path(name).expanduser()).is_dir() and _is_bundle_home(repo)]


def _is_bundle_home(repo: Path) -> bool:
    """A home writes the release instead of running it, so its sessions work *on* the bundle and its share
    would measure the wrong thing. It is the repository that holds the originals the release is built from."""
    return (repo / "sources/bundle/tools/bundle.py").is_file()


def usage_sessions(manifest: Path | None = None) -> tuple[list[dict[str, int]], int]:
    """(a row per session that did file work, how many carriers those sessions came from).

    Over the carriers this machine lists, the home left out. One machine at a time, never combined with
    another's: the manifest read is this machine's, and no figure travels into it.
    """
    path = manifest or (_config_dir() / "carriers.toml")
    rows: list[dict[str, int]] = []
    carriers, seen = 0, set()
    for name in manifest_carriers(path) if path.is_file() else []:
        repo = Path(name).expanduser()
        if not repo.is_dir() or _is_bundle_home(repo):
            continue
        files = [file for folder in transcript_dirs(repo) for file in sorted(folder.glob("*.jsonl"))
                 if file not in seen]
        seen.update(files)  # a session is one transcript, counted once, whichever carrier led to it
        found = [row for row in (session_usage(file) for file in files) if row]
        rows += found
        carriers += bool(found)
    return rows, carriers


_ABOUT_WORDS = {2: "half", 3: "a third", 4: "a quarter", 5: "a fifth", 6: "a sixth", 7: "a seventh",
                8: "an eighth", 9: "a ninth", 10: "a tenth", 11: "an eleventh", 12: "a twelfth",
                20: "a twentieth", 30: "a thirtieth", 40: "a fortieth", 50: "a fiftieth",
                100: "a hundredth", 1000: "a thousandth"}
_ABOUT_PLURAL = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths",
                 8: "eighths", 9: "ninths", 10: "tenths", 11: "elevenths", 12: "twelfths"}
_ABOUT_COUNT = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
                10: "ten", 11: "eleven"}


def _about(value: float) -> str:
    """A ratio in words: a simple fraction, or an order of magnitude when it is smaller than a twelfth.

    What a record may carry of a measurement. Never an exact figure: the exact one is the owner's alone.
    """
    if value <= 0:
        return "none of it"
    if 1 - value <= 1 / 20:
        return "nearly all of it"
    if value < 1 / 12:
        rounded = int(float(f"{1 / value:.1g}"))
        return "about " + (_ABOUT_WORDS.get(rounded) or f"one in {rounded}")
    # The nearest simple fraction, a small penalty on the denominator so a familiar one wins a near tie.
    top, bottom = min(((min(max(round(value * q), 1), q - 1), q) for q in range(2, 13)),
                      key=lambda pair: abs(value - pair[0] / pair[1]) + pair[1] / 100)
    if top == 1:
        return "about " + _ABOUT_WORDS[bottom]
    return f"about {_ABOUT_COUNT[top]} {_ABOUT_PLURAL[bottom]}"


def _pct(values: list[float]) -> str:
    return (f"median {statistics.median(values) * 100:.1f}%, range {min(values) * 100:.1f}% to "
            f"{max(values) * 100:.1f}%") if values else "none"


def _usage_share(rows: list[dict[str, int]], key: str, over: str = "bytes") -> list[float]:
    return [row[key] / row[over] for row in rows if row[over]]


def _measure_bundle_share(rows):
    """The bundle's share of what a session reads, by operation and by bytes returned, per session."""
    if not rows:
        return None
    if len(rows) < MEASURE_MIN:
        return "too few"
    by_op, by_byte = _usage_share(rows, "bundle_ops", "ops"), _usage_share(rows, "bundle_bytes")
    knowledge, gate = _usage_share(rows, "knowledge_bytes"), _usage_share(rows, "gate_bytes")
    gate_ops = [row["gate_ops"] / row["bundle_ops"] for row in rows if row["bundle_ops"]]
    general = (
        f"of what a session reads through operations that name a file, the bundle is {_about(statistics.median(by_op))} "
        f"by operation and {_about(statistics.median(by_byte))} by bytes returned, in the median session; within it "
        f"the gate is {_about(statistics.median(gate_ops))} of the bundle's operations and "
        f"{_about(statistics.median(gate))} of the bytes returned, and the knowledge base "
        f"{_about(statistics.median(knowledge))} of the bytes returned, at most {_about(max(knowledge))}; "
        f"between sessions the share by bytes runs from {_about(min(by_byte))} to {_about(max(by_byte))}")
    raw = (f"by operation {_pct(by_op)}; by bytes {_pct(by_byte)}; knowledge by bytes {_pct(knowledge)}; "
           f"gate by bytes {_pct(gate)}; gate of the bundle's operations {_pct(gate_ops)}; "
           f"totals {sum(r['ops'] for r in rows)} operations and {sum(r['bytes'] for r in rows)} characters "
           f"returned, of them {sum(r['bundle_bytes'] for r in rows)} the bundle's; n={len(rows)}")
    return general, raw


def _measure_consult_rate(rows):
    """How many sessions opened the index or a card at least once, over the sessions with file work."""
    if not rows:
        return None
    if len(rows) < MEASURE_MIN:
        return "too few"
    opened = sum(1 for row in rows if row["knowledge_ops"])
    general = (f"{_about(opened / len(rows))} of the sessions that did file work opened the knowledge base's index "
               f"or a card at least once; the rest never opened it")
    raw = (f"{opened} of {len(rows)} sessions consulted; {sum(r['knowledge_ops'] for r in rows)} knowledge "
           f"operations over {sum(r['ops'] for r in rows)} file-naming operations")
    return general, raw


# --- the per-message context inventory, over every carrier's transcripts on this machine (A.4) -----------
# What enters a session's context besides the work: each hook's injection, by its event; the skills listing;
# the rule files (CLAUDE.md, AGENTS.md); and their share of the first turn (`d-5ed7e8-2cf493`). The same rule
# as the share above: counts only, no text read is printed, written or stored. The home is read too, since
# what a turn carries costs the same there; the shares above leave it out because they measure the work.

CONTEXT_EVENTS = {"SessionStart": "session-start", "UserPromptSubmit": "prompt", "PostToolUse": "after-edit",
                  "Stop": "stop", "PreToolUse": "pre-tool"}
CONTEXT_PARTS = ("session-start", "prompt", "after-edit", "stop", "pre-tool", "other")
CONTEXT_RULE_FILES = frozenset({"CLAUDE.md", "AGENTS.md", "CLAUDE.local.md"})
CONTEXT_CHARS_PER_TOKEN = 2.9  # measured for the bundle's text on one machine (2026-10-05); an estimate elsewhere
USAGE_CONTEXT = "every carrier's session transcripts on this machine, the home's included"
CONTEXT_CAVEATS = (
    "a hook is attributed by its event, so another plugin's hook on the same event counts with the bundle's",
    "a turn is a prompt a person typed; a delegate's notification or a queued prompt is not one",
    f"the first turn's share takes its tokens at {CONTEXT_CHARS_PER_TOKEN} characters each, measured for the "
    "bundle's text; the system prompt and the tools' definitions are in that context and in no row here",
    "the silent rate counts only sessions where the prompt hook spoke at least once, and assumes it is the only "
    "hook on that event; the hook also runs on a delegate's notification, whose rows count in its characters per "
    "turn and answer no typed prompt",
    "the compaction figure counts a record id, path or failure the summary paraphrased as lost",
    "the relearning rate counts the verdicts `another occurrence of` only; a proposal merged under another verdict "
    "is not counted, and it reads this repository's received ledger, which only the home keeps",
)


def _context_injected(attachment: dict) -> int:
    """Characters one hook record put into the context: its output, its added context, or the block it sent."""
    kind, content = attachment.get("type"), attachment.get("content")
    if kind == "hook_success":
        return len(content) if isinstance(content, str) else 0
    if kind == "hook_additional_context":
        if isinstance(content, str):
            return len(content)
        return sum(len(part) for part in content if isinstance(part, str)) if isinstance(content, list) else 0
    if kind == "hook_blocking_error":
        error = attachment.get("blockingError")
        text = error.get("blockingError") if isinstance(error, dict) else error
        return len(text) if isinstance(text, str) else 0
    return 0


def _is_typed_prompt(record: dict) -> bool:
    """A prompt a person typed: a user record that is not a tool's result, the host's note or a summary."""
    if record.get("type") != "user" or record.get("isMeta") or record.get("isCompactSummary") \
            or record.get("isSidechain") or "toolUseResult" in record:
        return False
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, list):
        if any(isinstance(part, dict) and part.get("type") == "tool_result" for part in content):
            return False
        content = " ".join(part.get("text", "") for part in content
                           if isinstance(part, dict) and isinstance(part.get("text"), str))
    return isinstance(content, str) and bool(content.strip()) and not content.lstrip().startswith(TRANSCRIPT_NOISE)


def session_context(path: Path) -> dict | None:
    """One session's counts, or None when no prompt was typed in it. Numbers only leave this function."""
    row: dict = {part: 0 for part in CONTEXT_PARTS}
    row.update(turns=0, silent=0, prompt_spoke=False, skills=None, rules=None, first_tokens=None, first_hooks=0)
    # The host links a hook's record to the record it ran for (`parentUuid`); the prompt hook also runs on a
    # delegate's notification, which answers no typed prompt. Without the link, the order of the file decides.
    typed: list[str | None] = []
    answered: set[int] = set()
    for record in _probe_records(path):
        if record.get("isSidechain"):
            continue
        if _is_typed_prompt(record):
            row["turns"] += 1
            typed.append(record.get("uuid"))
            continue
        attachment = record.get("attachment")
        if isinstance(attachment, dict):
            kind = str(attachment.get("type") or "")
            if kind == "skill_listing" and row["skills"] is None and isinstance(attachment.get("content"), str):
                row["skills"] = len(attachment["content"])
            elif kind == "instructions" and row["rules"] is None and isinstance(attachment.get("files"), list):
                row["rules"] = sum(len(f["content"]) for f in attachment["files"] if isinstance(f, dict)
                                   and isinstance(f.get("content"), str)
                                   and str(f.get("path", "")).replace("\\", "/").rsplit("/", 1)[-1] in CONTEXT_RULE_FILES)
            elif kind.startswith("hook_"):
                size = _context_injected(attachment)
                part = CONTEXT_EVENTS.get(str(attachment.get("hookEvent")), "other")
                row[part] += size
                if row["first_tokens"] is None:
                    row["first_hooks"] += size
                if part == "prompt" and size:
                    row["prompt_spoke"] = True
                    parent = record.get("parentUuid")
                    if parent is None and typed:
                        answered.add(len(typed) - 1)
                    elif parent is not None and parent in typed:
                        answered.add(typed.index(parent))
        if record.get("type") == "assistant" and row["first_tokens"] is None:
            message = record.get("message")
            usage = message.get("usage") if isinstance(message, dict) else None
            if isinstance(usage, dict):
                tokens = sum(int(usage.get(k) or 0) for k in
                             ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
                row["first_tokens"] = tokens or None
    row["silent"] = len(typed) - len(answered)
    if not row["turns"]:
        return None
    row["skills"], row["rules"] = row["skills"] or 0, row["rules"] or 0
    return row


def machine_transcripts(manifest: Path | None = None) -> tuple[list[Path], int]:
    """(every transcript of every carrier this machine lists, the home's included; how many carriers had one)."""
    path = manifest or (_config_dir() / "carriers.toml")
    files: list[Path] = []
    carriers = 0
    for name in manifest_carriers(path) if path.is_file() else []:
        repo = Path(name).expanduser()
        if not repo.is_dir():
            continue
        found = [f for folder in transcript_dirs(repo) for f in sorted(folder.glob("*.jsonl")) if f not in files]
        files += found
        carriers += bool(found)
    return files, carriers


def received_relearning(repo: Path) -> tuple[int, int] | None:
    """(proposals recorded as another occurrence of a note already held, proposals with a verdict), or None
    without the home's received ledger."""
    ledger = repo / "meta/tracking/received.md"
    if not ledger.is_file():
        return None
    verdicts = [cells[3].strip() for line in ledger.read_text(encoding="utf-8").splitlines()
                if line.startswith("| `p-") and len(cells := line.split("|")) >= 5]
    verdicts = [v for v in verdicts if v and v not in ("—", "-")]
    return sum(1 for v in verdicts if v.startswith("another occurrence of")), len(verdicts)


def _share_of(value: float, noun: str) -> str:
    """A ratio before its noun: "about a third of the turns", "nearly all of the turns"."""
    return f"{_about(value).removesuffix(' of it')} of {noun}"


def _chars(value: float) -> str:
    return f"about {_sig1(value)} characters" if value else "none"


def _measure_context(rows, files, repo):
    """The inventory's generalised sentence, its raw figures, and its caveats."""
    if not rows:
        return None
    if len(rows) < MEASURE_MIN:
        return "too few"
    med = {part: statistics.median(row[part] / row["turns"] for row in rows) for part in CONTEXT_PARTS}
    skills, rules = statistics.median(r["skills"] for r in rows), statistics.median(r["rules"] for r in rows)
    firsts = [(r["skills"] + r["rules"] + r["first_hooks"]) / (r["first_tokens"] * CONTEXT_CHARS_PER_TOKEN)
              for r in rows if r["first_tokens"]]
    spoke = [r for r in rows if r["prompt_spoke"]]
    silent, asked = sum(r["silent"] for r in spoke), sum(r["turns"] for r in spoke)
    cuts = compaction_probe(files)
    kept = {kind: (sum(c[f"{kind}_kept"] for c in cuts), sum(c[f"{kind}_named"] for c in cuts))
            for kind in ("ids", "paths", "failures")}
    relearn = received_relearning(repo)
    hooks = ", ".join(f"{part} {_chars(med[part])}" for part in CONTEXT_PARTS if med[part])
    general = [f"per turn, in the median session, the hooks inject {hooks or 'nothing'}",
               f"once per session the skills listing is {_chars(skills)} and the rule files {_chars(rules)}"]
    if firsts:
        general.append("with the session start's hooks they are "
                       + _share_of(statistics.median(firsts), "the first turn's context"))
    general.append(f"the prompt hook stays silent on {_share_of(silent / asked, 'the turns')}" if asked else
                   "the prompt hook never spoke in these sessions")
    if cuts:
        general.append(f"over {_order_of(len(cuts), 'compactions')} the summary kept " + ", ".join(
            _share_of(k / n, f"the {label}") for (k, n), label in
            zip(kept.values(), ("record ids", "paths", "exact failure texts")) if n))
    if relearn and relearn[1]:
        general.append(f"{_share_of(relearn[0] / relearn[1], 'the proposals received')} were another occurrence of a "
                       f"note already held, over {_order_of(relearn[1], 'proposals')}")

    def pct(k, n):
        return f"{100 * k / n:.1f}%" if n else "n/a"
    raw = ["characters per turn, median: " + ", ".join(f"{part} {med[part]:.1f}" for part in CONTEXT_PARTS),
           f"once per session, median: skills listing {skills:.0f}, rule files {rules:.0f}",
           f"first turn {_pct(firsts)} (n={len(firsts)} sessions with a token count)",
           f"prompt hook silent on {silent} of {asked} turns, in {len(spoke)} sessions where it spoke",
           f"compaction: {len(cuts)} cuts; kept record ids {pct(*kept['ids'])}, paths {pct(*kept['paths'])}, "
           f"exact failure text {pct(*kept['failures'])}",
           (f"relearning: {relearn[0]} of {relearn[1]} received proposals were another occurrence of a note"
            if relearn else "relearning: no received ledger in this repository (only the home keeps one)")]
    return "; ".join(general), "; ".join(raw), [f"caveat: {c}" for c in CONTEXT_CAVEATS]


USAGE_QUESTIONS = {
    "agent-cost-ratio": ("agent_costs", "how far delegated work's actual time and tokens run from their estimate", _measure_costs),
    "frictions-per-session": ("frictions", "how often each friction happens in a session", _measure_frictions),
    "ablation-effect": ("ablation", "whether stored preferences change how often an instruction is repeated", _measure_ablation),
    "bundle-share": (USAGE_TRANSCRIPTS, "what share of what a real session reads is the bundle's", _measure_bundle_share),
    "consult-rate": (USAGE_TRANSCRIPTS, "how often a real session consults the knowledge base", _measure_consult_rate),
    "context": (USAGE_CONTEXT, "what each hook, the rule files and the skills listing add to a session's context, per turn",
                _measure_context),
}
MEASURE_ID = re.compile(r"^u-[0-9a-f]{6}$")
MEASURE_MIN = 10  # below it, one significant figure of a median is still the raw figure, or nearly


def _measures(repo, today):
    """(file, rows within the retention), the ones past it deleted as the file is read."""
    path = usage_state_dir(repo) / "measures.jsonl"
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and MEASURE_ID.match(str(row.get("id", ""))) and isinstance(row.get("at"), str):
            rows.append(row)
    cutoff = str(today - datetime.timedelta(days=usage_days(usage_consent())))
    kept = [r for r in rows if r["at"] >= cutoff or r.get("state") == "entered"]  # an entered row is the approval's trail
    if len(kept) != len(rows):
        _usage_write(path, _usage_header("measures") + "".join(json.dumps(r, sort_keys=True) + "\n" for r in kept))
    return path, kept


def _measure_sentence(question, today, generalised):
    """What a record may carry: the date, the question's name, and the generalised figure. Never the raw one."""
    return f"Measured on one machine on {today} (`usage measure {question}`): {generalised}."


def _measure_record(record, sentence):
    """The sentence appended to a record that exists; a record is never created by a measurement."""
    path = Path(record)
    if not path.is_file():
        raise RefusedError(f"{record}: no such file; a measurement enters a record that exists already")
    text = path.read_text(encoding="utf-8")
    path.write_text(text + ("" if not text or text.endswith("\n") else "\n") + sentence + "\n", encoding="utf-8")


def usage_measure(repo, rest, today, raw_too=False, record=None, approve=False):
    """`measure` lists the questions; `measure Q` answers one; `measure ID into|withhold RECORD` settles it.

    `--record FILE` writes nothing of itself: without `--approve` it says that a measurement exists and was
    not recorded, which is the trace a refusal still leaves (`d-5ed7e8-7b6df4`).
    """
    if approve and not record:
        raise RefusedError("usage measure --approve: name the one record it enters, with --record FILE")
    if not rest:
        return [f"  {name}: {what} (from {category})" for name, (category, what, _) in USAGE_QUESTIONS.items()]
    path, rows = _measures(repo, today)
    if MEASURE_ID.match(rest[0]):
        if len(rest) != 3 or rest[1] not in ("into", "withhold"):
            raise RefusedError("usage measure ID into RECORD, or ID withhold RECORD")
        ident, verb, record = rest
        row = next((r for r in rows if r["id"] == ident), None)
        if row is None:
            raise RefusedError(f"{ident}: no measurement with that id on this machine")
        if row.get("state") != "pending":
            raise RefusedError(f"{ident} is already {row.get('state')} for {row.get('record')}; an approval is for that record only, "
                               "so measure again for another")
        row.update(state="entered" if verb == "into" else "withheld", record=record, settled=str(today))
        _usage_write(path, _usage_header("measures") + "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        if verb == "into":
            return [f"Measured on one machine on {row['at']} (`usage measure {row['question']}`), entered in {record} with the "
                    f"owner's approval: {row['generalised']}."]
        return [f"A measurement of `{row['question']}` ran on one machine on {row['at']}; the owner withheld it from {record}."]
    if rest[0] not in USAGE_QUESTIONS or len(rest) != 1:
        raise RefusedError(f"usage measure: one of {', '.join(USAGE_QUESTIONS)}, or ID into|withhold RECORD")
    category, what, answer = USAGE_QUESTIONS[rest[0]]
    read = ""
    if category in USAGE_CATEGORIES:
        if not usage_effective(usage_consent()).get(category):
            return [f"nothing to measure: {category} is not recorded on this machine (`usage set`)"]
        found, what_few = answer(usage_records(repo, category, today)), f"{category} records"
    elif category == USAGE_CONTEXT:
        files, carriers = machine_transcripts()
        sessions = [row for row in (session_context(f) for f in files) if row]
        if not sessions:
            return ["nothing to measure: no session transcript of a carrier this machine lists holds a typed prompt"]
        found, what_few = answer(sessions, files, repo), "sessions"
        read = (f"read: {len(sessions)} sessions with a prompt, in {carriers} carrier{'s' * (carriers != 1)}, "
                "this machine's alone and never combined with another machine's")
    else:
        sessions, carriers = usage_sessions()
        if not sessions:
            return ["nothing to measure: no session transcript of a carrier this machine lists did file work "
                    "(the carriers are listed in this machine's manifest, and a home is left out)"]
        found, what_few = answer(sessions), "sessions"
        read = (f"read: {len(sessions)} sessions that did file work, in {carriers} carrier{'s' * (carriers != 1)}, "
                "this machine's alone and never combined with another machine's")
    if found is None:
        return [f"nothing to measure: no {category} records within the retention"]
    if found == "too few":
        return [f"nothing to measure: too few {what_few} (fewer than {MEASURE_MIN}) to generalise without "
                "showing the raw figure"]
    generalised, raw, *caveats = found
    if approve and not Path(record).is_file():  # refused before the ledger says it was entered
        raise RefusedError(f"{record}: no such file; a measurement enters a record that exists already")
    taken = {r["id"] for r in rows}
    ident = next(i for i in iter(lambda: "u-" + secrets.token_hex(3), None) if i not in taken)
    rows.append({"id": ident, "question": rest[0], "at": str(today), "generalised": generalised,
                 "state": "entered" if approve else "pending", "record": record or ""})
    _usage_write(path, _usage_header("measures") + "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    lines = [f"question: {what}", f"generalised: {generalised}"]
    if read:
        lines.append(read)
    if raw_too or category in USAGE_CATEGORIES:
        lines.append(f"raw, for you only, never into a record: {raw}")
    lines += caveats[0] if caveats else []
    if record is None:
        lines.append(f"ask the owner, naming the one record: `usage measure {ident} into RECORD`, or "
                     f"`usage measure {ident} withhold RECORD`")
        return lines
    sentence = _measure_sentence(rest[0], today, generalised)
    lines.append(f"the sentence for {record}: {sentence}")
    if not approve:
        lines.append(f"not written: a measurement of `{rest[0]}` ran on this machine on {today} and was not "
                     f"recorded in {record}; run it again with --approve to enter it there, and nowhere else")
        return lines
    _measure_record(record, sentence)
    lines.append(f"written to {record} with the owner's approval, which is for that record only ({ident})")
    return lines


def usage_needs_consent(repo, consent, today):
    """`ask`, or `ok:` and the categories on; also lets expired records go."""
    for category in USAGE_CATEGORIES:
        usage_records(repo, category, today)
    if consent is None or not set(USAGE_CATEGORIES) <= set(consent.get("categories_known", [])):
        return "ask"
    return "ok: " + (" ".join(c for c, on in usage_effective(consent).items() if on) or "none")


def usage_command(repo, action, rest, as_json=None, memory=None, today=None, raw_too=False, record=None, approve=False):
    today = today or datetime.date.today()
    consent = usage_consent() if action == "needs-consent" else None
    ops = {"needs-consent": lambda: [usage_needs_consent(repo, consent, today)],
           "set": lambda: usage_set(rest, today, repo),
           "add": lambda: usage_fields(rest[0]) if len(rest) == 1 and not as_json else
           [usage_add(repo, rest[0], json.loads(as_json) if as_json else dict(i.partition("=")[::2] for i in rest[1:]), today)],
           "use": lambda: [usage_use(repo, rest[0], today)], "forget": lambda: usage_forget(repo, rest[0] if rest else None),
           "show": lambda: usage_show(repo, today), "brief": lambda: usage_brief(repo, today, memory),
           "summary": lambda: usage_summary(repo, today), "report": lambda: usage_report(repo, today),
           "measure": lambda: usage_measure(repo, rest, today, raw_too, record, approve)}
    if len(rest) > (1 if action == "forget" else 0) and action not in ("set", "add", "use", "measure"):
        raise RefusedError(f"usage {action}: unexpected arguments")
    try:
        return ops[action]()
    except (IndexError, json.JSONDecodeError) as error:
        raise RefusedError(f"usage {action}: arguments as `--help` shows ({error})") from error


# ---------------------------------------------------------------------------
# The daily plugin update per machine (D3, `d-5ed7e8-b7b946`)
#
# One job per machine, launchd on macOS and cron elsewhere, runs only the plugins' update: the marketplace, then
# each `ag-*` plugin of it this machine has installed, the core first. It writes in no repository and carries no
# carrier: a carrier is carried only when the owner asks. Its output goes to one local log, whose last line
# `--status` shows. The plugins follow the latest release tag (`d-5ed7e8-e1791d`), so only a cut release reaches it.

SCHEDULE_LABEL = "local.agent-guides.update"
SCHEDULE_MARKETPLACE = "agent-guides"
SCHEDULE_HOUR, SCHEDULE_MINUTE = 10, 17  # once a day, off the hour
SCHEDULE_PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"


def _schedule_plist() -> Path:
    return Path.home() / "Library/LaunchAgents" / f"{SCHEDULE_LABEL}.plist"


def _schedule_log() -> Path:
    return _config_dir() / "update.log"


def _schedule_plugins() -> list[str]:
    """The installed plugins of the bundle's marketplace, the core first; the core alone when none is listed."""
    registry = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "plugins/installed_plugins.json"
    try:
        names = list(json.loads(registry.read_text(encoding="utf-8")).get("plugins", {}))
    except (OSError, ValueError, AttributeError):
        names = []
    ours = sorted(n for n in names if isinstance(n, str) and n.endswith("@" + SCHEDULE_MARKETPLACE) and n.startswith("ag-"))
    return [PLUGIN_ID, *[n for n in ours if n != PLUGIN_ID]]


def _schedule_script(claude: str) -> str:
    """The job's one shell line: a dated start, the updates, and a dated exit status, all into the log."""
    q, log = shlex.quote(claude), shlex.quote(str(_schedule_log()))
    steps = " && ".join([f"{q} plugin marketplace update {SCHEDULE_MARKETPLACE}",
                         *[f"{q} plugin update {shlex.quote(name)}" for name in _schedule_plugins()]])
    stamp = "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
    return f'{{ echo "{stamp} update"; {steps}; rc=$?; echo "{stamp} exit $rc"; }} >> {log} 2>&1'


def _schedule_cron(run) -> list[str]:
    code, text = run(["crontab", "-l"])
    return text.splitlines() if code == 0 else []


def _schedule_run(argv, input=None):
    done = subprocess.run(argv, input=input, capture_output=True, text=True)
    return done.returncode, done.stdout


def schedule(action: str, system: str | None = None, run=None, which=None, uid: int | None = None) -> list[str]:
    """`install`, `remove` or `status` of the daily update; `run` and `which` are injected by the tests."""
    system = system or platform.system()
    run = run or _schedule_run
    which = which or shutil.which
    mac = system == "Darwin"
    log = _schedule_log()
    if action == "status":
        if mac:
            installed = _schedule_plist().is_file()
        else:
            installed = any(SCHEDULE_LABEL in line for line in _schedule_cron(run))
        where = str(_schedule_plist()) if mac else "the crontab"
        lines = [f"schedule: {'installed' if installed else 'not installed'} ({where})"]
        last = [line for line in log.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()] \
            if log.is_file() else []
        lines.append(f"last log line: {last[-1]}" if last else f"no log yet at {log}")
        return lines
    uid = os.getuid() if uid is None and hasattr(os, "getuid") else uid
    if action == "install":
        claude = which("claude")
        if not claude:
            raise RefusedError("schedule --install: no `claude` command on PATH; install the host first")
        script = _schedule_script(claude)
        log.parent.mkdir(parents=True, exist_ok=True)
        if mac:
            path = _schedule_plist()
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(plistlib.dumps({
                "Label": SCHEDULE_LABEL, "ProgramArguments": ["/bin/sh", "-c", script],
                "StartCalendarInterval": {"Hour": SCHEDULE_HOUR, "Minute": SCHEDULE_MINUTE},
                "EnvironmentVariables": {"PATH": f"{Path(claude).parent}:{SCHEDULE_PATH}"},
                "RunAtLoad": False}))
            run(["launchctl", "bootout", f"gui/{uid}/{SCHEDULE_LABEL}"])  # an older copy, if loaded
            code, _ = run(["launchctl", "bootstrap", f"gui/{uid}", str(path)])
            said = "loaded" if code == 0 else f"written, but `launchctl bootstrap` exited {code}"
            return [f"schedule: installed {path}, {said}; daily at {SCHEDULE_HOUR:02}:{SCHEDULE_MINUTE:02}, "
                    f"log {log}", f"updates: {', '.join(_schedule_plugins())}"]
        kept = [line for line in _schedule_cron(run) if SCHEDULE_LABEL not in line]
        line = (f"{SCHEDULE_MINUTE} {SCHEDULE_HOUR} * * * PATH={Path(claude).parent}:{SCHEDULE_PATH} "
                f"/bin/sh -c {shlex.quote(script)} # {SCHEDULE_LABEL}").replace("%", "\\%")  # cron reads a bare % as a newline
        code, _ = run(["crontab", "-"], input="\n".join([*kept, line]) + "\n")
        if code:
            raise RefusedError(f"schedule --install: `crontab -` exited {code}")
        return [f"schedule: installed in the crontab, daily at {SCHEDULE_HOUR:02}:{SCHEDULE_MINUTE:02}, log {log}",
                f"updates: {', '.join(_schedule_plugins())}"]
    if action == "remove":
        if mac:
            path = _schedule_plist()
            run(["launchctl", "bootout", f"gui/{uid}/{SCHEDULE_LABEL}"])
            if path.is_file():
                path.unlink()
                return [f"schedule: removed {path}; the log {log} is kept"]
            return ["schedule: not installed; nothing removed"]
        lines = _schedule_cron(run)
        kept = [line for line in lines if SCHEDULE_LABEL not in line]
        if len(kept) == len(lines):
            return ["schedule: not installed; nothing removed"]
        run(["crontab", "-"], input="\n".join(kept) + "\n" if kept else "")
        return [f"schedule: removed from the crontab; the log {log} is kept"]
    raise RefusedError("schedule: one of --install, --remove, --status")


# ---------------------------------------------------------------------------
# The live state: what only this session knows, in a file, so a compaction cannot lose it
#
# A compaction keeps a summary; what it drops is the part no document holds — which step is running, which
# files are in play and why, the last fact actually verified and the command that verified it, which question
# an answer answered, and which delegates are still out (`d-5ed7e8-738e8f`, `d-5ed7e8-e02fa2`). That is written
# here instead of remembered. The file lives in the repository's own git folder, which git never tracks and no
# export reaches, and is shared by a repository's worktrees so an integrating session sees each lane
# (`d-5ed7e8-b2eb58`). One file per session, named by the harness's session id, written by that session alone
# and replaced atomically, so no lock is needed and no session can overwrite another (`d-5ed7e8-eab6e7`).

NOW_DIRNAME = "agent-guides/now"
NOW_STALE_MINUTES = 30  # a session with no live process counts as active while its last write is this new
NOW_OLD_DAYS = 14  # an inactive file older than this is reported for removal, never removed by the tool
# Fixed fields only (`d-5ed7e8-0ffe65`): a reader and the compaction hook take them literally, never interpreting.
NOW_FIELDS = ("session", "pid", "written", "branch", "plan", "task", "files", "scratch",
              "verified", "command", "questions", "delegates", "failure")
# What `privacy` reads before a write: every field a caller can set, which is all but the two the tool
# computes. `files` and
# `scratch` were left out and are the two that carry paths — `--scratch`'s own help promises a home path
# is never written, a rule nothing enforced. This text is re-injected at every compaction, so a term
# that gets in is repeated rather than written once (the phase's review, 2026-11-27).
NOW_FREE_TEXT = tuple(f for f in NOW_FIELDS if f not in ("pid", "written"))


def _now_dir(repo: Path) -> Path:
    """`<git-common-dir>/agent-guides/now`, the one place a live-state file may sit.

    The common dir, not the worktree's own: a lane working in a linked worktree writes where the session that
    integrates the lanes will look (`d-5ed7e8-b2eb58`).
    """
    common = git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    return Path(common) / NOW_DIRNAME


NOW_LOCAL_ID = "local"


def now_session_id(given: str | None = None) -> str:
    """This session's id: the one given, else the harness's, else one shared id for this clone.

    Never invented from the clock: two sessions started in the same second would collide, and a session that
    is restarted must find its own file again.

    **It was the writing process's pid, and that was wrong in use** (found 2026-11-27). Every tool call runs
    in its own short-lived process, so a pid-named file was minted on each write and no later call could
    find it: six files accumulated in one clone in one day and the state was never read back once. The pid
    separated two sessions running in one clone, but a host that tells us nothing about the session cannot
    separate them anyway, and minting a file per call is strictly worse than sharing one. So with no id from
    the harness, every call in a clone uses `local`; two sessions there share a file, and the file's own
    `session` field says `local`, so a reader can see which case it is in.

    **That reasoning was right and its premise was wrong** (the phase's review, 2026-11-27): the host does
    export a session id, under `CLAUDE_CODE_SESSION_ID`, and the chain was reading a name nothing sets. With
    the right name read first, `local` is the last resort it was meant to be rather than the normal case.
    """
    # `CLAUDE_CODE_SESSION_ID` is what the harness actually exports; the chain read `CLAUDE_SESSION_ID`,
    # which nothing sets, and the test set that same wrong name itself, so it passed against no real host.
    # Found by the phase's review, 2026-11-27 — and it corrects the comment below: this host *does* tell us
    # the session, so `local` is the last resort and not the normal case.
    name = (given or os.environ.get("CLAUDE_CODE_SESSION_ID") or os.environ.get("CLAUDE_SESSION_ID")
            or os.environ.get("AGENT_SESSION_ID") or NOW_LOCAL_ID)
    safe = re.sub(r"[^A-Za-z0-9._-]", "-", name).strip("-")
    return safe[:64] or NOW_LOCAL_ID


def _pid_alive(pid: int) -> bool:
    """Whether `pid` is a process on this machine. A pid from another machine is meaningless, which is why a
    file also carries its last write: the age is what decides when the pid cannot be trusted."""
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:  # it exists and belongs to somebody else
        return True
    except OSError:
        return False
    return True


def now_read(path: Path) -> dict[str, str]:
    """A live-state file's fields. Unknown lines are kept out; a malformed file reads as empty rather than
    raising, because the hook that reads it must never be the thing that breaks a session start."""
    fields: dict[str, str] = {}
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return fields
    for line in text.splitlines():
        match = re.match(r"^-\s+\*\*(\w+):\*\*\s*(.*)$", line)
        if match and match.group(1) in NOW_FIELDS:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def now_is_active(fields: dict[str, str], now: datetime.datetime | None = None) -> bool:
    """Active while the recorded process runs here, else while the last write is under `NOW_STALE_MINUTES`
    old (`d-5ed7e8-e02834`)."""
    try:
        if _pid_alive(int(fields.get("pid", "0") or 0)):
            return True
    except ValueError:
        pass
    written = fields.get("written", "")
    try:
        when = datetime.datetime.fromisoformat(written)
    except ValueError:
        return False
    if when.tzinfo is None:
        when = when.replace(tzinfo=datetime.timezone.utc)
    moment = now or datetime.datetime.now(datetime.timezone.utc)
    return (moment - when).total_seconds() < NOW_STALE_MINUTES * 60


def now_render(fields: dict[str, str]) -> str:
    """The file's text: Markdown, fixed fields, nothing else. Read without interpretation by the hook and by
    `brief`, so the form is part of the contract and not a convenience."""
    lines = ["# The live state of one session", "",
             "Written by `bundle.py now --write`. Local to this machine, never tracked, never exported.", ""]
    lines += [f"- **{key}:** {fields.get(key, '')}" for key in NOW_FIELDS]
    return "\n".join(lines) + "\n"


def now_write(repo: Path, values: dict[str, str], session: str | None = None) -> tuple[Path, list[str]]:
    """Replace this session's live-state file atomically, and return it with any privacy warning.

    Refuses on a privacy FAIL over the free text (`d-5ed7e8-0ffe65`): this text is re-injected at every
    compaction, so a private term written here would be repeated for the rest of the session.
    """
    folder = _now_dir(repo)
    folder.mkdir(parents=True, exist_ok=True)
    sid = now_session_id(session)
    path = folder / f"{sid}.md"
    fields = now_read(path)
    fields.update({k: v for k, v in values.items() if v is not None})
    fields["session"] = sid
    fields["pid"] = str(os.getpid())
    fields["written"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    free = "\n".join(fields.get(key, "") for key in NOW_FREE_TEXT)
    warnings: list[str] = []
    if free.strip():
        probe = folder / f".{sid}.privacy"
        probe.write_text(free + "\n", encoding="utf-8")
        try:
            found = privacy_check(paths=[probe])
            if found.failures:  # a property, not a call
                raise RefusedError("now --write: the text would leak a private term; generalise it first: "
                                   + "; ".join(f"{f.rule}: {f.match}" for f in found.failures[:3]))
            warnings = [f"WARN {f.rule}: {f.match}" for f in found.warnings]
        finally:
            probe.unlink(missing_ok=True)

    temp = folder / f".{sid}.{os.getpid()}.tmp"  # written then renamed: a reader never sees half a file
    temp.write_text(now_render(fields), encoding="utf-8")
    temp.replace(path)
    return path, warnings


SECONDS_A_DAY = 24 * 60 * 60
NOW_SAID_KEEP_DAYS = 14  # a mark older than this belongs to a session nobody will resume
NOW_PARKED = " · "
NOW_BLOCKS = re.compile(r"\s*\(blocks:[^)]*\)\s*$")


def now_park(parked: str, question: str, blocks: str = "") -> str:
    """The `questions` field with one more parked question in it, each naming the task it blocks.

    A parked question is the whole point of a run that goes on without an answer (`d-5ed7e8-c8b0f1`): the
    task it blocks is recorded with it, because a question whose blocked task nobody wrote down stops the
    run from ever relaunching that task. One line, so the live state's one-field-per-line contract holds.
    """
    entry = question.strip().rstrip(";")
    if not entry:
        raise RefusedError("now --park: the question is empty")
    if NOW_PARKED.strip() in entry:
        # the field is one line and this is what separates its entries: a question holding it would be
        # split in two on the next read, and unparking either half would leave the other parked.
        raise RefusedError(f"now --park: a question may not contain {NOW_PARKED.strip()!r}; reword it")
    if blocks.strip():
        entry += f" (blocks: {blocks.strip()})"
    kept = [e for e in (parked or "").split(NOW_PARKED) if e.strip() and e.strip() != entry]
    return NOW_PARKED.join(kept + [entry])


def now_unpark(parked: str, text: str) -> tuple[str, int]:
    """(the field without the questions that text matches, how many went). Answering is what removes one.

    The match reads the **question** only, never its `(blocks: ...)` suffix: matching the whole entry made
    `unpark "3"` remove a question whose only link to 3 was the task it blocked, and `unpark "task 1"`
    remove the ones blocking tasks 10 and 12.
    """
    needle = text.strip().lower()
    if not needle:
        raise RefusedError("now --unpark: the text is empty")
    entries = [e.strip() for e in (parked or "").split(NOW_PARKED) if e.strip()]
    kept = [e for e in entries if needle not in NOW_BLOCKS.sub("", e).lower()]
    return NOW_PARKED.join(kept), len(entries) - len(kept)



# What a brief must carry that the live state cannot know, each as the text printed where the value is
# missing. The owner chose a composer over a gate (T14, 2026-11-27): `brief` never refuses, so the gap is
# the whole guard, and it is written to be read as an instruction rather than as a blank.
BRIEF_GAPS = {
    "task": "<< the task, in one line: what comes back, not how to get it >>",
    "why": "<< what the result is for and who uses it: a delegate that knows does better than one with a bare task >>",
    "done": "<< what done looks like, and when to stop and report instead of going on >>",
    "hard": "<< what makes it hard: the approach that looks right and is wrong, if there is one >>",
    "rules": "<< the rules that bind this session and must bind the delegate too: they do not carry over unless stated >>",
    "reads": "<< the files to read first, and why each one >>",
    "settled": "<< what is already settled, so it is not re-derived >>",
    "avoid": "<< what this delegate must not change: the files another lane holds >>",
    "scratch": "<< the scratch directory, outside the repository: everything written goes there >>",
    "price": "<< the estimate before launching: model, tokens, wall time >>",
    "report": "<< what comes back, in what form, what was verified apart from what was inferred, and where it looked when it found nothing; a large result to a file, its path returned >>",
}
BRIEF_ORDER = ("why", "done", "reads", "settled", "hard", "avoid", "rules", "scratch", "price", "report")
# `i-5ed7e8-c7e6b2`: a delegate does not load the standing rules unless the brief carries them, and twice a delegated
# draft shrank the release by moving text out of an original; one line, printed when the brief names `sources/`.
BRIEF_TWO_FORMS = ("Standing rule: compression is a build rule over the original; text is never moved or deleted "
                   "out of an original in `sources/` to shrink the release.")
BRIEF_LABELS = {"why": "What it serves", "done": "Done when", "hard": "What makes it hard",
                "rules": "Rules that carry over", "reads": "Read first", "settled": "Already settled", "avoid": "Do not touch",
                "scratch": "Scratch", "price": "Price", "report": "Report back"}


def brief_values(state: dict[str, str], given: dict[str, str]) -> dict[str, str]:
    """What each section of the brief says: what the session gave, else what the live state knows.

    The live state is this session's own record of where it is, so the fields a brief would otherwise be
    retyped from — the plan, the files in play, the last fact actually verified and the command that
    verified it — are taken from it rather than from memory, which is where they went wrong.
    """
    settled = state.get("verified", "").strip()
    command = state.get("command", "").strip()
    if settled and command:
        settled = f"{settled} — verified by `{command}`"
    found = {"reads": state.get("files", ""), "settled": settled, "scratch": state.get("scratch", "")}
    out = {}
    for key in ("task",) + BRIEF_ORDER:
        value = (given.get(key) or "").strip() or found.get(key, "").strip()
        out[key] = value or BRIEF_GAPS[key]
    return out


def brief_lines(repo: Path, given: dict[str, str], session: str | None = None) -> list[str]:
    """The brief itself, ready to paste into the call that launches the delegate.

    A missing live-state file is not an error: the session that most needs its brief composed for it is
    the one that never wrote its state, so everything it cannot fill becomes a gap and nothing raises.
    """
    state: dict[str, str] = {}
    try:
        state = now_read(_now_dir(repo) / f"{now_session_id(session)}.md")
    except (RefusedError, OSError, subprocess.CalledProcessError):
        pass
    values = brief_values(state, given)
    branch = (given.get("branch") or state.get("branch") or "").strip()
    plan = (given.get("plan") or state.get("plan") or "").strip()
    lines = [f"# Brief: {values['task']}", ""]
    if branch:
        lines.append(f"- **Branch:** {branch}")
    if plan:
        lines.append(f"- **Plan:** {plan}")
    lines += [f"- **{BRIEF_LABELS[key]}:** {values[key]}" for key in BRIEF_ORDER]
    if "sources/" in " ".join(str(v) for v in values.values()) + " " + (given.get("avoid") or ""):
        lines += ["", f"- **Standing rule:** {BRIEF_TWO_FORMS.removeprefix('Standing rule: ')}"]
    lines += ["", "Every `<< ... >>` above is a gap this session must fill before the delegate is launched, "
                  "or say in its place why it is empty. Nothing here is checked: the gap is the only guard."]
    return lines


def now_files(repo: Path) -> list[tuple[Path, dict[str, str]]]:
    folder = _now_dir(repo)
    if not folder.is_dir():
        return []
    return sorted(((p, now_read(p)) for p in folder.glob("*.md")), key=lambda pair: pair[0].name)


def now_lines(repo: Path, session: str | None = None, now: datetime.datetime | None = None) -> list[str]:
    """This session's state in full, then one line for each other active session, then the inactive ones with
    their age (`d-5ed7e8-eab6e7`, `d-5ed7e8-df8065`). Nothing is merged and nothing is removed."""
    sid = now_session_id(session)
    moment = now or datetime.datetime.now(datetime.timezone.utc)
    mine, others, idle = None, [], []
    for path, fields in now_files(repo):
        if path.stem == sid:
            mine = fields
        elif now_is_active(fields, moment):
            others.append(fields)
        else:
            idle.append((path, fields))
    lines: list[str] = []
    if mine:
        lines += [f"  . {key}: {mine.get(key, '')}" for key in NOW_FIELDS if mine.get(key)]
    else:
        lines.append(f"  . no live state written yet for session {sid}")
    for fields in others:
        lines.append(f"  . also active {fields.get('session', '?')}: {fields.get('task', '(no task)')} "
                     f"[{fields.get('branch', '?')}]")
    for path, fields in idle:
        try:
            when = datetime.datetime.fromisoformat(fields.get("written", ""))
            when = when.replace(tzinfo=when.tzinfo or datetime.timezone.utc)
            age = f"{(moment - when).days}d"
            old = (moment - when).days >= NOW_OLD_DAYS
        except ValueError:
            age, old = "unknown age", False
        mark = "!" if old else "."
        lines.append(f"  {mark} inactive {path.stem} ({age}): {fields.get('task', '(no task)')}"
                     + (f" - older than {NOW_OLD_DAYS} days; remove it yourself if it is done" if old else "")
                     + f" - adopt with `now --adopt {path.stem}`")
    return lines


def now_adopt(repo: Path, other: str, session: str | None = None) -> Path:
    """Take an ended session's state as this session's, explicitly and never by itself (`d-5ed7e8-df8065`).

    Refuses to adopt a session that is still active: two live sessions writing one state is the collision the
    one-file-per-session rule exists to prevent.
    """
    folder = _now_dir(repo)
    source = folder / f"{other}.md"
    if not source.is_file():
        raise RefusedError(f"now --adopt: no live state named {other} in {folder}")
    fields = now_read(source)
    if now_is_active(fields):
        raise RefusedError(f"now --adopt: session {other} is still active; its state is not yours to take")
    path, _ = now_write(repo, {k: v for k, v in fields.items() if k not in ("session", "pid", "written")},
                        session=session)
    source.unlink(missing_ok=True)
    return path


def now_done(repo: Path, session: str | None = None) -> Path | None:
    """Remove this session's file. `close` calls it after what is durable has moved into the hand-off."""
    path = _now_dir(repo) / f"{now_session_id(session)}.md"
    if not path.is_file():
        return None
    path.unlink()
    return path


def now_tracked(repo: Path) -> list[str]:
    """Any live-state file git tracks. It should be impossible, since the folder sits in the git directory; it
    is checked because a copy made by hand into the tree would travel, and this text never travels
    (`d-5ed7e8-0ffe65`)."""
    try:
        listed = git(repo, "ls-files", "-z", f"*{NOW_DIRNAME}/*.md")
    except (RefusedError, OSError, subprocess.CalledProcessError):
        return []
    return [name for name in listed.split("\0") if name]


# ---------------------------------------------------------------------------
# The compaction probe: what a summary carried, as a count rather than a reading
#
# The study of 2026-11-26 read five compactions by hand and reported what each lost
# (`meta/reviews/2026-11-26-context-and-compaction.md` §3). A reading does not repeat, and cannot say
# whether the hooks of T8 helped. This turns the same question into counts: of the things named in the
# window before a cut, how many does the summary still name?
#
# **It never prints anything it read.** A transcript holds the account's identity, a private repository's
# names and whatever was pasted into the session; the one safe output is numbers. Every function here
# returns counts, and the only strings it emits are its own labels (`d-5ed7e8-0b3eda`).

COMPACT_WINDOW = 120  # records before a cut that count as "in flight"; the summary is written from more
_PROBE_ID = re.compile(r"\b[dispr]-[0-9a-f]{6}(?:-[0-9a-f]{6})?\b")
_PROBE_PATH = re.compile(r"\b[\w.-]+/[\w./-]+\.\w{1,5}\b")
# The exact text of a failure is what the study saw reduced to a label four times in five.
_PROBE_FAILURE = re.compile(r"^.*(?:Traceback \(most recent|AssertionError|\bFAILED\b|  x |refused|Error:).*$", re.M)


def _probe_facts(text: str) -> dict[str, set[str]]:
    """The checkable things a piece of transcript names. Sets, so repetition does not inflate a count."""
    # No hash measure: any run of seven hex digits matches, and a window held two hundred of them against a
    # handful of real commits, so the rate measured the noise and not the summary.
    return {"ids": set(_PROBE_ID.findall(text)),
            "paths": set(_PROBE_PATH.findall(text)),
            "failures": {line.strip()[:160] for line in _PROBE_FAILURE.findall(text) if line.strip()}}


def _probe_records(path: Path) -> list[dict]:
    records = []
    for raw in path.read_text(encoding="utf-8", errors="replace").split("\n"):
        try:
            record = json.loads(raw)
        except json.JSONDecodeError:
            continue
        if isinstance(record, dict):
            records.append(record)
    return records


def _probe_text(record: dict) -> str:
    """Every string in one record, flattened. Crude on purpose: the probe counts what a reader would see,
    and a fact named inside a tool result counts as named."""
    out: list[str] = []
    def walk(value: object) -> None:
        if isinstance(value, str):
            out.append(value)
        elif isinstance(value, dict):
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)
    walk(record)
    return "\n".join(out)


def _is_summary(record: dict) -> bool:
    """The record that carries the summary itself. A compaction also writes a boundary record a few
    records earlier, which holds metadata and almost no text: counting that as a cut measured an empty
    string against the window and reported everything as lost."""
    return bool(record.get("isCompactSummary"))


def _is_boundary(record: dict) -> bool:
    return record.get("subtype") == "compact_boundary" or isinstance(record.get("compactMetadata"), dict)


def compaction_probe(paths: list[Path], window: int = COMPACT_WINDOW) -> list[dict[str, int]]:
    """One row per compaction found: how many facts in flight before the cut the summary still names.

    `kept` over `named` is the survival rate for each kind. `rereads` counts the files read after the cut
    that had already been read before it, which the study saw dominate the first reads after every cut.
    """
    rows = []
    for path in paths:
        records = _probe_records(path)
        cuts = [i for i, r in enumerate(records) if _is_summary(r)]
        bounds = [i for i, r in enumerate(records) if _is_boundary(r)]
        for n, cut in enumerate(cuts, 1):
            # The window ends at this cut's boundary record, so the summary's own text is never counted
            # as something that was "in flight" before it.
            edge = max((b for b in bounds if b < cut), default=cut)
            before = "\n".join(_probe_text(r) for r in records[max(0, edge - window):edge])
            summary = _probe_text(records[cut])
            after = "\n".join(_probe_text(r) for r in records[cut + 1:cut + 1 + window])
            named, kept = _probe_facts(before), _probe_facts(summary)
            read_before = _probe_facts(before)["paths"]
            read_after = _probe_facts(after)["paths"]
            row = {"cut": n, "window": window}
            for kind in ("ids", "paths", "failures"):
                row[f"{kind}_named"] = len(named[kind])
                row[f"{kind}_kept"] = len(named[kind] & kept[kind])
            row["rereads"] = len(read_before & read_after)
            row["after_files"] = len(read_after)
            rows.append(row)
    return rows


def compaction_lines(rows: list[dict[str, int]]) -> list[str]:
    """The probe's report. Counts only: nothing read from a transcript is ever printed."""
    if not rows:
        return ["  . no compaction found in these transcripts"]
    lines = ["  cut | record ids | paths | exact failure text | files re-read after"]
    totals = {k: 0 for k in ("ids_named", "ids_kept", "paths_named", "paths_kept",
                             "failures_named", "failures_kept", "rereads", "after_files")}
    for row in rows:
        for key in totals:
            totals[key] += row[key]
        lines.append(f"  {row['cut']:>3} | {row['ids_kept']:>3}/{row['ids_named']:<4} "
                     f"| {row['paths_kept']:>3}/{row['paths_named']:<4} "
                     f"| {row['failures_kept']:>3}/{row['failures_named']:<4} "
                     f"| {row['rereads']}/{row['after_files']}")
    def rate(kept: str, named: str) -> str:
        return f"{100 * totals[kept] // totals[named]}%" if totals[named] else "n/a"
    lines.append(f"  kept over {len(rows)} compactions: record ids {rate('ids_kept', 'ids_named')}, "
                 f"paths {rate('paths_kept', 'paths_named')}, "
                 f"exact failure text {rate('failures_kept', 'failures_named')}; "
                 f"files re-read after a cut {rate('rereads', 'after_files')}")
    return lines


# --- lanes: a plan declares each part's files, and no two parts write the same one (`d-5ed7e8-8e7d36`).
# A rule written alone was forgotten four times in one carrier, so it is a command rather than a sentence.

LANES_FENCE = re.compile(r"```toml\n# lanes\n(.*?)```", re.S)
# Every lane runs the build, so the generated release overlaps on every run. Failing on it would make the
# check fire each time it is used, which is how a check teaches its reader to ignore it: it is noted instead.
LANES_GENERATED = (".agents/",)


# --- a plan that measures itself (`d-5ed7e8-d4c952`). The ratio is read from the plan's own Est./Actual
# columns and **never written back over an estimate**: an estimate rewritten mid-run makes the table predict
# well and stop recording what was predicted, which is the one honest comparison the project has.

@dataclasses.dataclass(frozen=True)
class PlanCalibration:
    pairs: int
    ratio: float | None
    remaining_estimate: float
    remaining_projected: float | None
    rows: int


def _plan_number(cell: str) -> float | None:
    """A measured cell, or None. A cell may hold a word ("with 7", "—"): it is skipped, not guessed at."""
    text = cell.strip().replace(",", "")
    try:
        return float(text)
    except ValueError:
        return None


PLAN_TASKS_HEADING = re.compile(r"#+\s*Tasks\b", re.IGNORECASE)


def _plan_estimate_column(cells: list[str]) -> int | None:
    """The index of a tasks table's `Est.` column, found by name rather than by position. A template
    change that adds a column before it moves it, and a reader pinned to the position then finds no
    table at all and reports zero rows with exit 0 — a silence that reads like a plan with no actuals
    (offered by a carrier on 2026-12-09, confirmed against the template)."""
    for i in range(len(cells) - 1):
        if cells[i].lower().startswith("est.") and cells[i + 1].lower().startswith("actual"):
            return i
    return None


def plan_calibration(plan: Path) -> PlanCalibration:
    """Actual against estimate over a plan's finished rows, and what that says about what has not started."""
    ratios: list[float] = []
    remaining = 0.0
    rows = 0
    # Only the Tasks table. Reading columns five and six of every table in the file made a cost ledger —
    # which a plan is required to keep — report its Total and Remaining as finished tasks (the phase's
    # review, 2026-11-27). The header is what says which table this is, so it is tracked.
    # A plan may hold several tasks groups (`## Tasks: <group>` in the template), and each group's FIRST table is
    # its tasks table. The section says which: the `Cost ledger` a plan is required to keep names the same two
    # columns and is not tasks, and nor is a second table inside a tasks section. Over three review rounds on
    # 2026-12-23 each of those was read as finished tasks, and so, briefly, was only the first group's rows.
    estimate_at: int | None = None
    in_tasks_section, done_here = False, False
    for line in plan.read_text(encoding="utf-8").split("\n"):
        if line.startswith("#"):
            in_tasks_section = bool(PLAN_TASKS_HEADING.match(line))
            estimate_at, done_here = None, False
            continue
        if line.strip() and not line.startswith(("|", "<!--")):
            estimate_at, done_here = None, done_here or estimate_at is not None
            continue
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        header = _plan_estimate_column(cells)
        if header is not None:
            estimate_at = None if done_here or not in_tasks_section else header
            continue
        if cells and cells[0].startswith("-") or TABLE_SEPARATOR.match(line.strip()):
            continue
        if estimate_at is None or len(cells) <= estimate_at + 1 or cells[0].lower() in {"#", "id"}:
            continue
        estimate, actual = _plan_number(cells[estimate_at]), _plan_number(cells[estimate_at + 1])
        if estimate is None or estimate <= 0:
            continue
        rows += 1
        if actual is None:
            remaining += estimate
        else:
            ratios.append(actual / estimate)
    ratio = sum(ratios) / len(ratios) if ratios else None
    return PlanCalibration(pairs=len(ratios), ratio=ratio, remaining_estimate=remaining,
                           remaining_projected=remaining * ratio if ratio is not None else None, rows=rows)


def plan_calibrate_lines(plan: Path) -> tuple[list[str], int]:
    found = plan_calibration(plan)
    lines = [f"plan: {plan.name}, {found.rows} tasks with an estimate"]
    if found.ratio is None:
        lines.append("  no finished task has an actual beside its estimate yet, so nothing is projected")
    else:
        lines.append(f"  measured: actual is {found.ratio:.2f} of estimate over {found.pairs} finished tasks")
        lines.append(f"  not started: {found.remaining_estimate:.0f} estimated, "
                     f"{found.remaining_projected:.0f} at the measured ratio")
    lines.append("  not written into the plan: an estimate stays as it was made, so the comparison stands as it was made")
    return (lines, 0)


def lanes_declared(text: str) -> dict[str, dict]:
    """The lanes a plan declares: a fenced TOML block whose first line is `# lanes`, one table per lane
    with its `branch` and its `files` globs. No block means no declaration, which the caller reports."""
    found = LANES_FENCE.search(text)
    if not found:
        return {}
    try:
        data = tomllib.loads(found.group(1))
    except tomllib.TOMLDecodeError as bad:
        # `Refusal` is not the class; it is `RefusedError`, and this was the parser's only error path, so a
        # malformed block raised a NameError that took the whole close down with it — every other step run
        # and its result lost. Found by the phase's review, 2026-11-27.
        raise RefusedError(f"the plan's lanes block is not TOML: {bad}") from bad
    return {name: table for name, table in data.items() if isinstance(table, dict)}


def _lane_changes(repo: Path, branch: str, base: str) -> list[str]:
    listed = git(repo, "diff", "--name-only", f"{base}...{branch}")
    return [line for line in listed.split("\n") if line.strip()]


def lanes_findings(repo: Path, lanes: dict[str, dict], base: str) -> list[str]:
    """Each lane's changed files against its own declaration and against the other lanes'."""
    findings: list[str] = []
    changed: dict[str, list[str]] = {}
    for name, table in lanes.items():
        branch = str(table.get("branch") or name)
        globs = [str(g) for g in table.get("files") or []]
        try:
            files = _lane_changes(repo, branch, base)
        except (subprocess.CalledProcessError, OSError) as bad:
            findings.append(f"lane {name}: its branch `{branch}` cannot be read here ({bad.__class__.__name__}); "
                            f"a lane not on this machine is not checked")
            continue
        changed[name] = files
        for path in files:
            if path.startswith(LANES_GENERATED):
                continue
            # `fnmatch` lets `*` cross a path separator, so `tools/*.py` also matches `tools/sub/x.py`.
            # The declaration is a guard against a lane straying into another's area, not a path grammar,
            # and a looser match errs toward passing a file the lane legitimately owns.
            if not any(fnmatch.fnmatch(path, g) for g in globs):
                findings.append(f"lane {name}: changed `{path}`, which none of the files it declares "
                                f"({', '.join(globs) or 'none'}) matches")
    seen: dict[str, list[str]] = {}
    for name, files in changed.items():
        for path in files:
            if not path.startswith(LANES_GENERATED):
                seen.setdefault(path, []).append(name)
    # An overlap is sometimes deliberate — two parts that both append to one record. It is declared in the
    # plan, with the lane that shares it, the way a privacy allowance is declared on its line: an exception
    # written where the plan is reviewed, never one that lives only in the controller's head.
    shared = {str(path) for table in lanes.values() for path in table.get("shared") or []}
    for path, names in seen.items():
        if len(names) > 1 and path not in shared:
            findings.append(f"`{path}` was changed by lanes {' and '.join(sorted(names))}: two parts write one file")
    return findings


def lanes_plan(repo: Path) -> Path | None:
    """The plan a close checks the lanes of: the one this session's live state names. A session that
    declared no plan has no lanes to check, and says so rather than guessing among the plans on disk."""
    # `now_read` takes the file, not the session: a smoke test caught this, the unit test having passed the
    # plan in explicitly and never reached here. A path this function cannot read is no plan, not a crash.
    # `_now_dir` runs git, which fails where there is no repository: a close must degrade step by step, so
    # anything unreadable here is "no plan declared" and the close goes on, as every other step does.
    try:
        state = now_read(_now_dir(repo) / f"{now_session_id()}.md")
    except (subprocess.CalledProcessError, OSError):
        return None
    named = (state or {}).get("plan") or ""
    if not named:
        return None
    path = repo / named
    return path if path.is_file() else None


def lanes_step(repo: Path, base: str | None, plan: Path | None) -> CloseStep:
    """`lanes check` as a step of the close. A rule written alone was forgotten four times in one carrier,
    so it runs with the other deterministic checks rather than when someone remembers it."""
    if plan is None:
        return CloseStep("lanes", False, ("this session's live state names no plan, so no lanes are declared",))
    if not base:
        return CloseStep("lanes", False, ("no base given",))
    # A step reports; it never takes the close down. A malformed plan is this step's finding, not a traceback
    # that loses the seven steps that already ran.
    try:
        lanes = lanes_declared(plan.read_text(encoding="utf-8"))
        if not lanes:
            return CloseStep("lanes", False, (f"{plan.name} declares no lanes",))
        findings = lanes_findings(repo, lanes, base)
    except (RefusedError, OSError, UnicodeDecodeError, subprocess.CalledProcessError) as bad:
        return CloseStep("lanes", True, (f"{plan.name}: the plan's lanes could not be read: {bad}",))
    return CloseStep("lanes", bool(findings), tuple(findings) or (f"{len(lanes)} lanes, each inside its own files",))


def lanes_lines(repo: Path, plan: Path, base: str) -> tuple[list[str], int]:
    lanes = lanes_declared(plan.read_text(encoding="utf-8"))
    if not lanes:
        return ([f"lanes: {plan} declares no lanes; a plan with parts declares each part's files"], 0)
    findings = lanes_findings(repo, lanes, base)
    lines = [f"  x {finding}" for finding in findings]
    lines.append(f"lanes over {len(lanes)} lanes from {base}: "
                 + (f"{len(findings)} overlaps or strays" if findings else "each inside its own files"))
    return (lines, 1 if findings else 0)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bundle.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")
    p = sub.add_parser("verify", help="everything a carrier's gate fails on (exit 1)")
    p.add_argument("tree", nargs="?", default=str(OWN_BUNDLE))
    p.add_argument("--check", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--release", action="store_true", help="the tree is a release as it arrives: no carrier file, no proposals")
    p = sub.add_parser("check-local", help="the carrier changed only what it owns (exit 1)")
    p.add_argument("repos", nargs="*")
    p = sub.add_parser("carrier-id", help="a repository's stored random id; --mint writes one where there is none")
    p.add_argument("repo", nargs="?", default=str(OWN_REPO))
    p.add_argument("--mint", action="store_true", help=f"write a new random id into .agents/{CARRIER_FILE}; refused if one is stored")
    p.add_argument("--upstream", help="with --mint: the id of the repository this one takes releases from "
                                      "(default: the home the release's README names)")
    p = sub.add_parser("id", help="a record id: decision, roadmap item or session entry (d|i|s TEXT...)")
    p.add_argument("kind", choices=list(RECORD_KINDS))
    p.add_argument("parts", nargs="+", metavar="TEXT")
    p.add_argument("--repo", help="the carrier the record belongs to, by its stored id (default: this tool's repository)")
    p = sub.add_parser("ids", help="record ids in files: malformed or defined twice (exit 1), defined under another carrier's id (warned)")
    p.add_argument("files", nargs="+", metavar="FILE")
    p.add_argument("--carrier", metavar="REPO", help="the carrier whose prefix a definition should carry (default: this tool's repository, if it stores an id)")
    p = sub.add_parser("decisions", help="a decisions log: status, supersession both ways, a person over an agent (exit 1); "
                       "proposed rows, unconfirmed reasons and dead enforcers (warned)")
    p.add_argument("files", nargs="+", metavar="FILE")
    p.add_argument("--migrate", action="store_true", help="add the Status column to a four-column log, each row "
                   "`accepted recorded <date>` from the commit that wrote it; prints what it would change")
    p.add_argument("--write", action="store_true", help="with --migrate: write the files")
    p = sub.add_parser("privacy", help="nothing that identifies a private repository, its people or its infrastructure (exit 1 on a FAIL)",
                       description="Checks the tree against this machine's own `private-terms.txt`, which is never "
                                   "committed, and against generic patterns: addresses, home paths, forge URLs, "
                                   "currency amounts, time-zone offsets, pinned versions, chosen ids, code identifiers "
                                   "in evidence, and a record id beside a domain noun. The override is a "
                                   "`privacy-allow: <reason>` marker on the line, written when the user explicitly "
                                   "says so; an agent may answer a WARN, never a FAIL, with "
                                   "`privacy-allow: agent: <reason>`. Every run lists every allowance, an agent's "
                                   "marked, so none is silent.")
    p.add_argument("tree", nargs="?", default=str(OWN_BUNDLE), help="the bundle whose files are read")
    p.add_argument("--paths", nargs="+", metavar="FILE", help="read these files instead of the tree, anywhere (a repository's README, a staged file)")
    p.add_argument("--terms", metavar="FILE", help="the private terms file (default: $XDG_CONFIG_HOME or ~/.config, agent-guides/private-terms.txt)")
    p.add_argument("--commits", metavar="RANGE", help="read the messages of a git range and the lines its commits add instead "
                   "(`@{u}..HEAD`; words separated by spaces, as `git rev-list` takes them): what a push publishes")
    p.add_argument("--tracked", action="store_true", help="read every file git tracks in --repo but the bundle's "
                   "`.agents/`, which the tree run reads: whatever is published, with no list to keep")
    p.add_argument("--repo", default=str(OWN_REPO), help="with --commits or --tracked: the repository (default: this tool's)")
    p.add_argument("--baseline", metavar="FILE", help="with --tracked: the ratchet's fingerprints; a warning they hold is "
                   "counted, a new one is printed and fails (exit 1), and a fingerprint no longer found is reported stale")
    p.add_argument("--write-baseline", action="store_true", help="with --baseline: create it when absent; afterwards only "
                   "remove its stale fingerprints, never add one (a new warning is reworded, or allowed on its line)")
    p = sub.add_parser("trailers", help="no commit message in a range credits an assistant (exit 1)")
    p.add_argument("range", nargs="*", metavar="RANGE", help="a git range, as `git log` takes it, options included "
                   "(`--all`, `main..feature`, `HEAD --not --remotes`), in one argument or several "
                   f"(default: @{{u}}..HEAD; with no upstream, the commits on no remote; with no remote at all, "
                   f"the last {TRAILER_DEFAULT} commits)")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--message", metavar="FILE", help="read one message from a file instead of a range: an annotated "
                   "tag's, which a push publishes too")
    p = sub.add_parser("report", help="files, bytes and estimated tokens per folder and per session type")
    p.add_argument("tree", nargs="?", default=str(OWN_BUNDLE))
    p.add_argument("--json", action="store_true", help="the report as JSON instead of markdown tables")
    p.add_argument("--check", action="store_true", help="also fail (exit 1) when a static budget is crossed")
    p = sub.add_parser("changelog", help="the CHANGELOG sections newer than a version")
    p.add_argument("--since", required=True, metavar="X.Y.Z")
    p.add_argument("tree", nargs="?", default=str(OWN_BUNDLE))
    p = sub.add_parser("home", help="the home this release came from, its parent tag, this carrier's lineage, what waits in proposals/ and incoming/ (read-only)")
    p.add_argument("tree", nargs="?", default=str(OWN_BUNDLE))
    p = sub.add_parser("usage", help="consented usage data, local only: " + " | ".join(USAGE_ACTIONS))
    p.add_argument("action", choices=USAGE_ACTIONS)
    p.add_argument("rest", nargs="*", help="set: level L | CATEGORY on|off | retention DAYS; add: CATEGORY [k=v...] (without fields, lists them); use: ID; forget: [CATEGORY]; measure: [QUESTION [--raw] [--record FILE [--approve]] | ID into|withhold RECORD]")
    p.add_argument("--json", help="add: the fields as one JSON object")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--memory", help="brief: the assistant's memory folder")
    p.add_argument("--raw", action="store_true", help="measure: also the exact counts, for this machine's owner only, never for a record")
    p.add_argument("--record", help="measure: the one record the figure would enter; nothing is written without --approve")
    p.add_argument("--approve", action="store_true", help="measure: the owner's approval to append the generalised sentence to --record, that record only")
    p = sub.add_parser("export", help="this bundle's shipped files and SHA256SUMS into a new folder (or, with --replace, over an older release): a release as it travels")
    p.add_argument("dest")
    p.add_argument("--tree", default=str(OWN_BUNDLE))
    p.add_argument("--replace", action="store_true", help="dest holds an older release: replace it, keeping the carrier's own files; refused if it holds anything else")
    p = sub.add_parser("propose", help="write one proposal to the bundle into proposals/, under this carrier's id")
    p.add_argument("--kind", required=True, choices=list(PROPOSAL_KINDS))
    p.add_argument("--target", required=True, help="the slug of the note, candidate or method file it concerns (a new slug for a new learning)")
    p.add_argument("--topic", default="", help="optional: a slug for which part of the target it concerns, so the home "
                   "groups proposals to one method file by topic")
    p.add_argument("--claim", help="the claim in one paragraph, with no project noun; for an experiment, what was run")
    p.add_argument("--evidence", help="the occurrence and the literature, generalised; for an experiment, the result")
    p.add_argument("--from", dest="body", metavar="FILE", help="the claim and the evidence from a file, as a proposal's body: the claim, "
                   "then `## Evidence` (`## Result` for an experiment). Safer than --claim and --evidence for text a shell would "
                   "reinterpret, such as backticks; `-` reads standard input")
    p.add_argument("--action", default="new", choices=list(PROPOSAL_ACTIONS), help="knowledge and method: a new learning, or one that extends or overlaps the target")
    p.add_argument("--lacks", default="nothing", help="knowledge and method: what admission still needs, or `refused: <reason>`")
    p.add_argument("--verdict", default="", help="experiment: confirms, moves the boundary or falsifies")
    p.add_argument("--where", default="", help="experiment: the repository by its mechanism, never by name")
    p.add_argument("--seen", default="", help="the date it was seen or run, YYYY-MM-DD (default: today)")
    p.add_argument("--tree", default=str(OWN_BUNDLE))
    p = sub.add_parser("proposals", help="this carrier's proposals and what the home received; --prune, --pack, --from-outbox")
    p.add_argument("tree", nargs="?", default=str(OWN_BUNDLE))
    action = p.add_mutually_exclusive_group()
    action.add_argument("--prune", action="store_true", help="remove the proposals the release lists as received")
    action.add_argument("--pack", metavar="FILE", help="write them into one tar file, for a home that cannot open this repository")
    action.add_argument("--from-outbox", action="store_true", help="convert the outbox of 0.0.22 and 0.0.23 into proposals, then remove it")
    p = sub.add_parser("prune", help="this repository's records that rules say may leave, listed; nothing is deleted")
    p.add_argument("--repo", default=str(OWN_REPO))
    p = sub.add_parser("activate", help="bring the release this repository received into use: what needs no judgement, "
                                        "run; what is left, printed; --done records it")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--done", action="store_true", help="record `activated` in the carrier file, once the bundle verifies")
    p = sub.add_parser("install-skills", help="the bundle's skills merged with each LOCAL.md into the assistant's skill folder; --check")
    p.add_argument("names", nargs="*", metavar="NAME", help="the skills to install (default: every one the bundle ships)")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--bundle", default=str(OWN_BUNDLE))
    p.add_argument("--check", action="store_true", help="install nothing; fail (exit 1) when an installed skill is stale or edited")
    p.add_argument("--force", action="store_true", help="overwrite a SKILL.md the repository wrote, or one edited under its banner, once its rules are in LOCAL.md")
    p = sub.add_parser("surfaces", help="Cursor's and Copilot's copies of what Claude Code reads (rules, subagents, a pointer); "
                                        "experimental; --write")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--only", nargs="+", choices=SURFACE_KINDS, help="these assistants (default: the carrier file's `surfaces`)")
    p.add_argument("--write", action="store_true", help="write the copies and remove those whose source is gone")
    p.add_argument("--force", action="store_true", help="overwrite a file written by hand at a copy's path")
    p = sub.add_parser("new", help="a record skeleton with its minted id: `new entry TITLE...` for the changelog")
    p.add_argument("kind", choices=["entry"])
    p.add_argument("parts", nargs="+", metavar="TITLE")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--log", help="the changelog (default: the carrier file's `log`, else REPO/.claude/logs/agent-changelog.md); its own format wins, "
                   "and the method's fields it lacks are appended, marked")
    p.add_argument("--bundle", default=str(OWN_BUNDLE), help="the bundle whose method's entry format is read")
    p.add_argument("--write", action="store_true", help="insert it above the newest entry instead of printing it")
    p.add_argument("--date", default="", help="YYYY-MM-DD (default: today)")
    sub.add_parser("research-hook", help="the researcher agent's PreToolUse hook: one call on stdin; exit 2 refuses it")
    p = sub.add_parser("shell-check", help="under zsh, a variable assigned words with spaces and expanded unquoted in "
                       "the same command (exit 1); --hook: the command hook's payload on stdin, exit 2 refuses it")
    p.add_argument("command_words", nargs="*", metavar="CMD", help="the command, after `--`")
    p.add_argument("--shell", help="the shell the command runs in (default: $CLAUDE_CODE_SHELL, else $SHELL); "
                                   "anything but zsh passes")
    p.add_argument("--hook", action="store_true", help="read a PreToolUse payload on stdin instead of CMD")
    p = sub.add_parser("lanes", help="a plan's parts against what each one changed: a file outside a lane's "
                       "declaration, or one two lanes both wrote (exit 1 on either)")
    p.add_argument("lanes_action", choices=["check"], metavar="check")
    p.add_argument("plan", type=Path, help="the plan that declares the lanes")
    p.add_argument("--base", required=True, help="the commit every lane branched from")
    p.add_argument("--repo", default=str(OWN_REPO))
    p = sub.add_parser("lookup", help="the index's rows a change matches, from its words, files or diff; nothing when none")
    p.add_argument("words", nargs="*", help="what the change does, in words")
    p.add_argument("--files", nargs="*", type=Path, help="files the change will touch")
    p.add_argument("--diff", nargs="?", const="", metavar="RANGE", help="the working diff, or `git diff RANGE`")
    p.add_argument("--top", type=int, default=3)
    p.add_argument("--cards", action="store_true", help="also print each card's Not when and Check")
    p.add_argument("--bundle", default=str(OWN_BUNDLE))
    p = sub.add_parser("prefs", help="the owner's language preferences: show them, or set one (d-5ed7e8-3e4701)",
                       description="conversation and questions are stored per machine, outside every repository; "
                                   "documentation in this repository's .agents/carrier.toml. A value is a language tag "
                                   "(en, es, pt-BR) or a language's name.")
    p.add_argument("action", choices=["show", "set"])
    p.add_argument("key", nargs="?", choices=sorted([*PREF_KEYS, *SWITCH_KEYS]))
    p.add_argument("value", nargs="?")
    p.add_argument("--repo", default=".")
    p = sub.add_parser("secret", help="a secret used, never seen: keys, ask, rm, mv, run SOURCE... -- CMD",
                       description=SECRET_USAGE)
    p.add_argument("words", nargs=argparse.REMAINDER, help="read by `secret_main`, never by argparse")
    p = sub.add_parser("hook", help="an automatic trigger: reads the host's event as JSON on stdin, prints what the session should hear",
                       description="The processes that run themselves (d-5ed7e8-4cec8e): session-start states the "
                                   "situation, prompt offers the bundle's rows for the request, after-edit runs the "
                                   "checks on the edited file (privacy only on what leaves a private carrier), stop "
                                   "runs the close's quick checks once and warns, never blocking. Each "
                                   "informs, is quiet with nothing to say, and prints at most HOOK_BUDGET characters. "
                                   "guard (PreToolUse on Bash) refuses or asks before the acts meta/blocks.md names. "
                                   "delegate (PreToolUse on Agent|Task, SubagentStart, SubagentStop) refuses a launch "
                                   "past carrier.toml [delegates] at_once, and passes whatever it cannot read. "
                                   "redact (PostToolUse on Bash) replaces the values of the secret sources the "
                                   "session used, and their encodings, in what a command printed (best effort).")
    p.add_argument("event", choices=sorted(HOOKS))
    p.add_argument("--spare", action="store_true", help="run as the guard's spare copy: the repository's own tool could not start")
    p.add_argument("--from-plugin", action="store_true",
                   help="run as the core plugin's copy; without it, the project's copy stays silent where the enabled "
                        "plugin runs the same hook on the same event")
    p.add_argument("--repo", default=".", help="the repository (default: the working directory)")
    p = sub.add_parser("close", help="the close's deterministic checks in one command: verify, trailers, ids, decisions, docs-drift, memory, machines, "
                       "red-check (exit 1 on any)")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--base", help="the session's first commit's parent: trailers, docs-drift and red-check read BASE..HEAD")
    p = sub.add_parser("red-check", help="each fix commit touching code: its new or changed tests fail on its parent and pass "
                       "on it, or it says `Red: none, <reason>` (exit 1 on a failure); the carrier file's [red_check]")
    p.add_argument("range", metavar="RANGE", help="the commits to judge, as BASE..HEAD")
    p.add_argument("--repo", default=str(OWN_REPO))
    p = sub.add_parser("docs-drift", help="documents left stale by a change, from the carrier's docs-map.toml (exit 1 on a blocking rule)")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true", help="warn on the staged changes (a pre-commit hook)")
    mode.add_argument("--range", metavar="BASE..HEAD", help="fail a blocking rule unless a commit says docs-unchanged: <reason>")
    mode.add_argument("--map", action="store_true", help="the map itself: documents exist, globs match, reasons given")
    mode.add_argument("--refs", action="store_true", help="links and backticked paths in mapped documents exist")
    mode.add_argument("--report", action="store_true", help="triggers, escapes and their rate, stale documents, suggested pairs")
    p.add_argument("--since", default="7d", help="with --report: a window such as 7d")
    p.add_argument("--repo", default=str(OWN_REPO))
    p = sub.add_parser("count", help="entries mentioning a symptom, not incidents; a line repeated word for word is flagged, never subtracted")
    p.add_argument("symptom")
    p.add_argument("files", nargs="*", metavar="FILE", help="default: the carrier file's `log`, else this repository's .claude/logs/agent-changelog.md")
    p = sub.add_parser("docs", help="fingerprint OLD NEW (or --rev REV FILE): what carries meaning, before and after an edit; "
                       "lint FILE...: the mechanical rules. Standard library only; exit 1 on a difference or a problem")
    p.add_argument("action", choices=("fingerprint", "lint"))
    p.add_argument("files", nargs="+")
    p.add_argument("--rev", help="fingerprint: compare FILE with its text at this git revision")
    p = sub.add_parser("plan", help="plan page: a plan file's fixed sections (method/templates/plan.md) rendered as a page on "
                       "the shipped template, standard library only; exit 1 while a section is missing or a placeholder left. "
                       "plan calibrate: the ratio of actual to estimate over its finished rows, and what that says about what "
                       "has not started; it writes nothing")
    p.add_argument("action", choices=("page", "calibrate"))
    p.add_argument("file")
    p.add_argument("--out", help="the page to write (default: standard output); keep it outside the repository")
    p.add_argument("--template", help="another page template with {{title}}, {{lead}} and {{body}}")
    p.add_argument("--lang", default="en", help="the page's language tag (default en)")
    p.add_argument("--body", action="store_true", help="plan page: write the body alone, styles and markup with no document "
                   "skeleton (no doctype, html, head or title): the form a publishing tool that wraps the page itself wants; "
                   "the default is the whole document, for a file opened in a browser")
    p = sub.add_parser("decide", help="decide page: a decision written to method/templates/decision.md rendered as a "
                       "page on the shipped template, the plain paragraph first, each option at the same fidelity with "
                       "its before and after, and every column of comparable figures drawn as bars; standard library "
                       "only; exit 1 while a section is missing, an option stands alone or a placeholder is left")
    p.add_argument("action", choices=("page",))
    p.add_argument("file")
    p.add_argument("--out", help="the page to write (default: standard output); keep it outside the repository")
    p.add_argument("--template", help="another page template with {{title}}, {{lead}} and {{body}}")
    p.add_argument("--lang", default="en", help="the page's language tag (default en)")
    p = sub.add_parser("spec", help="a spec in shape B (method/templates/spec.md): sections, requirement ids, decisions that "
                       "exist, scenarios, links; an open marker blocks the plan (exit 1)")
    p.add_argument("file")
    p.add_argument("--decisions", help="the decisions log (default: decisions.md beside the spec)")
    p.add_argument("--plan", help="a plan whose tasks must cite every requirement, and only those")
    p = sub.add_parser("machine", help="the machine register: this machine's random id (--mint once), its row (--write), "
                       "the register's check (--check); names and paths never written")
    p.add_argument("--mint", action="store_true", help="mint this machine's id, outside every repository")
    p.add_argument("--write", action="store_true", help="write or replace this machine's row from the local manifest")
    p.add_argument("--waits", help="with --write: what waits on this machine, naming no carrier and no path")
    p.add_argument("--check", action="store_true", help="check every row of the register (exit 1 on any problem)")
    p.add_argument("--file", default=MACHINE_REGISTER, help=f"the register, relative to --repo (default {MACHINE_REGISTER})")
    p.add_argument("--repo", default=".")
    p = sub.add_parser("brief", help="the brief a delegated agent receives, composed from this session's live state")
    p.add_argument("--task", help="the task, in one line: what comes back, not how to get it")
    p.add_argument("--why", help="what the result is for and who uses it")
    p.add_argument("--done", help="what done looks like, and when to stop and report")
    p.add_argument("--hard", help="what makes the task hard: the approach that looks right and is wrong")
    p.add_argument("--rules", help="the rules that bind this session and must bind the delegate too")
    p.add_argument("--reads", help="the files the delegate reads first, and why each one")
    p.add_argument("--settled", help="what is already settled, so the delegate does not re-derive it")
    p.add_argument("--avoid", help="what this delegate must not change")
    p.add_argument("--scratch", help="the scratch directory, outside the repository")
    p.add_argument("--price", help="the estimate before launching: model, tokens, wall time")
    p.add_argument("--report", help="what comes back, and in what form")
    p.add_argument("--session", help="read another session's live state instead of this one's")
    p.add_argument("--repo", default=".", help="the repository (default: the working directory)")
    p = sub.add_parser("now", help="the live state of this session: what only the agent knows, in a file a compaction cannot lose")
    p.add_argument("--write", action="store_true", help="write or replace this session's state from the options below")
    p.add_argument("--task", help="the step running now, in one line")
    p.add_argument("--plan", help="the plan this work follows, repository-relative")
    p.add_argument("--branch", help="the branch being written (default: the repository's current branch)")
    p.add_argument("--files", help="the files in play and why, repository-relative")
    p.add_argument("--scratch", help="scratch paths, written as $TMPDIR/... and never as a home path")
    p.add_argument("--verified", help="the last fact actually verified")
    # not `--command`: the subparsers' own dest is `command`, and an option of that name silently erases the
    # subcommand, leaving a namespace that parses and then dispatches to nothing
    p.add_argument("--cmd", dest="verified_command", help="the command that verified it")
    p.add_argument("--questions", help="the ids of the questions still open")
    p.add_argument("--park", metavar="QUESTION",
                   help="park one question the run could not answer, keeping the others; with --blocks, the task it stops")
    p.add_argument("--blocks", metavar="TASK", default="",
                   help="with --park: the task that waits on this question's answer")
    p.add_argument("--unpark", metavar="TEXT", help="remove every parked question whose text contains TEXT (it was answered)")
    p.add_argument("--delegates", help="each delegate still out: task, scratch, last message, what closes it")
    p.add_argument("--failure", help="an open failure's exact text")
    p.add_argument("--adopt", metavar="ID", help="take an ended session's state as this one's; never automatic")
    p.add_argument("--done", action="store_true", help="remove this session's state (what `close` runs)")
    p.add_argument("--session", help="the session id (default: the harness's)")
    p.add_argument("--repo", default=".")
    p = sub.add_parser("schedule", help="the daily plugin update on this machine: launchd on macOS, cron elsewhere; "
                       "writes in no repository")
    which = p.add_mutually_exclusive_group(required=True)
    which.add_argument("--install", dest="schedule_action", action="store_const", const="install",
                       help="write and load the job (again replaces it)")
    which.add_argument("--remove", dest="schedule_action", action="store_const", const="remove",
                       help="unload and delete the job; the log is kept")
    which.add_argument("--status", dest="schedule_action", action="store_const", const="status",
                       help="whether it is installed, and the log's last line")
    p = sub.add_parser("compaction", help="what each compaction's summary still named, as counts; reads local "
                       "transcripts and prints no text from them")
    p.add_argument("dirs", nargs="*", metavar="PROJECT_DIR",
                   help="transcript folders (default: REPO's in ~/.claude/projects, and its worktrees')")
    p.add_argument("--window", type=int, default=COMPACT_WINDOW, metavar="N",
                   help=f"records each side of a cut that count as in flight (default {COMPACT_WINDOW})")
    p.add_argument("--all-projects", action="store_true",
                   help="every carrier's transcripts this machine lists (the home's included), instead of REPO's")
    p.add_argument("--repo", default=str(OWN_REPO))
    p = sub.add_parser("memory-diff", help="each local assistant memory, and whether the repository holds what it names")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--memory", help="the memory folder (default: the assistant's, for REPO)")
    p = sub.add_parser("turns", help="what the human said in the assistant's local session transcripts, oldest first; read-only")
    p.add_argument("dirs", nargs="*", metavar="PROJECT_DIR",
                   help="transcript folders (default: REPO's in ~/.claude/projects, and its worktrees')")
    p.add_argument("--since", default="", metavar="DATE", help="YYYY-MM-DD, that day included (a harvest: harvested_through)")
    p.add_argument("--repo", default=str(OWN_REPO))
    p.add_argument("--context", action="store_true", help="also the assistant's last words before each typed turn, shortened")
    return parser


def _trailers_argv(argv: list[str]) -> list[str]:
    """`trailers` arguments with every word but `--repo R`, `--message FILE` (and help) taken as the range, in
    order, so a rev-list option (`--all`, `--not`, `--remotes=origin`) is part of it instead of refused."""
    if not argv or argv[0] != "trailers" or {"-h", "--help"} & set(argv):
        return argv
    rest, own, i = [], [], 1
    while i < len(argv):
        word = argv[i]
        if word in ("--repo", "--message") and i + 1 < len(argv):
            own, i = [*own, word, argv[i + 1]], i + 2
            continue
        if word.startswith(("--repo=", "--message=")):
            own += word.split("=", 1)
        elif word != "--":
            rest.append(word)
        i += 1
    return ["trailers", *own, *(["--", *rest] if rest else [])]


def research_hook(stdin: str) -> int:
    """The researcher agent's hook: 0 lets a call run, 2 refuses it; anything unreadable is refused, since a hook
    that fails with another code lets the call through."""
    try:
        payload = json.loads(stdin)
        if payload.get("tool_name") != "Bash":
            return 0
        command = str((payload.get("tool_input") or {}).get("command", ""))
        cwd = Path(payload.get("cwd") or ".")
        try:
            repo = Path(git(cwd, "rev-parse", "--show-toplevel").strip())
        except (subprocess.CalledProcessError, OSError):
            repo = cwd
        if research_allowed(command, repo):
            return 0
        print(RESEARCH_REFUSAL.format(roots=", ".join(str(root) for root in scratch_roots(repo))), file=sys.stderr)
        return 2
    except Exception as error:  # noqa: BLE001
        print(f"researcher: refused, the hook could not read the call ({error})", file=sys.stderr)
        return 2


# --- the zsh guard (d-5ed7e8-1d383e) -----------------------------------------------------------------
# zsh does not split an unquoted `$NAME` into words, as bash does: `FILES="a b"; ls $FILES` hands `ls` one
# argument, "a b". A sentence about it did not hold three times, so the home's command hook refuses the form.

@dataclass(frozen=True)
class ShellFinding:
    name: str
    message: str


_SHELL_ASSIGN = re.compile(r"([A-Za-z_]\w*)=")
# `${X}`, and `${X:-d}`, `${X#p}`, `${X/a/b}` and the like: X expanded, then changed; `${X[@]}` and `${#X}` are not.
_SHELL_EXPANSION = re.compile(r"\$(?:\{([A-Za-z_]\w*)(?=[}:#%/^,+=?-])|([A-Za-z_]\w*))")
_SHELL_HEREDOC = re.compile(r"<<(-?)[ \t]*(?:'([A-Za-z_]\w*)'|\"([A-Za-z_]\w*)\"|\\?([A-Za-z_]\w*))")  # never inside `$(( ))`
_SHELL_TEST = re.compile(r"\[\[[ \t]")
_SHELL_TEST_END = re.compile(r"[ \t]\]\](?=[ \t\n;&|)]|$)")
_SHELL_WORD_END = " \t\n;|&()<>"


def _shell_value(command: str, i: int) -> tuple[str, int]:
    """(the literal an assignment's value spells, quotes removed, and where it ends) from `i`."""
    out = []
    while i < len(command) and command[i] not in _SHELL_WORD_END:
        ch = command[i]
        if ch == "\\":
            out.append(command[i + 1: i + 2])
            i += 2
        elif ch in "'\"":
            end = i + 1
            while end < len(command) and command[end] != ch:
                end += 2 if ch == '"' and command[end] == "\\" else 1
            out.append(command[i + 1: end])
            i = end + 1
        else:
            out.append(ch)
            i += 1
    return "".join(out), i


def _shell_heredoc_end(command: str, i: int, pending: list[tuple[str, bool]]) -> int:
    """Where the commands go on after the here-documents `pending` opened on the line ending at `i` (its newline):
    each body runs to the line holding only its delimiter (leading tabs allowed for `<<-`), and is never a command."""
    pos = i + 1
    for delimiter, tabs in pending:
        while pos < len(command):
            end = command.find("\n", pos)
            end = len(command) if end < 0 else end
            line = command[pos:end]
            pos = end + 1
            if (line.lstrip("\t") if tabs else line) == delimiter:
                break
    return min(pos, len(command))


_SHELL_FOR = re.compile(r"for[ \t]+([A-Za-z_]\w*)[ \t]+in(?=[ \t])")
_SHELL_QUOTED_EXPANSION = re.compile(r"\$\{?([A-Za-z_]\w*)\}?")


def _shell_loop_spaced(command: str, i: int, spaced: set[str]) -> bool:
    """Whether the words a `for NAME in WORDS` list (from `i`, just past `in`) spells hand NAME a value with
    whitespace: a quoted or escaped literal holding some, or a quoted `"$X"` of a variable already spaced. An
    unquoted `$X` is reported where it is expanded, and a loop over plain words hands NAME one word each."""
    while i < len(command):
        while i < len(command) and command[i] in " \t":
            i += 1
        if i >= len(command) or command[i] in ";\n&|)#":
            return False
        quoted = command[i] in "'\"\\"
        word, end = _shell_value(command, i)
        if end == i:
            return False
        if quoted and (re.search(r"\s", word) or ((m := _SHELL_QUOTED_EXPANSION.fullmatch(word)) and m.group(1) in spaced
                                                    and command[i] == '"')):
            return True
        i = end
    return False


def _shell_prefix(command: str, i: int) -> bool:
    """Whether the assignments from `i` on are a command's prefix (`X=v cmd`), which sets nothing in the shell."""
    while True:
        while i < len(command) and command[i] in " \t":
            i += 1
        if i >= len(command) or command[i] in ";|&\n)#":
            return False
        if not (m := _SHELL_ASSIGN.match(command, i)) or command.startswith("(", m.end()):
            return True
        _, i = _shell_value(command, m.end())


def shell_findings(command: str) -> list[ShellFinding]:
    """Each variable the command assigns a literal holding whitespace and later expands unquoted, as `$NAME` or
    `${NAME}`, outside every quote; `"$NAME"`, `${=NAME}` (split on purpose), an array and `"${NAME[@]}"` pass.

    A scan, not a parser: single and double quotes, backslashes, comments, `$( )` (inside double quotes too) and
    `( )` are followed, and what they assign stays inside them; a here-document's body is skipped (no shell splits
    it, and a quoted one is text another program reads), while a here-string (`<<<`) and a shift inside `$(( ))` or
    `(( ))` open none; `[[ ]]` never splits, and `X=v cmd` sets nothing here.
    """
    spaced: set[str] = set()
    found: dict[str, ShellFinding] = {}
    # contexts: top level, double quotes, a command substitution or subshell (its depth, and what was spaced before)
    stack: list[list] = [["top", 0]]
    heredocs: list[tuple[str, bool]] = []
    i, start = 0, True
    while i < len(command):
        ctx, ch = stack[-1], command[i]
        if ctx[0] == "arith":  # `$(( ))` and `(( ))`: `<<` shifts, nothing splits; only a `$( )` inside is followed
            if command.startswith("$(", i) and not command.startswith("$((", i):
                stack.append(["sub", 0, set(spaced)])
                i, start = i + 2, True
            elif ch == ")" and ctx[1] == 0 and command.startswith("))", i):
                stack.pop()
                i, start = i + 2, False
            else:
                ctx[1] += {"(": 1, ")": -1}.get(ch, 0)
                i += 1
            continue
        if ctx[0] == "dq":
            if ch == "\\":
                i += 2
            elif ch == '"':
                stack.pop()
                i, start = i + 1, False
            elif command.startswith("$((", i):
                stack.append(["arith", 0])
                i += 3
            elif command.startswith("$(", i):
                stack.append(["sub", 0, set(spaced)])
                i, start = i + 2, True
            else:
                i += 1
            continue
        if ch == "\\":
            i, start = i + 2, False
            continue
        if ch == "'":
            end = command.find("'", i + 1)
            i, start = (len(command) if end < 0 else end + 1), False
            continue
        if ch == '"':
            stack.append(["dq", 0])
            i, start = i + 1, False
            continue
        if ch == "#" and start:
            end = command.find("\n", i)
            i = len(command) if end < 0 else end
            continue
        if command.startswith("$((", i) or (start and command.startswith("((", i)):
            stack.append(["arith", 0])
            i, start = i + (3 if ch == "$" else 2), False
            continue
        if command.startswith("$(", i) or (ch == "(" and start):
            stack.append(["sub", 0, set(spaced)])
            i, start = i + (2 if ch == "$" else 1), True
            continue
        if ctx[0] == "sub" and ch in "()":
            if ch == ")" and ctx[1] == 0:
                spaced = stack.pop()[2]  # what a subshell assigns never reaches the shell around it
                i, start = i + 1, False
                continue
            ctx[1] += 1 if ch == "(" else -1
        if ch == "\n" and heredocs:
            i, start = _shell_heredoc_end(command, i, heredocs), True
            heredocs = []
            continue
        if command.startswith("<<<", i):  # a here-string: its word is read on this line, and opens no body
            i, start = i + 3, False
            continue
        if ch == "<" and (m := _SHELL_HEREDOC.match(command, i)):
            heredocs.append((m.group(2) or m.group(3) or m.group(4), m.group(1) == "-"))
            i, start = m.end(), False
            continue
        if start and _SHELL_TEST.match(command, i):  # `[[ ]]` splits nothing
            end = _SHELL_TEST_END.search(command, i + 2)
            i, start = (len(command) if end is None else end.end()), False
            continue
        if ch == "$" and (m := _SHELL_EXPANSION.match(command, i)):
            name = m.group(1) or m.group(2)
            if name in spaced and name not in found:
                found[name] = ShellFinding(name, (
                    f"`{m.group(0)}` expands `{name}`, assigned words with spaces in this command, unquoted: zsh does not "
                    f"split it, so it arrives as one argument. Split it with `${{={name}}}`, or make it an array "
                    f"(`{name}=(a b)`) and expand `\"${{{name}[@]}}\"`; quote it (`\"${name}\"`) if one word is meant."))
            i, start = m.end(), False
            continue
        if start and (m := _SHELL_FOR.match(command, i)):  # the loop variable takes each word of the list
            (spaced.add if _shell_loop_spaced(command, m.end(), spaced) else spaced.discard)(m.group(1))
            i, start = m.end(), False
            continue
        if start and (m := _SHELL_ASSIGN.match(command, i)):
            if command.startswith("(", m.end()):  # an array: its elements are words already
                spaced.discard(m.group(1))
                i, start = m.end(), False
                continue
            value, i = _shell_value(command, m.end())
            if not _shell_prefix(command, i):
                (spaced.add if re.search(r"\s", value) else spaced.discard)(m.group(1))
            start = False
            continue
        start = ch in _SHELL_WORD_END
        i += 1
    return list(found.values())


def shell_named(shell: str | None = None) -> str:
    """The shell a caller or the host states: the argument, else `CLAUDE_CODE_SHELL`. `SHELL` is not read — it
    names the login shell, which on a machine whose login shell is not the one the host runs commands under is a
    different shell entirely. Measured 2026-12-29 over one machine's guard log: more than half of every call
    passed unchecked for exactly that reason, which is most of what the lint exists for."""
    return Path(shell or os.environ.get("CLAUDE_CODE_SHELL") or "").name


def is_zsh(shell: str | None = None) -> bool:
    """Whether the lint applies. A shell stated as something other than zsh opts out; a shell nobody states is
    checked, because the cost of checking a command that was fine is a message the agent reads, and the cost of
    skipping is the split the lint exists to catch (the owner, 2026-12-29)."""
    named = shell_named(shell)
    return named in ("", "zsh")


GUARD_LOG_CAP = 256 << 10  # bytes; past it the log moves to `.1`, replacing the one before: two files, never more
GUARD_LOG_COMMAND = 400  # characters of a command kept


def guard_log_file() -> Path:
    """This machine's guard log: outside every repository, beside the other local state, never committed."""
    return _config_dir() / "guard-log.jsonl"


def guard_log(guard: str, command: str, decision: str, rule: str, session: str = "") -> None:
    """One line for a call a guard decided (`i-5ed7e8-79b1d8`: twice a command the guard refuses on replay ran, and
    nothing recorded what it had decided): when, which guard, the command with credential shapes removed and cut,
    the rule that matched or `none`, and the decision. A failure to write it is swallowed: a guard that breaks the
    session is worse than one that forgets."""
    try:
        path = guard_log_file()
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_file() and path.stat().st_size > GUARD_LOG_CAP:
            os.replace(path, path.with_name(path.name + ".1"))
        line = {"time": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "guard": guard,
                "session": session, "decision": decision, "rule": redact_credentials(rule)[:200],
                "command": redact_credentials(command)[:GUARD_LOG_COMMAND]}
        with path.open("a", encoding="utf-8") as out:
            out.write(json.dumps(line) + "\n")
    except Exception:  # noqa: BLE001, S110 -- nothing about the log may reach the command
        pass


def shell_hook(stdin: str, shell: str | None = None) -> int:
    """The command hook's form: one call on stdin; 2 refuses it with the findings on standard error. A payload it
    cannot read passes: this guard is a lint on the agent's own command, and a broken one must not stop every call.
    Every outcome is logged (`guard_log`), a pass with the reason it passed."""
    try:
        payload = json.loads(stdin)
    except ValueError:
        guard_log("shell-check", "", "pass", "skipped: payload unreadable")
        return 0
    if not isinstance(payload, dict) or payload.get("tool_name", "Bash") != "Bash":
        return 0
    command = str((payload.get("tool_input") or {}).get("command", ""))
    session = str(payload.get("session_id") or "")
    if not is_zsh(shell):
        guard_log("shell-check", command, "pass", f"skipped: shell is {shell_named(shell)}, not zsh", session)
        return 0
    findings = shell_findings(command)
    if not findings:
        guard_log("shell-check", command, "pass", "none", session)
        return 0
    guard_log("shell-check", command, "refuse", "shell-check: " + ", ".join(f.name for f in findings), session)
    print("shell-check: refused, run it again rewritten:\n" + "\n".join(f"  x {f.message}" for f in findings),
          file=sys.stderr)
    return 2


def _privacy_with_baseline(result: PrivacyReport, held: list, repo: Path, path: Path, write: bool) -> int:
    """`privacy --tracked --baseline`: the FAILs already printed, the new warnings in full, the known ones counted."""
    existed = path.is_file()
    baseline = read_privacy_baseline(path)
    split = baseline_split(result.warnings, repo, baseline)
    if not existed and not write:
        print(f"  ! WARN baseline {path}: no such file; every warning is new (`--write-baseline` creates it)")
    if write and not existed:
        split = BaselineSplit([], len(result.warnings), Counter(), split.found)
    for f in split.new:
        print(f"  ! WARN {f.where} {f.rule}: {f.match}")
    for note in result.notes()[len(result.warnings):]:  # the allowances and the terms line; the warnings are above
        print(note)
    stale = sum(split.stale.values())
    if write:
        changed = write_privacy_baseline(path, split, existed, baseline)
        print(f"  . baseline {path}: " + (f"created with {changed} fingerprints" if not existed
                                          else f"{changed} stale fingerprints removed; nothing added"))
        stale = 0
    elif stale:
        print(f"  ! baseline {path}: {stale} stale fingerprints, no longer found; `--write-baseline` removes them")
    print(result.summary() + f"; {split.known} known in the baseline, {len(split.new)} new, {stale} stale"
          + (f"; {len(held)} warnings in proposals, which the home's intake holds back" if held else ""))
    return 1 if result.failures or held or split.new else 0


def main(argv: list[str] | None = None) -> int:
    given = list(sys.argv[1:] if argv is None else argv)
    if given[:1] == ["secret"] and given[1:2] not in (["-h"], ["--help"]):
        return secret_main(given[1:])  # argparse drops a `--` it reads; `secret run` keeps CMD's own words as given
    try:
        args = _parser().parse_args(_trailers_argv(given))
    except SystemExit as stop:
        if given[:1] != ["hook"] or stop.code in (0, None) or given[1:2] == ["guard"]:
            raise  # a guard that cannot parse fails, and its wiring asks (`d-5ed7e8-ca4f26`)
        return 0  # a hook this tool cannot read (an event or option from another release) never stops the session
    try:
        return _run(args)
    except REFUSALS as refusal:
        print(f"  x {refusal}")
        return 2


def _run(args: argparse.Namespace) -> int:  # noqa: C901, PLR0911, PLR0912 -- one branch per command
    if args.command == "research-hook":
        return research_hook(sys.stdin.read())
    if args.command == "shell-check":
        if args.hook:
            return shell_hook(sys.stdin.read(), args.shell)
        if not is_zsh(args.shell):
            print("shell-check: not zsh, nothing to check")
            return 0
        findings = shell_findings(" ".join(args.command_words))
        for finding in findings:
            print(f"  x {finding.message}")
        print(f"shell-check: {len(findings)} unquoted expansions of a spaced value" if findings else "shell-check: clean")
        return 1 if findings else 0
    if args.command == "lanes":
        lines, code = lanes_lines(Path(args.repo), args.plan, args.base)
        for line in lines:
            print(line)
        return code
    if args.command == "verify":
        tree = Path(args.tree)
        privacy = privacy_check(tree) if not is_legacy(_a_bundle(tree)) else None
        problems = verify_problems(tree, privacy, release=args.release)
        for note in privacy.notes() if privacy else []:
            print(note)
        home = tree.resolve().parent
        for warning in [] if args.release else (user_deny_warnings(home) + hook_wiring_warnings(home)
                                                + stale_rule_warnings(home) + settings_layer_warnings(home)
                                                + declined_pending_warnings(tree)):
            print("  ! " + warning)
        for problem in problems:
            print("  x " + problem)
        print(f"verify {tree}: " + (f"{bundle_version(tree)} verified" if not problems else f"{len(problems)} problems"))
        return 1 if problems else 0
    if args.command == "check-local":
        declared = args.repos or os.environ.get(WORKSPACE_ENV) or MANIFEST.exists()
        scope = workspace(args.repos) if declared else Scope([OWN_REPO], "argument")
        repos = scope.repos
        for line in _scope_report(scope, "checked") if scope.missing else []:
            print(line)
        found = check_local_all(repos)
        for repo in repos:
            for warning in (user_deny_warnings(repo) + attribution_warnings(repo) + settings_warnings(repo)
                            + hook_wiring_warnings(repo) + stale_rule_warnings(repo) + red_check_warnings(repo)
                            + plugin_ref_warnings(repo)):
                print(f"  ! {repo.name}: {warning}")
        for name, problems in found:
            for problem in problems:
                print(f"  x {name}: {problem}")
        print(f"local step over {len(repos)} repositories: " + ("only their own files changed" if not found
                                                                 else f"{sum(len(p) for _, p in found)} files they may not write"))
        return 1 if found else 0
    if args.command == "carrier-id":
        if args.mint:
            print(f"minted {mint_carrier_id(Path(args.repo), upstream=args.upstream)} in {Path(args.repo) / '.agents' / CARRIER_FILE}; commit it")
        else:
            print(repo_carrier_id(Path(args.repo)))
        return 0
    if args.command == "id":
        text = " ".join(args.parts)
        minted = record_id(args.kind, text, repo_carrier_id(Path(args.repo) if args.repo else OWN_REPO))
        print(minted)
        # The privacy rules read the row as it will be written: the id beside its words. A hit never withholds the
        # id (refusing would cost more than the rewrite); it goes to stderr, so stdout stays the id alone.
        for name in ("id-beside-domain", "exact-count"):
            for hit in PRIVACY_RULES[name].find(f"{minted} {text}" if name == "id-beside-domain" else text):
                print(f"{PRIVACY_RULES[name].level} {name}: {hit}; reword before writing the row", file=sys.stderr)
        return 0
    if args.command == "ids":
        if args.carrier:
            carrier = repo_carrier_id(Path(args.carrier))
        else:
            carrier = stored_carrier_id(OWN_REPO) if (OWN_BUNDLE / CARRIER_FILE).is_file() else None
            if carrier is None:
                print("  . no carrier id stored here: prefixes not checked (give --carrier REPO)")
        errors, warnings, counts = record_id_check([Path(f) for f in args.files], carrier)
        for line in [f"  x {e}" for e in errors] + [f"  ! {w}" for w in warnings]:
            print(line)
        print(f"{counts['ids']} record ids in {len(args.files)} files: {counts['definitions']} defined, {counts['citations']} cited, "
              f"{counts['legacy']} of the first scheme; {len(errors)} errors, {len(warnings)} warnings")
        return 1 if errors else 0
    if args.command == "decisions":
        files = [Path(f) for f in args.files]
        if args.write and not args.migrate:
            raise RefusedError("decisions: --write writes a migration; give --migrate with it")
        if args.migrate:
            total = 0
            for path in files:
                text, migrated, left = migrate_decisions(path)
                total += len(migrated)
                for row_id, date in migrated:
                    print(f"  . {path}: {row_id} accepted recorded {date}")
                for table in left:
                    print(f"  ! {path}: left as it is, another header than the log's own; map its rows by hand "
                          f"(an open section's rows are proposed, with `decides:`): {table}")
                if args.write and migrated:
                    path.write_text(text, encoding="utf-8")
            print(f"{total} rows {'gained' if args.write else 'would gain'} a Status"
                  + ("" if args.write or not total else "; run again with --write") + ". Map supersessions and "
                  "declined rows written in prose by reading them; when unsure, leave `accepted`")
            return 0
        errors, warnings, counts = decision_check(files)
        for line in [f"  x {e}" for e in errors] + [f"  ! {w}" for w in warnings]:
            print(line)
        print(f"decisions in {len(files)} files: {counts['rows']} rows, {counts['proposed']} proposed, "
              f"{counts['unconfirmed']} unconfirmed, {counts['debt']} known-debt rows; "
              f"{len(errors)} errors, {len(warnings)} warnings")
        if counts["awaiting_reversal"]:
            print(f"  awaiting the owner's look: {counts['awaiting_reversal']} rows an agent took because they "
                  "were reversible, each saying under `reverse:` what undoing it takes")
        if counts["unconfirmed_agent"]:
            print(f"  of the agent's own: {counts['unconfirmed_agent']} rows an agent decided say `unconfirmed:`; "
                  "their reason is an agent's by definition, so none is waiting on a person")
        return 1 if errors else 0
    if args.command == "privacy":
        if args.write_baseline and not args.baseline:
            raise RefusedError("privacy: --write-baseline writes the file --baseline names; give both")
        if args.baseline and not args.tracked:
            raise RefusedError("privacy: --baseline reads with --tracked, whose paths it fingerprints; give both")
        if args.tracked:
            if args.paths or args.commits:
                raise RefusedError("privacy: --tracked reads what git tracks; give it alone, not with --paths or --commits")
            args.paths = [str(f) for f in tracked_files(Path(args.repo))]
            # A live-state file holds what one session is doing, free text re-injected at every compaction. It
            # lives in the git folder, where nothing can be tracked; a copy made into the tree would travel, so
            # the one check that reads everything git tracks fails on it (`d-5ed7e8-0ffe65`).
            tracked_state = now_tracked(Path(args.repo))  # runs git: read once, print and decide from it
            for name in tracked_state:
                print(f"  x FAIL {name} live-state: a session's live state is tracked; it never travels")
            if tracked_state:
                return 1
            if not args.paths:  # an empty list would read the tree instead, and pass on files it never meant to read
                print("privacy over 0 files tracked outside .agents/: nothing to read")
                return 0
        result = privacy_check(Path(args.tree), [Path(f) for f in args.paths] if args.paths else None,
                               Path(args.terms) if args.terms else None,
                               (Path(args.repo), args.commits) if args.commits else None)
        for f in result.failures:
            print(f"  x FAIL {f.where} {f.rule}: {f.match}")
        # The home's intake holds a proposal back on a WARN no allowance answered, so a carrier whose own run
        # reported it as a warning closed and moved on, and the work was held at a door it never saw
        # (0.0.32, d-5ed7e8-f4aef3's sibling p-df53430dec). Over a proposal, the carrier applies the home's rule.
        held = held_proposal_warnings(result)
        for f in held:
            print(f"  x FAIL {f.where} {f.rule}: {f.match} — a warning in a proposal: the home's intake holds it "
                  "back until it is generalised, or answered on its line with a reason")
        if args.baseline:
            return _privacy_with_baseline(result, held, Path(args.repo), Path(args.baseline), args.write_baseline)
        for note in result.notes():
            print(note)
        print(result.summary() + (f"; {len(held)} warnings in proposals, which the home's intake holds back" if held else ""))
        return 1 if result.failures or held else 0
    if args.command == "trailers":
        if args.message:
            if args.range:
                raise RefusedError("trailers: --message reads one message, not a range; give one or the other")
            found = attribution_lines(Path(args.message).read_text(encoding="utf-8", errors="replace"))
            for line in found:
                print(f"  x {args.message}: {line}")
            print(f"trailers over the message in {args.message}: " + (
                f"{len(found)} attribution lines; the user is the sole author, so remove them" if found else "no attribution line"))
            return 1 if found else 0
        repo = Path(args.repo)
        problems, read, count = trailer_problems(repo, " ".join(args.range) or None)
        published = 0
        for problem in problems:
            refs = published_on(repo, problem.split(" ", 1)[0])
            published += bool(refs)
            print("  x " + problem + (f"  (published: on {', '.join(refs[:3])})" if refs else ""))
        advice = []
        if len(problems) > published:
            advice.append("in a commit not yet pushed, remove them (`git commit --amend`, or a rebase)")
        if published:
            advice.append(f"{published} already published (marked): rewriting published history is the owner's decision, "
                          "so no amend or rebase is advised for it")
        else:
            advice.append("a commit already published is never rewritten on this tool's word")
        print(f"trailers over {count} commits ({read}): " + (
            f"{len(problems)} attribution lines; the user is the sole author. " + "; ".join(advice)
            if problems else "no attribution line"))
        return 1 if problems else 0
    if args.command == "report":
        tree = Path(args.tree)
        data = report(tree)
        print(json.dumps(data, indent=2) if args.json else report_markdown(data), end="\n" if args.json else "")
        if args.check:
            problems = budget_problems(tree, data)
            for problem in problems:
                print("  x " + problem)
            return 1 if problems else 0
        return 0
    if args.command == "changelog":
        print(changelog_since(Path(args.tree), args.since), end="")
        for line in procedure_floor_problems(Path(args.tree), args.since):
            print(f"  x {line}", file=sys.stderr)
            return 1
        oldest = changelog_oldest(Path(args.tree))
        if oldest is not None and semver_key(args.since) < semver_key(oldest):
            print(f"  x --since {args.since} is older than the oldest section this changelog keeps ({oldest}); "
                  f"what changed between them is not recorded here, so the answer above may be incomplete", file=sys.stderr)
            return 1
        return 0
    if args.command == "home":
        print("\n".join(home_report(Path(args.tree))))
        return 0
    if args.command == "usage":
        for line in usage_command(Path(args.repo).resolve(), args.action, args.rest, args.json,
                                  Path(args.memory) if args.memory else None,
                                  raw_too=args.raw, record=args.record, approve=args.approve):
            print(line)
        return 0
    if args.command == "export":
        print(f"exported {len(export(Path(args.tree), Path(args.dest), args.replace))} files to {args.dest}")
        return 0
    if args.command == "propose":
        claim, evidence = args.claim, args.evidence
        if args.body is not None:
            if claim or evidence:
                raise RefusedError("give the text either with --from or with --claim and --evidence, not both")
            text = sys.stdin.read() if args.body == "-" else Path(args.body).read_text(encoding="utf-8")
            heading = "\n## Result\n" if args.kind == "experiment" else "\n## Evidence\n"
            claim, found, evidence = ("\n" + text.lstrip("\n")).partition(heading)
            if not found:
                raise RefusedError(f"{args.body}: no `{heading.strip()}` heading between the claim and the evidence")
        elif not (claim and evidence):
            raise RefusedError("give the claim and the evidence: --claim and --evidence, or --from FILE")
        proposal = Proposal(kind=args.kind, target=args.target, claim=claim.strip(), evidence=evidence.strip(), seen=args.seen,
                            action=args.action if args.kind != "experiment" else "", lacks=args.lacks if args.kind != "experiment" else "",
                            verdict=args.verdict, where=args.where, topic=args.topic)
        print(f"proposed {write_proposal(Path(args.tree), proposal)}; run `bundle.py privacy` before committing it")
        return 0
    if args.command == "proposals":
        tree = Path(args.tree)
        if args.from_outbox:
            written = convert_outbox(tree)
            print(f"outbox converted: {len(written)} proposals written, its tables removed")
            return 0
        if args.prune:
            gone = prune_proposals(tree)
            record_lineage(tree)
            for pid, verdict in gone:
                print(f"  - {pid}: {verdict}")
            print(f"pruned {len(gone)} proposals the home received")
            return 0
        if args.pack:
            print(f"packed {len(pack_proposals(tree, Path(args.pack)))} proposals into {args.pack}")
            return 0
        found, problems = proposals_of(tree)
        heard = received(tree)
        for proposal in found:
            status = f"received: {heard[proposal.id]}" if proposal.id in heard else "waiting for the home"
            print(f"  {proposal.id}  {proposal.kind:10} {proposal.target + ('/' + proposal.topic if proposal.topic else ''):40} {status}")
        for problem in problems:
            print("  x " + problem)
        print(f"{len(found)} proposals, {sum(p.id in heard for p in found)} already received (`--prune` removes them)")
        return 1 if problems else 0
    if args.command == "surfaces":
        repo = Path(args.repo)
        named = args.only or (read_carrier(repo / ".agents") or {}).get("surfaces") or []
        if not isinstance(named, list):
            print(f"  x {CARRIER_FILE}: `surfaces` must be a list of assistants ({', '.join(SURFACE_KINDS)})")
            return 1
        kinds = [k for k in named if k in SURFACE_KINDS]
        if not kinds:
            print(f'no assistant named: list them in .agents/{CARRIER_FILE} (`surfaces = ["cursor", "copilot"]`) or give --only')
            return 0
        if args.write:
            written, removed = write_surfaces(repo, kinds, force=args.force)
            for rel in written:
                print(f"  + {rel}")
            for rel in removed:
                print(f"  - {rel}")
            print(f"surfaces ({', '.join(kinds)}): {len(written)} written, {len(removed)} removed")
            return 0
        problems = surface_problems(repo, kinds)
        for problem in problems:
            print("  x " + problem)
        for rel in hand_written_surfaces(repo, kinds):
            print(f"  . written by hand, left alone: {rel}")
        print(f"surfaces ({', '.join(kinds)}): " + (f"{len(problems)} problems" if problems else "current"))
        return 1 if problems else 0
    if args.command == "prune":
        found = carrier_prune(Path(args.repo))
        for c in found:
            print(f"  {c.rule}: {c.item} — {c.why} ({c.path})")
        print(f"prune: {len(found)} candidates; judge each, delete what is not needed, and say so in the session's entry")
        return 0
    if args.command == "activate":
        lines, code = activate(Path(args.repo), done=args.done)
        for line in lines:
            print(line)
        return code
    if args.command == "install-skills":
        repo, tree = Path(args.repo), Path(args.bundle)
        if args.check:
            problems = installed_skill_problems(repo, tree)
            for problem in problems:
                print("  x " + problem)
            for name in declined_installed_skills(repo, tree):
                print(f"  ! {name}: installed though declined in carrier.toml; kept, remove it by hand or drop the entry")
            print("installed skills: " + (f"{len(problems)} problems" if problems else "current"))
            return 1 if problems else 0
        declined = declined_skills(tree)
        bases = base_skills(tree)
        for name in args.names or list(bases):
            if name in bases and _is_declined(name, declined):
                kept = (repo / SKILLS_INTO / name / "SKILL.md").is_file()
                print(f"  - {name}: declined in carrier.toml, skipped" + ("; an installed copy is kept" if kept else ""))
        for rel in install_skills(repo, tree, args.names or None, force=args.force):
            print(f"  + {rel}")
        return 0
    if args.command == "new":
        repo = Path(args.repo)
        log = Path(args.log) if args.log else carrier_log(repo)
        if args.write and not args.log and not log.is_file() and len(carrier_logs(repo)) > 1:
            log.parent.mkdir(parents=True, exist_ok=True)  # this machine's store (opted in), begun at its first entry
            log.write_text(LOG_STORE_HEAD, encoding="utf-8")
        if args.write and not log.is_file():
            raise RefusedError(f"{log}: no session log there to write into; create it, or name the log this repository "
                               f"keeps in `.agents/{CARRIER_FILE}`'s `log` (or pass --log)")
        title = " ".join(args.parts)
        # The log's own format wins: a store that states none yet takes the repository log's, kept as history.
        stated = [p for p in ([log] if args.log else carrier_logs(repo))
                  if p.is_file() and entry_template_text(p.read_text(encoding="utf-8"))]
        shape = stated[0] if stated else log
        template, added, lacking = entry_format(shape, release_tree(Path(args.bundle), "method/prompt-context.md"))
        minted = record_id("s", title, repo_carrier_id(repo))
        written = log.read_text(encoding="utf-8") if log.is_file() else ""
        heads = written if any(ENTRY_HEADING.match(line) for line in written.split("\n")) \
            else (shape.read_text(encoding="utf-8") if shape.is_file() else "")  # the level its entries, else its format, use
        entry = new_entry(title, repo_carrier_id(repo), args.date or datetime.date.today().isoformat(), template,
                          level=entry_level(heads) if heads else 2)
        if not args.write:
            print(entry, end="")
        else:
            log.write_text(insert_entry(log.read_text(encoding="utf-8"), entry), encoding="utf-8")
            print(f"wrote the entry skeleton {minted} into {log}: replace each comment, or delete a field the format lets you omit")
        if added:
            print(f"  . the method's entry format has fields this log's format lacks, appended and marked: {' '.join(f'**{label}**' for label in added)}; "
                  "add them to the log's format, or say there why it omits them")
        if lacking:
            print(f"  . this log's format shares fewer than half of the method's fields, so it is read as another language's; "
                  f"the method's entry format has fields it lacks, not appended: {' '.join(f'**{label}**' for label in lacking)}; "
                  "add the ones you want, in the log's own words")
        return 0
    if args.command == "lookup":
        tree = release_tree(Path(args.bundle))
        diff = None
        if args.diff is not None:
            diff = git(tree.parent, "diff", *([args.diff] if args.diff else []))
        hits = lookup(tree, lookup_query(" ".join(args.words), args.files, diff), args.top)
        for hit in hits:
            print(f"- {hit.do} -> .agents/{hit.card}")
            if hit.wrong_when:
                print(f"  wrong when: {hit.wrong_when}")
            if args.cards and (tree / hit.card).is_file():
                card = (tree / hit.card).read_text(encoding="utf-8")
                for key in ("Not when", "Check"):
                    if m := re.search(rf"\*\*{key}\.\*\* (.+)", card):
                        print(f"  {key.lower()}: {m.group(1)}")
        print("Not matched, or not sure? Read .agents/knowledge/INDEX.md, *By what you are about to do*.")
        return 0
    if args.command == "prefs":
        repo = Path(args.repo)
        if args.action == "set":
            if not args.key or not args.value:
                print("prefs set: name a key and a value, as `prefs set conversation en`", file=sys.stderr)
                return 2
            try:
                tag = set_pref(repo, args.key, args.value)
            except RefusedError as exc:
                print(f"prefs: {exc}", file=sys.stderr)
                return 1
            print(f"saved: {args.key} = {tag} ({'this repository' if PREF_KEYS.get(args.key) == 'repository' else 'this machine'})")
            return 0
        stored, used = read_prefs(repo), effective_prefs(repo)
        for key, where in PREF_KEYS.items():
            note = "" if stored[key] else (" (follows conversation)" if used[key] else " (not set)")
            print(f"{key}: {used[key] or '-'}{note}   [{'this machine' if where == 'machine' else 'this repository'}]")
        print(f"push_main: {push_main_pref()}{'' if 'push_main' in _machine_prefs() else ' (the default)'}   [this machine]")
        return 0
    if args.command == "hook":
        try:
            event = json.loads(sys.stdin.read() or "{}")
        except ValueError:
            event = {}
        event = event if isinstance(event, dict) else {}
        if args.event == "guard":
            _GUARD_LANGUAGE[0] = guard_language(Path(args.repo))  # a failure before `hook_guard` reads speaks it too
        try:
            if not args.spare and not args.from_plugin and plugin_runs_hook(
                    Path(args.repo), str(event.get("hook_event_name") or ""), args.event):
                return 0  # the enabled core plugin runs this hook on this event; the project's copy stays silent
            if args.event == "guard" and not args.spare:
                refresh_guard_spare()
            text = HOOKS[args.event](Path(args.repo), event)
        except Exception as exc:  # noqa: BLE001 - a hook that fails informs in one line; it never stops the session
            why = (str(exc).strip().splitlines() or [""])[0][:160]
            text = f"bundle.py hook {args.event} failed ({type(exc).__name__}: {why}); the full checks: " \
                   f"{hook_full_command(args.event)}" if args.event not in ("prompt", "guard", "redact", "delegate") else ""
            if args.event == "stop":
                text = json.dumps({"systemMessage": text})
            if args.event == "redact":  # `d-5ed7e8-737376`: a redaction that fails withholds the output
                text = _withheld(event.get("tool_response") if isinstance(event, dict) else None,
                                 f"the redaction failed ({type(exc).__name__})")
            if args.event == "edit":  # the same reason as the guard's: no blanket rule stands behind it
                text = json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse", "permissionDecision": "ask",
                    "permissionDecisionReason": f"guard: the edit check failed ({type(exc).__name__}), "
                                               "so this edit of a guard is the owner's"}})
            if args.event == "guard":  # `d-5ed7e8-ca4f26`: a guard that fails asks, and says so on stderr
                print(f"bundle.py hook guard failed: {exc}", file=sys.stderr)
                text = json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse", "permissionDecision": "ask",
                    "permissionDecisionReason": "guard: " + guard_text("crashed", error=type(exc).__name__)}})
        out = hook_output(args.event, text)
        if out:
            print(out)
        return 0
    if args.command == "close":
        repo = Path(args.repo)
        steps = close_report(repo, args.base)
        print(close_verdict(repo, steps))  # first, so a reader who stops here has the answer (`i-5ed7e8-15711c`)
        for step in steps:
            print(f"  {'x' if step.failed else '.'} {step.name}")
            for line in step.lines[:12]:
                print(f"      {line}")
        print("not run here, the writer's part: the changelog entry's words, frictions counted by symptom "
              "(`bundle.py count`), local memory moved into the repository, the hand-off")
        failed = [s.name for s in steps if s.failed]
        print("close: " + (f"{len(failed)} checks failed ({', '.join(failed)})" if failed else "every check passed"))
        print(close_verdict(repo, steps))  # the line the report is read for, last so it is what remains on screen
        return 1 if failed else 0
    if args.command == "red-check":
        judged = red_check(Path(args.repo), args.range)
        for line in judged.lines():
            print(f"  {line}")
        print("red-check: " + (f"{len(judged.failed)} fixes failed" if judged.failed else "passed"))
        return 1 if judged.failed else 0
    if args.command == "docs-drift":
        repo = Path(args.repo)
        if args.staged or args.range:
            fails, warns = ([], docs_drift_staged(repo)) if args.staged else docs_drift_range(repo, args.range)
            for d in fails:
                print(f"  x {d.doc}: not changed, while {', '.join(d.changed[:3])}{' …' if len(d.changed) > 3 else ''} did")
            for d in warns:
                print(f"  ! {d.doc}: not changed, while {', '.join(d.changed[:3])}{' …' if len(d.changed) > 3 else ''} did")
            if fails:
                print("update each document, or say why it stays true in a commit of the range: `docs-unchanged: <reason>`")
            print(f"docs-drift: {len(fails)} blocking, {len(warns)} warnings")
            return 1 if fails else 0
        if args.map or args.refs:
            problems = docs_map_problems(repo) if args.map else docs_ref_problems(repo)
            for problem in problems:
                print("  x " + problem)
            print(f"docs-drift: {len(problems)} problems")
            return 1 if problems else 0
        drift = docs_report(repo, args.since)
        for doc, row in drift["rules"].items():
            print(f"  {doc}: triggered {row['triggered']}, escaped {row['escapes']} ({row['escape_rate']:.0%})"
                  + (f"; reasons: {'; '.join(row['reasons'])}" if row["reasons"] else ""))
        for doc in drift["stale"]:
            print(f"  ! {doc}: its watched paths changed after its own last commit")
        for doc, other, n in drift["suggested"]:
            print(f"  ? {doc} changed with {other} {n} times; a rule to add? (never added by this)")
        return 0
    if args.command == "count":
        files = [Path(f) for f in args.files] or [p for p in carrier_logs(OWN_REPO) if p.is_file()]
        hits, repeats = count_report(args.symptom, files)
        for hit in hits:
            print(f"  {'=' if hit in repeats else ' '} {hit.file}:{hit.line}  {hit.where}"
                  + (": repeats an earlier line word for word" if hit in repeats else ""))
        print(f"{len(hits)} entries or lines in {len(files)} files mention {args.symptom!r}, matched on word boundaries; "
              "the unit is entries that mention it, not incidents: read each hit, and count incidents"
              + (f". {len(repeats)} of them repeat an earlier line word for word (marked =): read them, each is a copy "
                 "or a recurrence" if repeats else ""))
        return 0
    if args.command == "docs":
        if args.action == "lint":
            problems, warnings = [], []
            for name in args.files:
                found = docs_lint(Path(name)) if Path(name).is_file() else ([f"{name}: no such file"], [])
                problems += found[0]
                warnings += found[1]
            for line in problems:
                print("  x " + line)
            for line in warnings:
                print("  ! " + line)
            print(f"docs lint: {len(args.files)} files, {len(problems)} problems, {len(warnings)} warnings")
            return 1 if problems else 0
        if args.rev:
            if len(args.files) != 1:
                raise RefusedError("docs fingerprint --rev REV FILE: one file")
            path = Path(args.files[0])
            shown = subprocess.run(["git", "-C", str(path.resolve().parent), "show", f"{args.rev}:./{path.name}"],
                                   capture_output=True, text=True)
            if shown.returncode:
                raise RefusedError(f"git show {args.rev}:{path.name}: {shown.stderr.strip()}")
            old, new = shown.stdout, path.read_text(encoding="utf-8")
        elif len(args.files) == 2:
            old, new = (Path(f).read_text(encoding="utf-8") for f in args.files)
        else:
            raise RefusedError("docs fingerprint OLD NEW, or --rev REV FILE")
        problems, warnings = docs_compare(old, new)
        for line in problems:
            print("  x " + line)
        for line in warnings:
            print("  ! " + line)
        print("docs fingerprint: " + (f"{len(problems)} kinds of meaning changed; each must be one the request asked for"
                                      if problems else "nothing that carries meaning changed"))
        return 1 if problems else 0
    if args.command == "plan":
        if args.action == "calibrate":
            lines, code = plan_calibrate_lines(Path(args.file))
            for line in lines:
                print(line)
            return code
        page, problems = plan_page(Path(args.file), Path(args.template) if args.template else None, args.lang, args.body)
        for line in problems:
            print("  x " + line)
        if page is None:
            print(f"plan page: {len(problems)} problems, nothing written")
            return 1
        if args.out:
            Path(args.out).write_text(page, encoding="utf-8")
            print(f"plan page: wrote {args.out}; publish it as the plan's artifact, at a pause, a close or when asked"
                  + ("" if args.body else "; a publishing tool that wraps the page itself wants `--body`"))
        else:
            sys.stdout.write(page)
        return 0
    if args.command == "decide":
        page, problems = decide_page(Path(args.file), Path(args.template) if args.template else None, args.lang)
        for line in problems:
            print("  x " + line)
        if page is None:
            print(f"decide page: {len(problems)} problems, nothing written")
            return 1
        if args.out:
            Path(args.out).write_text(page, encoding="utf-8")
            print(f"decide page: wrote {args.out}; show it before the decision is asked, never after")
        else:
            sys.stdout.write(page)
        return 0
    if args.command == "spec":
        problems, warnings, n = spec_check(Path(args.file), Path(args.decisions) if args.decisions else None,
                                           Path(args.plan) if args.plan else None)
        for line in problems:
            print("  x " + line)
        for line in warnings:
            print("  ! " + line)
        print(f"spec: {n} requirements, {len(problems)} problems, {len(warnings)} warnings")
        return 1 if problems else 0
    if args.command == "machine":
        path = Path(args.repo) / args.file
        if args.mint:
            print(f"minted {mint_machine_id()}, in {_config_dir() / 'machine.toml'}; never commit it")
            return 0
        if args.write:
            print("wrote " + machine_write(path, args.waits))
            return 0
        if args.check:
            problems = machine_problems(path) if path.is_file() else [f"{path}: no register"]
            for problem in problems:
                print("  x " + problem)
            print(f"machine register: {len(problems)} problems")
            return 1 if problems else 0
        own = machine_id()
        if not own:
            print("this machine has no id: run `bundle.py machine --mint` once")
            return 1
        print(f"this machine is {own}; carriers: {machine_carriers() or 'none in the manifest'}")
        return 0
    if args.command == "brief":
        repo = Path(args.repo).resolve()
        given = {key: getattr(args, key, None) for key in ("task",) + BRIEF_ORDER}
        for line in brief_lines(repo, given, args.session):
            print(line)
        return 0
    if args.command == "now":
        repo = Path(args.repo)
        if args.adopt:
            print(f"  . adopted {args.adopt} as this session's state: {now_adopt(repo, args.adopt, args.session)}")
            return 0
        if args.done:
            gone = now_done(repo, args.session)
            print(f"  . removed {gone}" if gone else "  . no live state to remove")
            return 0
        if args.park or args.unpark:
            fields = now_read(_now_dir(repo) / f"{now_session_id(args.session)}.md")
            parked = fields.get("questions", "")
            if args.park:
                parked = now_park(parked, args.park, args.blocks)
            if args.unpark:
                parked, gone = now_unpark(parked, args.unpark)
                print(f"  . unparked {gone} question" + ("" if gone == 1 else "s"))
            path, warnings = now_write(repo, {"questions": parked}, args.session)
            for warning in warnings:
                print(f"  ! {warning}")
            print(f"now: {len([e for e in parked.split(NOW_PARKED) if e.strip()])} parked in {path}")
            return 0
        if args.write:
            values = {key: getattr(args, key) for key in
                      ("task", "plan", "branch", "files", "scratch", "verified", "questions",
                       "delegates", "failure")}
            values["command"] = args.verified_command
            if values.get("branch") is None:
                try:
                    values["branch"] = git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()
                except (RefusedError, OSError, subprocess.CalledProcessError):
                    values["branch"] = ""
            path, warnings = now_write(repo, values, args.session)
            for warning in warnings:
                print(f"  ! {warning}")
            print(f"now: written to {path}")
            return 0
        # Values with no `--write` used to be dropped in silence, the *old* state printed back and 0
        # returned: an agent reading its own output had every reason to think it had written, for a file
        # whose whole purpose is to survive a compaction (the phase's review, 2026-11-27).
        given = [key for key in NOW_FREE_TEXT + ("plan", "branch")
                 if getattr(args, "verified_command" if key == "command" else key, None)]
        if given:
            print(f"  x now: {', '.join(sorted(given))} given with no --write, so nothing was written; "
                  f"add --write to replace this session's state")
            return 2
        lines = now_lines(repo, args.session)
        for line in lines:
            print(line)
        print(f"now: {len(now_files(repo))} live-state files, this session's first")
        return 0
    if args.command == "schedule":
        print("\n".join(schedule(args.schedule_action)))
        return 0
    if args.command == "compaction":
        if args.all_projects:
            files = sorted(machine_transcripts()[0])
        else:
            folders = [Path(d) for d in args.dirs] or transcript_dirs(Path(args.repo))
            files = sorted(p for d in folders if d.is_dir() for p in d.glob("*.jsonl"))
        if not files:
            print(f"no transcripts for this repository under {Path('~/.claude/projects')}: give PROJECT_DIR")
            return 0
        rows = compaction_probe(files, args.window)
        for line in compaction_lines(rows):
            print(line)
        print(f"compaction: {len(rows)} compactions over {len(files)} transcripts; counts only, no text read is printed")
        return 0
    if args.command == "memory-diff":
        repo = Path(args.repo).resolve()
        memory = Path(args.memory) if args.memory else memory_dir(repo)
        found = memory_report(memory, repo) if memory.is_dir() else []
        for m in found:
            state = ("in the repository" if m.found_in else "partly held" if m.partly
                     else "only on this machine" if m.searched else "read it: too little to match")
            where = (f"  ({', '.join(m.found_in[:3])})" if m.found_in else
                     f"  (only {', '.join(f'`{s}`' for s in m.matched[:3])}, in {', '.join(m.partly[:3])}; its rule's words are not found together: read it)"
                     if m.partly else "")
            print(f"  {state:22} {m.name}: {m.description}{where}")
        lone = sum(m.searched and not m.found_in and not m.partly for m in found)
        print(f"{len(found)} memories in {memory}: {lone} only on this machine, {sum(bool(m.partly) for m in found)} partly held, "
              f"{sum(not m.searched for m in found)} to read")
        return 0
    if args.command == "turns":
        if args.since and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.since):
            raise RefusedError(f"--since {args.since}: not a date, YYYY-MM-DD")
        repo = Path(args.repo).resolve()
        dirs = [Path(d) for d in args.dirs] or transcript_dirs(repo)
        # Named by role, not by path: the folder's name is the repository's path, home folder included.
        labels = {} if args.dirs else {d: "this checkout" if d.name == _encoded(repo) else
                                       "worktree " + d.name.rpartition("-worktrees-")[2] if "-worktrees-" in d.name else "another worktree"
                                       for d in dirs}
        if not dirs:
            print(f"no transcripts for this repository under {Path('~/.claude/projects')}: give PROJECT_DIR")
            return 0
        lines = turns_report(dirs, args.since, args.context, labels)
        for line in lines:
            print(line)
        print(f"\n{sum(line.startswith('## ') for line in lines)} sessions with something the human said, in {len(dirs)} folders"
              + (f", since {args.since}" if args.since else ""))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
