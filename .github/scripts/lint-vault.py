#!/usr/bin/env python3
"""
lint-vault.py — Schema + integrity linter for a Prime Radiant vault
(personal or department instance).

Rule sets (per Fix 2.15, 2026-05-14)
------------------------------------
- STRICT (errors as below):  decisions/, projects/, concepts/, vendors/,
  processes/, lessons/, briefs/, pulse/, questions/ — curated wiki content.
- RELAXED (frontmatter must parse + have a `type:` field; everything else
  downgraded to a warning): people/<slug>/sources/ and sources/meetings/
  — auto-extracted/canonical source content where strict slug/title discipline
  is not always enforceable. Any `private/` path segment is local-only and
  skipped.
- MINIMAL: inbox/ — kept as-is (legacy staging, already lightly checked).

Checks
------
ERROR  (must-fix; failing any of these → non-zero exit):
  - frontmatter_present       Every .md page has frontmatter
  - frontmatter_parseable     Frontmatter is well-formed YAML-ish
  - type_set                  `type:` field is present and known
  - required_fields           Type-specific required fields are populated
  - slug_matches_filename     `slug:` equals filename stem
  - folder_type_match         File in /decisions/ has type: decision, etc.
  - audience_valid            `audience:` is one of the allowed forms
  - departments_in_vocab      Every `departments:` entry is in locked list
  - wikilinks_resolve         `[[slug]]` references point at real files

WARN   (should-fix; visible but doesn't fail by default; --strict promotes):
  - slug_discipline           Slug is kebab-case, lowercase, ASCII
  - semantic_filename         Human-facing filenames avoid date/timestamp
                              prefixes and generic generated labels
  - date_format               created / updated are YYYY-MM-DD
  - sources_resolve           Each item in `sources:` resolves to a source
  - source_immutability       Files in /sources/ have no `updated:` field
  - captured_by_present       Every page has `captured_by:`
  - orphan                    Page has no incoming wikilinks/refs from other
                              pages (excluding /sources/ which are referenced
                              via frontmatter and /inbox/ which is staging)

Output
------
- Default: human-readable, grouped by check, with file:line pointers
- --json: machine-readable for CI
- Exit code = error count (0 = clean), or warning count too if --strict

Scope
-----
Skips: .state/, _archive/, _conflicts/, .obsidian/, .git/, .processed/, .incoming/
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import _fm_validate  # noqa: E402

try:
    from _department_vocab import DEFAULT_DEPTS, load_department_slugs
except Exception:  # pragma: no cover - linter must still run if helper missing
    DEFAULT_DEPTS = {
        "ai-office", "marketing", "hr", "it-ops", "finance",
        "office-of-ceo", "engineering", "training", "iso", "pm",
    }

    def load_department_slugs() -> set[str]:
        return set(DEFAULT_DEPTS)

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# ── Tables ────────────────────────────────────────────────────────────────

LOCKED_DEPTS = load_department_slugs()

# Required on every page regardless of type
COMMON_REQUIRED = ["type", "title", "slug", "created"]

# Required additionally on content-bearing types (audit chain). Structural
# types like `department` federation stubs don't carry these.
CONTENT_TYPE_REQUIRED = ["captured_by", "audience"]

TYPE_EXTRA_REQUIRED = {
    "decision":  ["status", "owner"],
    "project":   ["status", "owner"],
    "vendor":    ["status", "confidence"],
    "pulse":     ["confidence"],
    "question":  ["status"],
    "source":    ["source_type"],
    "presentation": ["status"],
}

# v2.31.0: a decision whose meeting named no decider says so
# (`attribution: not-recorded`, or `unconfirmed-speaker` when the binding
# withdrew the speaker) instead of crediting the person who ran the sync, so
# its empty `owner:` is valid.
ATTRIBUTION_NOT_RECORDED = {"not-recorded", "unconfirmed-speaker"}

# Content-bearing types (carry audience + captured_by). Per Michael's
# CLAUDE.md vocabulary.
CONTENT_TYPES = {
    "decision", "project", "vendor", "concept", "process",
    "lesson", "pulse", "brief", "question", "source", "person",
    "client", "presentation",
}

# Structural types — federation stubs, maps, references, indexes, and template
# scaffolding. Don't require captured_by/audience.
# `meeting-link`: legacy pointer type retained so old vaults lint before the
# meeting canonical backfill removes person-scoped meeting aliases/stubs.
STRUCTURAL_TYPES = {
    "department", "transcript", "meeting-link",
    "moc", "reference", "skill-reference", "index", "country",
}

KNOWN_TYPES = CONTENT_TYPES | STRUCTURAL_TYPES

# Folder → expected type. None means "any type is OK in this folder".
# Single-vault layout (rewrite 2026-05-14): everything is one repo, with
# per-person content under `people/<slug>/`.
FOLDER_EXPECTED_TYPE = {
    # Canonical top-level dirs plus lead-vault-compatible extensions.
    "decisions":            "decision",
    "projects":             "project",
    "processes":            "process",
    "lessons":              "lesson",
    "pulse":                "pulse",
    "outcomes":             "pulse",     # v2.21.0 weekly/monthly outcome reports
    "concepts":             "concept",
    "briefs":               "brief",
    "questions":            "question",
    "vendors":              "vendor",
    "clients":              "client",
    "departments":          "department",
    "presentations":        "presentation",
    "assets":               None,
    "countries":            "country",
    "people":               None,        # mix of person stubs + per-person subtrees
    "entities/clients":     "client",    # lead-vault-compatible sub-category
    "entities/departments": None,        # canonical sub-category (federation stubs)
    "inbox":                None,        # canonical (triage staging)
    "sources":              "source",    # canonical (dept-shared raw sources)
    # Canonical vault-root `sources/` subfolders (standardized 2026-05-22 —
    # v1.3.0 template).
    "sources/articles":     "source",
    "sources/meetings":     None,        # source meeting pages + legacy meeting-link stubs
    "sources/misc":         "source",
    "sources/linear":       "source",
    "sources/monday":       "source",
    "sources/notion":       "source",
    # Deprecated — replaced by canonical top-level equivalents. Lint still
    # groks the type but emits a deprecation warning below.
    "entities/internal":    "person",    # → people/<slug>.md
    "entities/external":    "person",    # → people/<slug>.md
    "entities/vendors":     "vendor",    # → vendors/<slug>.md
}

# Canonical top-level dirs — the linter's source of truth for "this is a
# real section".
CANONICAL_SECTIONS = {
    "decisions", "projects", "vendors", "concepts", "processes", "people",
    "lessons", "pulse", "questions", "briefs", "countries", "outcomes",
    "clients", "departments", "presentations", "assets", "review",
    "entities/clients", "entities/departments",
    "inbox", "sources",
    # Canonical vault-root sources/ subfolders (v1.3.0 — 2026-05-22).
    "sources/articles", "sources/meetings", "sources/misc",
    "sources/linear", "sources/monday", "sources/notion",
}

# Deprecated paths — writes here trigger a `deprecated_folder` warning. Use
# the canonical top-level equivalent instead (see CLAUDE.md §2).
DEPRECATED_FOLDERS = {"entities/internal", "entities/external", "entities/vendors"}

VALID_AUDIENCE_SCALAR = {"personal", "department", "org", "ceo-only", "self"}
SKIP_DIRS = {".state", "_archive", "_conflicts", ".obsidian", ".git", ".claude",
             "drafts", "review",
             ".processed", ".incoming", ".originals", ".swept"}

# Vault meta files — not knowledge pages, no frontmatter expected
VAULT_META_FILES = {
    "log.md", "index.md", "CLAUDE.md", "AGENTS.md", "README.md",
    "BOOTSTRAP.md", "CHANGELOG.md", "TEMPLATE-VERSION", "BOOTSTRAPPED-FROM-VERSION",
}

# Local-only generated files inside people/<slug>/ are operational artifacts,
# not knowledge pages. They are gitignored or overwritten by reports.
PERSON_LOCAL_ONLY_FILES = {
    ".review-queue.md",
    ".last-run-report.md",
    ".last-run-diagnostic-report.md",
}

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DATE_PREFIX_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-")
GENERIC_ARTIFACT_PREFIX_RE = re.compile(r"^(?:q|question|finding|lesson|decision)-")
WIKILINK_RE = re.compile(r"\[\[([^\]|\n]+?)(?:\|[^\]]*)?\]\]")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.DOTALL)
HEADING_RE = re.compile(r"^##\s+(.+)$", re.MULTILINE)
SEMANTIC_FILENAME_FOLDERS = {
    "decisions", "lessons", "questions", "pulse", "sources/misc",
    "presentations",
}
MAINTENANCE_REPORT_STEM_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}-(?:lint|evolution-candidates|remediation-candidates)$"
)

LESSON_OBSERVATION_HEADINGS = {
    "what happened", "what we observed", "what we learned",
    "what kept happening", "what went wrong first, and why",
    "executive summary", "the three tiers",
}
LESSON_PATTERN_HEADINGS = {
    "the lesson", "lesson learned", "the pattern", "why the old assumption failed",
    "the decision", "operating decision", "the two complementary disciplines",
}
LESSON_SIGNIFICANCE_HEADINGS = {
    "why it matters", "why this matters", "why this matters to janus",
    "why this direction", "why this is non-obvious",
    "why this matters for instance design",
}
LESSON_APPLICATION_HEADINGS = {
    "implications", "operational guidance", "how to apply",
    "what we changed", "going forward", "what changes in the project management rollout",
    "practical guidance until the architecture changes", "practical sequence",
    "training implication", "cross-cutting application",
}
LESSON_RISK_HEADINGS = {"watch for", "watch-for", "open questions"}
LESSON_GRAPH_HEADINGS = {
    "related", "related decisions", "related tools and implications",
    "cross-references", "related supporting signal", "iso connection",
    "confidence and owner", "key quote",
}


# ── Parsing helpers (no PyYAML dep) ────────────────────────────────────────

def parse_frontmatter(text: str) -> tuple[dict | None, str]:
    """Return (frontmatter_dict, body_text). If no frontmatter, returns (None, text)."""
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None, text
    fm_text = m.group(1)
    body = m.group(2)
    fm: dict[str, object] = {}
    for line in fm_text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            if not inner:
                fm[key] = []
            else:
                fm[key] = [item.strip().strip("\"'") for item in inner.split(",")]
        elif value.startswith('"') and value.endswith('"'):
            fm[key] = value[1:-1]
        elif value.startswith("'") and value.endswith("'"):
            fm[key] = value[1:-1]
        else:
            fm[key] = value
    return fm, body


def folder_path_for(rel: Path) -> str:
    """Return the longest folder key in FOLDER_EXPECTED_TYPE that prefixes
    this file's directory path (forward-slash form). Returns "" if no match."""
    rel_dir = "/".join(rel.parts[:-1])  # everything but filename
    best = ""
    for key in FOLDER_EXPECTED_TYPE:
        if rel_dir == key or rel_dir.startswith(key + "/"):
            if len(key) > len(best):
                best = key
    return best


def audience_valid(value: object) -> bool:
    """Accept scalar 'personal'/'department'/'org'/'ceo-only',
    list forms like ['department'], or 'departments:x,y' / ['departments:x,y']."""
    if isinstance(value, list):
        return all(audience_valid(v) for v in value)
    if not isinstance(value, str):
        return False
    v = value.strip().strip("[]").strip("\"'")
    if v in VALID_AUDIENCE_SCALAR:
        return True
    if v.startswith("departments:"):
        depts = [d.strip() for d in v.removeprefix("departments:").split(",") if d.strip()]
        return all(d in LOCKED_DEPTS for d in depts)
    return False


def audience_departments(value: object) -> list[str]:
    """Extract the departments referenced inside an audience value, for vocab check."""
    if isinstance(value, list):
        deps: list[str] = []
        for v in value:
            deps.extend(audience_departments(v))
        return deps
    if not isinstance(value, str):
        return []
    v = value.strip().strip("[]").strip("\"'")
    if v.startswith("departments:"):
        return [d.strip() for d in v.removeprefix("departments:").split(",") if d.strip()]
    return []


def list_values(raw: object) -> list[str]:
    """Coerce a frontmatter value to a list of strings."""
    if raw is None or raw == "":
        return []
    if isinstance(raw, list):
        return [str(x).strip() for x in raw if str(x).strip()]
    s = str(raw).strip().strip("[]")
    if not s:
        return []
    return [v.strip().strip("\"'") for v in s.split(",") if v.strip()]


def link_key(target: str) -> str:
    """Normalize a wikilink target to how Obsidian actually resolves it: drop
    the `|alias` and `#heading`/`#^block` suffix, take the final path segment
    (Obsidian resolves `[[folder/note]]` by note name too), strip a trailing
    `.md`, and lowercase (Obsidian link resolution is case-insensitive).

    This is the join key for deciding whether a `[[…]]` resolves and whether a
    page has incoming references. It accepts slug-form, filename-stem,
    aliased, and path-qualified links alike — matching real Obsidian behavior
    instead of the old slug-only rule that reported title-style links (e.g.
    `[[The Data Dictionary]]`) as broken when they resolve fine in Obsidian
    (audit 2026-07-03)."""
    t = target.split("|", 1)[0].split("#", 1)[0].strip().rstrip("\\")
    t = t.rsplit("/", 1)[-1]
    if t.lower().endswith(".md"):
        t = t[:-3]
    return t.strip().lower()


def lesson_quality_reasons(slug: str, fm: dict, body: str) -> list[str]:
    """Return reasons an active lesson does not match the Prime Radiant style.

    The curated lessons are intentionally not one template. They do, however,
    share a house shape: substantial explanatory body, multiple section roles,
    evidence/source links, graph links, and no thin meeting-finding artifacts.
    """
    reasons: list[str] = []
    body_len = len(body.strip())
    headings = [h.strip().lower() for h in HEADING_RE.findall(body)]
    heading_set = set(headings)
    sources = list_values(fm.get("sources"))
    related = list_values(fm.get("related"))
    body_wikilinks = WIKILINK_RE.findall(body)
    body_quotes = re.findall(r"^>\s+", body, re.MULTILINE)

    if "-finding-" in slug or slug.startswith("finding-"):
        reasons.append("slug looks like generated meeting finding, not a curated lesson")
    if len(headings) < 4:
        reasons.append(f"too few lesson sections ({len(headings)} headings; expected >=4)")
    has_evidence = bool(sources) or len(body_wikilinks) >= 2 or bool(body_quotes) or (body_len >= 5000 and len(related) >= 3)
    if not has_evidence:
        reasons.append("missing evidence/source links or equivalent body evidence")
    if not related:
        reasons.append("missing related graph links")

    roles = 0
    roles += int(bool(heading_set & LESSON_OBSERVATION_HEADINGS))
    roles += int(bool(heading_set & LESSON_PATTERN_HEADINGS))
    roles += int(bool(heading_set & LESSON_SIGNIFICANCE_HEADINGS))
    roles += int(bool(heading_set & LESSON_APPLICATION_HEADINGS))
    roles += int(bool(heading_set & LESSON_RISK_HEADINGS))
    roles += int(bool(heading_set & LESSON_GRAPH_HEADINGS))
    if roles < 3:
        reasons.append(f"lesson lacks enough house-style section roles ({roles}/6; expected >=3)")
    rich_compact_lesson = (
        body_len >= 1200
        and len(headings) >= 5
        and bool(sources)
        and bool(related)
        and has_evidence
        and roles >= 4
    )
    if body_len < 2200 and not rich_compact_lesson:
        reasons.append(f"body too thin for a lesson ({body_len} chars; expected >=2200, or >=1200 with strong structure/evidence)")

    if "## finding" in body.lower() and "## source" in body.lower() and len(headings) <= 3:
        reasons.append("thin `Finding/Source` meeting artifact; keep in meeting note or archive")
    return reasons


# ── Corruption signatures (2.18.1) ───────────────────────────────────────
#
# A reviewer traced real page corruption — a complete second document spliced
# into the middle of a page's `## Sources`, and a frontmatter key `sources:`
# renamed to `stub_filled_at:` — to Obsidian Sync's character-level three-way
# merge running on the same files as Obsidian Git and janus-brain's writers.
# The two corruption checks make that damage visible (warn only; nothing is
# rewritten).
#
# v2.31.0: the configuration check names what is actually risky: two tools
# moving the same files into one git working tree. Obsidian Sync on its own is
# not the problem. AI Office uses it on purpose (since 2026-09-28): Sync
# carries the vault between Jehad's Mac and Michael's laptop, and only
# Michael's laptop runs git on it (Jehad's Mac is `single_writer: true`). The
# check stays quiet on that arrangement: on a laptop that runs no git on the
# vault, and on the laptop of the one committer a department records with
# `sync: obsidian` in departments.yaml. It warns where Sync and git both move
# the files on this laptop and nothing records one laptop as the committer.

SYNC_CHECK = "obsidian-sync-enabled-on-git-vault"
EMBEDDED_FM_CHECK = "embedded-frontmatter-block"
REPEATED_H1_CHECK = "repeated-title-h1"
_FENCE_LINE_RE = re.compile(r"^[ \t]{0,3}(```|~~~)")
_FM_KEY_LINE_RE = re.compile(r"^([a-z_][a-z0-9_-]*):(?:[ \t]|$)")
_FM_CONT_LINE_RE = re.compile(r"^(?:[ \t]+\S|-[ \t]+\S|-$)")
_COMMON_FM_KEYS = {
    "type", "slug", "title", "created", "updated", "sources", "related",
    "status", "audience", "captured_by", "sensitivity", "aliases", "tags",
    "source_type", "departments", "stub_filled_at", "stub_fill_body_sha",
}
_H1_LINE_RE = re.compile(r"^#[ \t]+(.+?)[ \t]*#*[ \t]*$")


SYNC_CHOICE = ("Two tools move the same files on this vault: Obsidian Sync and git. Choose one per vault "
               "(git on every laptop, OR Obsidian Sync to one laptop that commits).")
DEPT_ROSTER = SCRIPT_DIR.parent / "config" / "departments.yaml"
_ORIGIN_DEPT_RE = re.compile(r"janus-prime-radiant-([a-z0-9-]+?)(?:\.git)?/?$")


def _json_file(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _single_writer_here() -> bool:
    """`single_writer: true` (or JB_SINGLE_WRITER=1): janus-brain runs no git
    on this vault on this laptop; a teammate's laptop (or the Obsidian Git
    plugin) commits it. Same reading as release-selfcheck.py."""
    env = os.environ.get("JB_SINGLE_WRITER", "")
    if env in ("0", "1"):
        return env == "1"
    try:
        import _autopilot_config as ac
        return str(ac.load_config().get("single_writer", "")).strip().lower() in ("true", "yes", "on", "1")
    except Exception:  # noqa: BLE001 - a config problem must never stop lint
        return False


def _obsidian_git_automatic(vault: Path) -> bool:
    """The Obsidian Git plugin is ENABLED here and commits or pulls on its own.
    Its data.json alone proves nothing: it stays behind when the plugin is
    turned off (AI Office on Jehad's Mac: data.json with autoPullOnBoot, and
    an empty community-plugins.json)."""
    enabled = _json_file(vault / ".obsidian" / "community-plugins.json")
    if not (isinstance(enabled, list) and "obsidian-git" in enabled):
        return False
    try:
        import _obsidian_git_state as og
        return og.auto_settings(vault)[0] in (0, 3, 4)
    except Exception:  # noqa: BLE001
        return True


def _origin_url(vault: Path) -> str:
    """remote.origin.url from the clone's config file, read without running git."""
    gitdir = vault / ".git"
    try:
        if gitdir.is_file():
            ref = gitdir.read_text(encoding="utf-8").strip()
            if not ref.startswith("gitdir:"):
                return ""
            gitdir = Path(ref[7:].strip())
            gitdir = gitdir if gitdir.is_absolute() else vault / gitdir
            common = gitdir / "commondir"
            if common.is_file():
                gitdir = gitdir / common.read_text(encoding="utf-8").strip()
        lines = (gitdir / "config").read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return ""
    section = ""
    for line in lines:
        head = re.match(r'\s*\[\s*([^\]]+?)\s*\]', line)
        if head:
            section = head.group(1).replace('"', "").lower()
            continue
        m = re.match(r"\s*url\s*=\s*(\S+)", line, re.I)
        if m and section == "remote origin":
            return m.group(1)
    return ""


def _person_departments(person: str, roster_file: Path) -> list[str]:
    """`departments:` of the person under `people:` in departments.yaml."""
    section, cur = "", None
    try:
        lines = roster_file.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    for raw in lines:
        line = re.sub(r"\s+#.*$", "", raw).rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith((" ", "-")):
            section, cur = line.rstrip(":").strip(), None
            continue
        m = re.match(r"\s*-\s+slug:\s*([a-z0-9-]+)", line)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r"\s+departments:\s*\[([^\]]*)\]", line)
        if m and section == "people" and cur == person:
            return [x.strip() for x in m.group(1).split(",") if x.strip()]
    return []


def _this_person(vault: Path, person: str) -> str:
    if person and person != "unknown":
        return person
    data = _json_file(vault / ".state" / "last-status.json")
    slug = str(data.get("person_slug") or "") if isinstance(data, dict) else ""
    return slug or os.environ.get("JB_PERSON", "")


def sync_committer(vault: Path, person: str = "", roster_file: Path = DEPT_ROSTER) -> tuple[str, str]:
    """(department, committer) when the vault's department records that Obsidian
    Sync carries the vault to ONE laptop that commits (`sync: obsidian`; the
    committer is `committer:`, else the curator). ("", "") otherwise."""
    try:
        import _rulebook
        depts = _rulebook.dept_settings(roster_file)
    except Exception:  # noqa: BLE001
        return "", ""
    m = _ORIGIN_DEPT_RE.search(_origin_url(vault))
    dept = m.group(1) if m and m.group(1) in depts else ""
    if not dept and person:
        dept = next((d for d in _person_departments(person, roster_file) if d in depts), "")
    settings = depts.get(dept) or {}
    if settings.get("sync", "").lower() != "obsidian":
        return "", ""
    return dept, settings.get("committer") or settings.get("curator") or ""


def obsidian_sync_on_git_vault(vault: Path, person: str = "", roster_file: Path = DEPT_ROSTER) -> str | None:
    """Warning text when Obsidian Sync and git both move this vault's files on
    this laptop and nothing records it as a one-committer Sync vault."""
    obsidian = vault / ".obsidian"
    core = _json_file(obsidian / "core-plugins.json")
    # Obsidian >= 1.x stores {"plugin-id": bool}; older builds a list of ids.
    if isinstance(core, dict):
        sync_on = core.get("sync") is True
    elif isinstance(core, list):
        sync_on = "sync" in core
    else:
        sync_on = False
    if not sync_on:
        return None
    community = _json_file(obsidian / "community-plugins.json")
    plugin_on = isinstance(community, list) and "obsidian-git" in community
    if not ((vault / ".git").exists() or plugin_on):
        return None                      # Sync only: one tool moves the files
    if _single_writer_here() and not _obsidian_git_automatic(vault):
        return None                      # this laptop runs no git on the vault: Sync brings it here
    person = _this_person(vault, person)
    dept, committer = sync_committer(vault, person, roster_file)
    if dept and committer and person == committer:
        return None                      # the one laptop that commits what Sync carries to it
    if dept and committer:
        return (f"{SYNC_CHOICE} The {dept} department moves this vault by Obsidian Sync to {committer}'s laptop, "
                "which commits it, but this laptop also runs git on it. If this laptop only receives the vault by "
                "Sync, set `single_writer: true` in ~/.config/janus-brain/autopilot.yaml here (and keep the "
                "Obsidian Git plugin's automatic commit and pull off).")
    return (f"{SYNC_CHOICE} On this laptop Obsidian Sync is on and git also commits or pulls the same files, so "
            "the two can undo each other's changes. If Sync carries the vault to one laptop that commits, "
            "record that laptop's person as the department's committer (`sync: obsidian` in janus-brain's "
            "departments.yaml) and set `single_writer: true` in ~/.config/janus-brain/autopilot.yaml on every "
            "other laptop. If every laptop uses git instead, this vault does not need Obsidian Sync.")


def corruption_exempt(rel_posix: str) -> bool:
    """Extracted source notes legitimately hold several documents/H1s."""
    parts = rel_posix.split("/")
    if ".incoming" in parts:
        return True
    return len(parts) >= 3 and parts[0] == "people" and parts[2] == "sources"


def _unfenced_lines(body: str) -> list[tuple[int, str]]:
    out = []
    in_fence = False
    for n, line in enumerate(body.splitlines(), 1):
        if _FENCE_LINE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append((n, line))
    return out


def embedded_frontmatter_line(body: str) -> int | None:
    """Body line of a second frontmatter-shaped block (`---`, keys, `---`)."""
    lines = _unfenced_lines(body)
    for i, (n, line) in enumerate(lines):
        if line.rstrip() != "---":
            continue
        keys: list[str] = []
        closed = False
        for _, nxt in lines[i + 1:i + 60]:
            if nxt.rstrip() == "---":
                closed = True
                break
            if not nxt.strip():
                continue
            m = _FM_KEY_LINE_RE.match(nxt)
            if m:
                keys.append(m.group(1))
                continue
            if keys and _FM_CONT_LINE_RE.match(nxt):
                continue
            break
        if closed and len(keys) >= 2 and _COMMON_FM_KEYS.intersection(keys):
            return n
    return None


def _norm_title(value: str) -> str:
    return re.sub(r"\s+", " ", str(value or "").strip().strip("\"'")).casefold()


def repeated_title_h1(fm: dict, body: str) -> int:
    """How many H1 lines equal the page's own title (0 if the title is unknown)."""
    h1s = [_norm_title(m.group(1)) for _, ln in _unfenced_lines(body)
           for m in [_H1_LINE_RE.match(ln)] if m]
    title = _norm_title(fm.get("title") or "") or (h1s[0] if h1s else "")
    if not title:
        return 0
    return sum(1 for h in h1s if h == title)


def corruption_issues(rel_posix: str, fm: dict, body: str, label: str = "") -> list["Issue"]:
    label = label or rel_posix
    if corruption_exempt(rel_posix):
        return []
    out = []
    line = embedded_frontmatter_line(body)
    if line is not None:
        out.append(Issue(
            "warn", EMBEDDED_FM_CHECK, label,
            f"page body contains a second frontmatter block (body line {line}): "
            "a `---` fence followed by `key: value` lines and another `---`. "
            "This is the signature of a document spliced into the page by a "
            "sync merge; review the page history and restore the original."))
    count = repeated_title_h1(fm, body)
    if count >= 2:
        out.append(Issue(
            "warn", REPEATED_H1_CHECK, label,
            f"the page's own title appears as an H1 {count} times — the page "
            "content has probably been duplicated (sync merge or a writer "
            "appending its whole output again); review the page history."))
    return out


# ── Issue model ───────────────────────────────────────────────────────────

# Path classification for per-section rule sets (Fix 2.15)
RELAXED_PATTERNS = (
    re.compile(r"^people/[^/]+/sources(/|$)"),
    # Legacy person-scoped meeting notes remain relaxed only so migration can
    # run cleanly; new output must use sources/meetings/.
    re.compile(r"^people/[^/]+/meetings(/|$)"),
    # `sources/meetings/` holds canonical meeting intelligence pages and may
    # still contain legacy `meeting-link` stubs before backfill.
    re.compile(r"^sources/meetings(/|$)"),
)
MINIMAL_PATTERNS = (re.compile(r"^inbox(/|$)"),)
# Checks that get downgraded error->warn under RELAXED rules. We keep
# frontmatter_present, frontmatter_parseable, and type_set as hard errors
# even under relaxed rules (the bare minimum to remain a knowledge page).
RELAXED_DOWNGRADE = {
    "required_fields",
    "slug_matches_filename",
    "folder_type_match",
    "audience_valid",
    "departments_in_vocab",
    "slug_unique",
    "wikilinks_resolve",
}


def rule_set_for(rel_posix: str) -> str:
    """Return 'strict' | 'relaxed' | 'minimal' for a vault-relative posix path."""
    for pat in RELAXED_PATTERNS:
        if pat.search(rel_posix):
            return "relaxed"
    for pat in MINIMAL_PATTERNS:
        if pat.search(rel_posix):
            return "minimal"
    return "strict"


_LINT_EXCLUDE_CACHE: dict[str, list[str]] = {}


def _load_lint_excludes() -> dict[str, list[str]]:
    """Lysander 2026-06-18: read lint.{language,wikilink,slug_unique}_exclude_paths
    from autopilot.yaml. Cached after first call (per process).
    """
    global _LINT_EXCLUDE_CACHE
    if _LINT_EXCLUDE_CACHE:
        return _LINT_EXCLUDE_CACHE
    out: dict[str, list[str]] = {
        "language_exclude_paths": [],
        "wikilink_exclude_paths": [],
        "slug_unique_exclude_paths": [],
        "raw_source_exclude_paths": [],
    }
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from _autopilot_config import load_config  # type: ignore
        cfg = load_config()
        lint_cfg = (cfg or {}).get("lint") or {}
        for key in out:
            v = lint_cfg.get(key)
            if isinstance(v, list):
                out[key] = [str(x) for x in v if x]
    except Exception:
        pass
    _LINT_EXCLUDE_CACHE = out
    return out


def _matches_glob(rel_posix: str, globs: list[str]) -> bool:
    import fnmatch
    return any(fnmatch.fnmatch(rel_posix, g) for g in globs)


# Vault settings (config/retired-pages.md, config/index-areas.md): top level only.
# A folder named config deeper down (a laptop source folder) is content.
TOP_LEVEL_SKIP = {"config"}


def should_skip_markdown(rel: Path, md: Path) -> bool:
    """Return True for markdown files that are not knowledge pages."""
    if any(p in SKIP_DIRS for p in rel.parts) or (rel.parts and rel.parts[0] in TOP_LEVEL_SKIP):
        return True
    if md.name == "_template.md":
        return True
    # Private subtrees are local-only, including legacy shapes such as
    # private/people/<slug>/... from older remediations.
    if "private" in rel.parts:
        return True
    if md.name in VAULT_META_FILES:
        return True
    if len(rel.parts) >= 3 and rel.parts[0] == "people" and md.name in PERSON_LOCAL_ONLY_FILES:
        return True
    # Per-person log shards (Initiative A, 2026-06-11): `log/<slug>.md` and
    # `log/index.md` are operational change-log files, not knowledge pages.
    if len(rel.parts) >= 1 and rel.parts[0] == "log":
        return True
    # Migration sidecar from migrate-log-to-per-person.py.
    if md.name.startswith("log.md.migrated-"):
        return True
    return False


# Third-party trees (v2.31.0): a project folder in someone's outputs/ carries
# node_modules/ with thousands of package READMEs. They are never pages, at any
# depth; Lysander's vault showed 5,709 lint errors, most from
# people/lysander-liu/outputs/**/node_modules/**/*.md, which git already ignores.
VENDOR_DIRS = {"node_modules", "bower_components", "jspm_packages", ".venv", "venv", ".tox",
               "__pycache__", "site-packages", ".pytest_cache", ".mypy_cache", ".next", ".nuxt",
               ".svelte-kit", ".turbo", ".parcel-cache"}


def git_ignored(vault: Path, rels: list[str]) -> set[str]:
    """Vault-relative POSIX paths the vault's git ignores (its .gitignore files
    at any depth, .git/info/exclude). One `git check-ignore --stdin` for the
    whole vault; a tracked file is never reported ignored. Empty set when the
    vault is not a git repository or git is unavailable: lint then checks
    everything, as before."""
    if not rels or not (vault / ".git").exists():
        return set()
    try:
        from _git_resolve import git_exe  # type: ignore
        git = git_exe(vault)
    except Exception:  # noqa: BLE001 - lint must run without the helper
        git = "git"
    try:
        import subprocess
        proc = subprocess.run(
            [git, "-C", str(vault), "check-ignore", "-z", "--stdin"],
            input="\0".join(rels).encode("utf-8"), capture_output=True, timeout=120,
        )
    except Exception:  # noqa: BLE001
        return set()
    if proc.returncode not in (0, 1):   # 0: some ignored, 1: none, else no usable repo
        return set()
    return {p for p in proc.stdout.decode("utf-8", "replace").split("\0") if p}


def iter_markdown(vault: Path):
    """Crash-tolerant .md walk. Path.rglob dies on the first unreadable
    directory (Windows MAX_PATH inside .originals/ — issue #42); this prunes
    SKIP_DIRS and VENDOR_DIRS at walk time and skips unreadable dirs instead
    of raising. Pages the vault's git ignores are not content (v2.31.0)."""
    found: list[tuple[Path, str]] = []
    for dirpath, dirnames, filenames in os.walk(vault, onerror=lambda _e: None):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and d not in VENDOR_DIRS]
        for name in filenames:
            if name.endswith(".md"):
                md = Path(dirpath) / name
                try:
                    found.append((md, md.relative_to(vault).as_posix()))
                except ValueError:
                    found.append((md, ""))
    ignored = git_ignored(vault, [rel for _md, rel in found if rel])
    for md, rel in found:
        if rel not in ignored:
            yield md


def is_person_self_page(rel: Path, slug: str) -> bool:
    """people/<slug>/self.md intentionally has slug=<slug>, not slug=self."""
    return len(rel.parts) == 3 and rel.parts[0] == "people" and rel.parts[2] == "self.md" and slug == rel.parts[1]


class Issue:
    __slots__ = ("severity", "check", "file", "message")

    def __init__(self, severity: str, check: str, file: str, message: str):
        self.severity = severity
        self.check = check
        # Vault paths are always written with `/`, as git prints them: the
        # publish gate matches them against `git status`, and the private-path
        # filters look for `/private/`. Windows paths used to keep `\`.
        self.file = file.replace("\\", "/") if os.sep == "\\" and isinstance(file, str) else file
        self.message = message

    def to_dict(self) -> dict:
        return {"severity": self.severity, "check": self.check, "file": self.file, "message": self.message}


# ── Main lint pass ────────────────────────────────────────────────────────

NUMBERED_FOLDER_RE = re.compile(r"^[0-9]+[\s._-]+")


def lint(vault: Path, person: str = "") -> list[Issue]:
    issues: list[Issue] = []
    files_by_slug: dict[str, list[Path]] = defaultdict(list)
    excl = _load_lint_excludes()
    wl_excl = excl["wikilink_exclude_paths"]
    su_excl = excl["slug_unique_exclude_paths"]
    raw_excl = excl["raw_source_exclude_paths"]

    # Folder-hygiene check: no leading-digit prefixes on top-level dirs.
    # Janus rule (2026-06-17): clean names only — `01 Projects/` is verboten.
    # Warn-level only; we never auto-rename (wikilinks would break). Use
    # scripts/rename-numbered-folders.py to propose human-reviewed renames.
    try:
        for child in sorted(vault.iterdir()):
            if not child.is_dir():
                continue
            if child.name in SKIP_DIRS or child.name.startswith("."):
                continue
            if NUMBERED_FOLDER_RE.match(child.name):
                issues.append(Issue(
                    "warn", "numbered_folder", child.name + "/",
                    f"numbered folder detected at `{child.name}/`; rename to "
                    "remove leading digits (Janus convention: clean names only). "
                    "Use scripts/rename-numbered-folders.py --vault <path> "
                    "--dry-run to generate a rename proposal.",
                ))
    except OSError:
        pass

    sync_warning = obsidian_sync_on_git_vault(vault, person)
    if sync_warning:
        issues.append(Issue("warn", SYNC_CHECK, ".obsidian/core-plugins.json", sync_warning))

    # v2.30.0: the layered rulebook (size, hand edits, release, dead section
    # numbers, waiting rule ideas). Silent until a vault has moved to it.
    try:
        import _rulebook
        for sev, check, rel, msg in _rulebook.checks(vault):
            issues.append(Issue(sev, check, rel, msg))
    except Exception:  # noqa: BLE001 - a rulebook check must never stop lint
        pass

    # Transition check (Initiative A, 2026-06-11): if legacy log.md still
    # carries real entries (i.e. is not just a redirect stub), warn — don't
    # error. Migration is run by scripts/migrate-log-to-per-person.py.
    legacy_log = vault / "log.md"
    if legacy_log.exists():
        try:
            _t = legacy_log.read_text(encoding="utf-8", errors="replace")
        except Exception:
            _t = ""
        if _t and "type: log-redirect" not in _t and re.search(
            r"^## \[\d{4}-\d{2}-\d{2} \d{2}:\d{2}\] (ingest|batch-ingest|query|lint|scaffold)\b",
            _t, re.MULTILINE,
        ):
            issues.append(Issue(
                "warn", "log_legacy", "log.md",
                "legacy log.md still has entries — run "
                "scripts/migrate-log-to-per-person.py --vault <vault> to shard "
                "into log/<slug>.md (Initiative A, 2026-06-11). Accepted during transition.",
            ))
    fm_by_file: dict[Path, dict] = {}
    body_by_file: dict[Path, str] = {}
    incoming_refs: dict[str, int] = defaultdict(int)
    # Resolution index (audit 2026-07-03): every normalized key a wikilink can
    # legitimately point at — slug, filename stem, and aliases — matching how
    # Obsidian resolves links, not the old slug-only rule.
    resolvable_keys: set[str] = set()
    keys_by_file: dict[Path, set[str]] = {}

    # ── Pass 1: collect frontmatter + slug index ───────────────────────────
    for md in iter_markdown(vault):
        rel = md.relative_to(vault)
        if should_skip_markdown(rel, md):
            # Meta files are not knowledge pages, but Obsidian can still
            # resolve links such as [[index]] or [[README]]. Keep their stems
            # in the resolver so lint doesn't report false broken links.
            if md.name in VAULT_META_FILES:
                resolvable_keys.add(link_key(md.stem))
            continue  # not a knowledge page; no frontmatter expected
        try:
            text = md.read_text(encoding="utf-8", errors="replace")
        except (OSError, TimeoutError):
            issues.append(Issue("error", "read_failure", str(rel), "file unreadable"))
            continue

        fm, body = parse_frontmatter(text)
        # v2.32.0: the line parser above accepts what Obsidian rejects ("Invalid
        # properties": a glued fence, an unquoted ": ", a half-quoted title).
        # repair-frontmatter-duplicates.py mends these at every maintenance pass,
        # so one still here could not be mended (a block that never closes).
        bad_fm = _fm_validate.problems(text.lstrip("\ufeff"))
        if bad_fm:
            issues.append(Issue("error", "frontmatter_parseable", str(rel),
                                "Obsidian shows Invalid properties: "
                                + ", ".join(f"{b['fault']} (line {b['line']})" for b in bad_fm[:3])))
        if fm is None:
            # Obsidian resolves a link by file name whether or not the page has
            # properties: the missing frontmatter is reported below, but links to
            # the page are not broken (v2.24.0: the generated index linked four
            # such pages and each link was reported as broken).
            resolvable_keys.add(link_key(md.stem))
            # Raw import trees (lint.raw_source_exclude_paths) hold foreign
            # files that were never Prime Radiant pages — frontmatter absence
            # there is expected, not an error (PM vault: 4,798 → ~280 errors).
            rp = str(rel).replace("\\", "/")
            if not (raw_excl and _matches_glob(rp, raw_excl)):
                issues.append(Issue("error", "frontmatter_present", str(rel),
                                    "no frontmatter (missing leading '---' block)"))
            continue
        fm_by_file[md] = fm
        body_by_file[md] = body
        slug = str(fm.get("slug", "")).strip()
        if slug:
            files_by_slug[slug].append(md)
        # Build the resolution index: this page answers to its filename stem,
        # its slug, and any aliases (all normalized via link_key).
        keys = {link_key(md.stem)}
        if slug:
            keys.add(link_key(slug))
        for al in list_values(fm.get("aliases")):
            keys.add(link_key(al))
        keys.discard("")
        keys_by_file[md] = keys
        resolvable_keys |= keys

    # ── Pass 2: per-file checks + build incoming refs ──────────────────────
    for md, fm in fm_by_file.items():
        rel = md.relative_to(vault)
        rel_str = str(rel)
        body = body_by_file[md]
        ftype = str(fm.get("type", "")).strip()
        slug = str(fm.get("slug", "")).strip()

        # Rosa 2026-07-01: raw ingested source material (extracted PDFs, DOCX,
        # foreign-vault notes) is not authored content. Skip content-quality
        # checks — the extractor sets frontmatter and slug shape, not the user.
        # Wikilink checks are gated separately below via wl_excl.
        _rel_posix_check = rel.as_posix()
        if raw_excl and _matches_glob(_rel_posix_check, raw_excl):
            continue

        issues.extend(corruption_issues(_rel_posix_check, fm, body, rel_str))

        # v2.20.0: the vaultmd merge driver resolved a both-sides edit on this
        # page automatically. A WARNING (never an error: the publish gate
        # blocks on new errors, and every auto-merged page would block itself).
        if str(fm.get("merge_review") or "").strip().lower() == "pending":
            issues.append(Issue("warn", "merge_review_pending", rel_str,
                                "two people changed this page at once and janus-brain merged it automatically "
                                "(the later `updated:` won a disagreement; both sides of an edited paragraph were "
                                "kept). Check it, then delete the `merge_review` line."))

        # type_set + known
        if not ftype:
            issues.append(Issue("error", "type_set", rel_str, "frontmatter missing `type:`"))
        elif ftype not in KNOWN_TYPES:
            issues.append(Issue("error", "type_set", rel_str,
                                f"unknown type `{ftype}` (allowed: {', '.join(sorted(KNOWN_TYPES))})"))

        # required_fields
        required = list(COMMON_REQUIRED)
        if ftype in CONTENT_TYPES:
            required += CONTENT_TYPE_REQUIRED
        if ftype in TYPE_EXTRA_REQUIRED:
            required += TYPE_EXTRA_REQUIRED[ftype]
        for key in required:
            v = fm.get(key)
            if key == "owner" and ftype == "decision" \
                    and str(fm.get("attribution") or "").strip() in ATTRIBUTION_NOT_RECORDED:
                continue  # v2.31.0: an honest "nobody was named", not a gap
            if v is None or v == "" or v == []:
                issues.append(Issue("error", "required_fields", rel_str,
                                    f"missing required `{key}:` (for type `{ftype or '<unset>'}`)"))

        # slug_matches_filename
        expected = md.stem
        # A readable file name matches the slug it spells (v2.28.10): the
        # weekly report "2026-03-30 - Week 14.md" has slug 2026-03-30-week-14.
        spelled = re.sub(r"[^a-z0-9]+", "-", expected.lower()).strip("-")
        if slug and slug != expected and slug != spelled and not is_person_self_page(rel, slug):
            issues.append(Issue("error", "slug_matches_filename", rel_str,
                                f"slug `{slug}` ≠ filename stem `{expected}`"))

        # slug_discipline
        if slug and not SLUG_RE.match(slug):
            issues.append(Issue("warn", "slug_discipline", rel_str,
                                f"slug `{slug}` not kebab-case ASCII (must match {SLUG_RE.pattern})"))

        # semantic_filename
        folder = folder_path_for(rel)
        stem = md.stem
        if folder in SEMANTIC_FILENAME_FOLDERS and not MAINTENANCE_REPORT_STEM_RE.match(stem):
            if DATE_PREFIX_RE.match(stem):
                issues.append(Issue(
                    "warn", "semantic_filename", rel_str,
                    "filename starts with a date; use a semantic slug and keep dates in frontmatter",
                ))
            elif GENERIC_ARTIFACT_PREFIX_RE.match(stem):
                issues.append(Issue(
                    "warn", "semantic_filename", rel_str,
                    "filename starts with a generic generated label; use the artifact topic instead",
                ))

        # folder_type_match
        if folder:
            expected_type = FOLDER_EXPECTED_TYPE.get(folder)
            if expected_type and ftype and ftype != expected_type:
                issues.append(Issue("error", "folder_type_match", rel_str,
                                    f"file in `{folder}/` has type `{ftype}`, expected `{expected_type}`"))
            if folder in DEPRECATED_FOLDERS:
                issues.append(Issue("warn", "deprecated_folder", rel_str,
                                    f"`{folder}/` is a pre-2026-05-14 layout; "
                                    f"move to the single-vault target (people/, vendors/, etc.)"))

        # audience_valid
        aud = fm.get("audience")
        if aud is not None and aud != "" and not audience_valid(aud):
            issues.append(Issue("error", "audience_valid", rel_str,
                                f"audience `{aud}` not in allowed forms "
                                f"(personal | department | org | ceo-only | departments:X,Y)"))

        # departments_in_vocab — check both `departments:` and audience departments
        for dept in list_values(fm.get("departments")):
            if dept not in LOCKED_DEPTS:
                issues.append(Issue("error", "departments_in_vocab", rel_str,
                                    f"`departments:` entry `{dept}` not in locked vocab "
                                    f"({', '.join(sorted(LOCKED_DEPTS))})"))
        for dept in audience_departments(aud):
            if dept not in LOCKED_DEPTS:
                issues.append(Issue("error", "departments_in_vocab", rel_str,
                                    f"audience references unknown dept `{dept}`"))

        # date_format
        for date_key in ("created", "updated"):
            d = fm.get(date_key)
            if d and not DATE_RE.match(str(d).strip().strip("\"'")):
                issues.append(Issue("warn", "date_format", rel_str,
                                    f"`{date_key}: {d}` not in YYYY-MM-DD form"))

        # source_immutability
        if folder.startswith("sources") and fm.get("updated"):
            issues.append(Issue("warn", "source_immutability", rel_str,
                                f"file in `sources/` has `updated:` — sources should be frozen at capture time"))

        # lesson_quality — curated lessons must match the living Prime Radiant
        # house style, not thin meeting-finding artifacts.
        if folder == "lessons" and ftype == "lesson":
            reasons = lesson_quality_reasons(slug, fm, body)
            if reasons:
                issues.append(Issue("error", "lesson_quality", rel_str, "; ".join(reasons)))

        # captured_by_present — only enforced as a warning for content types
        # not already caught by required_fields (i.e., types we don't want to
        # *fail* on but still want to flag for audit-chain hygiene).
        if ftype in CONTENT_TYPES and not str(fm.get("captured_by", "")).strip():
            # required_fields will have caught this as an ERROR already; skip
            # the duplicate WARN to avoid noise.
            pass

        # Collect refs for incoming-links pass (keyed by normalized link_key
        # so a link by filename/alias still counts as an incoming reference).
        # 1) wikilinks in body
        for m in WIKILINK_RE.finditer(body):
            target = m.group(1).strip()
            incoming_refs[link_key(target)] += 1
        # 2) related: and sources: frontmatter entries
        for key in ("related", "sources"):
            for s in list_values(fm.get(key)):
                # External URLs in sources: aren't slug refs
                if s.startswith("http://") or s.startswith("https://"):
                    continue
                incoming_refs[link_key(s)] += 1

    # ── Pass 3: cross-reference resolution + orphan detection ──────────────
    all_slugs = set(files_by_slug.keys())
    for md, fm in fm_by_file.items():
        rel = md.relative_to(vault)
        rel_str = str(rel)
        body = body_by_file[md]
        slug = str(fm.get("slug", "")).strip()
        rel_posix_raw = rel_str.replace("\\", "/")

        # wikilinks_resolve — every [[X]] in body must resolve
        if raw_excl and _matches_glob(rel_posix_raw, raw_excl):
            continue
        _rel_posix = rel_posix_raw
        if not (wl_excl and _matches_glob(_rel_posix, wl_excl)):
            for m in WIKILINK_RE.finditer(body):
                target = m.group(1).strip()
                # Resolve the way Obsidian does — by slug, filename stem, or
                # alias (case-insensitive, ignoring `#heading`/`|alias`).
                if target and link_key(target) not in resolvable_keys:
                    issues.append(Issue("error", "wikilinks_resolve", rel_str,
                                        f"broken wikilink `[[{target}]]` — no note resolves to it "
                                        f"(by slug, filename, or alias)"))

        # sources_resolve (and related)
        for key, sev in (("sources", "warn"), ("related", "warn")):
            for s in list_values(fm.get(key)):
                if s.startswith("http://") or s.startswith("https://"):
                    continue
                if link_key(s) not in resolvable_keys:
                    issues.append(Issue(sev, f"{key}_resolve", rel_str,
                                        f"`{key}:` entry `{s}` does not resolve to any vault file"))

        # orphan — page is isolated: no incoming refs AND no outgoing graph
        # refs. A page with useful `sources:` / `related:` / wikilinks is not
        # truly orphaned just because nothing links back yet; it is connected
        # outbound and can be handled by curation/backlink passes.
        folder = folder_path_for(rel)
        rs = rule_set_for(rel_str.replace("\\", "/"))
        is_entry_point_folder = (
            folder.startswith("sources")
            or folder == ""
            or rel.parts[0] == "inbox"
            or rel.parts[0] == "questions"
            or rel.parts[0] == "log"
            or folder in {"departments", "clients", "entities/departments", "entities/clients"}
            or rs == "relaxed"
            or is_person_self_page(rel, slug)
        )
        # Also skip vault-level fixtures
        skip_orphan_names = {"index.md", "log.md", "CLAUDE.md", "README.md", "BOOTSTRAP.md", "CHANGELOG.md",
                             "TEMPLATE-VERSION", "BOOTSTRAPPED-FROM-VERSION"}
        # A page is referenced if ANY of its resolution keys (slug, filename
        # stem, alias) received an incoming link.
        has_incoming = any(k in incoming_refs for k in keys_by_file.get(md, set()))
        outgoing_refs = set()
        for m in WIKILINK_RE.finditer(body):
            outgoing_refs.add(link_key(m.group(1).strip()))
        for key in ("related", "sources"):
            for s in list_values(fm.get(key)):
                if not (s.startswith("http://") or s.startswith("https://")):
                    outgoing_refs.add(link_key(s))
        outgoing_refs.discard("")
        has_outgoing = bool(outgoing_refs)
        if (slug and not has_incoming and not has_outgoing and not is_entry_point_folder
                and md.name not in skip_orphan_names):
            issues.append(Issue("warn", "orphan", rel_str,
                                f"no incoming or outgoing wikilinks/references"))

    # Duplicate slug detection (with per-file exclude filter). A collision
    # only counts when TWO OR MORE non-excluded files share the slug —
    # otherwise one curated page gets flagged for colliding with excluded
    # import-tree files it can't do anything about.
    for slug, files in files_by_slug.items():
        if len(files) > 1:
            visible = [f for f in files
                       if not (su_excl and _matches_glob(
                           str(f.relative_to(vault)).replace("\\", "/"), su_excl))]
            if len(visible) < 2:
                continue
            for f in visible:
                issues.append(Issue("error", "slug_unique", str(f.relative_to(vault)),
                                    f"slug `{slug}` used in {len(files)} files: " +
                                    ", ".join(str(x.relative_to(vault)) for x in files)))

    # Apply per-section rule sets (Fix 2.15). Downgrade selected errors to
    # warnings for files under relaxed scopes (people/<slug>/sources etc.).
    for issue in issues:
        rel_posix = issue.file.replace("\\", "/")
        rs = rule_set_for(rel_posix)
        if rs == "relaxed" and issue.severity == "error" and issue.check in RELAXED_DOWNGRADE:
            issue.severity = "warn"
        elif rs == "minimal" and issue.severity == "error" and issue.check != "frontmatter_present":
            issue.severity = "warn"

    return issues


# ── Reporting ─────────────────────────────────────────────────────────────

def render_human(issues: list[Issue]) -> str:
    """Render issues for humans. Errors print to stderr; warnings to stdout.

    Lysander 2026-06-18: errors must surface on stderr so CI can capture
    them separately, and the ERROR block is emitted BEFORE the wikilink-
    truncation marker so it isn't lost in long warning streams.
    """
    if not issues:
        return "lint-vault: ✓ clean — no issues found"
    by_check: dict[str, list[Issue]] = defaultdict(list)
    for i in issues:
        by_check[i.check].append(i)
    error_count = sum(1 for i in issues if i.severity == "error")
    warn_count = sum(1 for i in issues if i.severity == "warn")
    header = f"lint-vault: {error_count} error(s), {warn_count} warning(s)\n"

    # Sort checks so error-severity checks come first.
    error_checks = sorted(c for c, items in by_check.items() if items[0].severity == "error")
    warn_checks = sorted(c for c, items in by_check.items() if items[0].severity != "error")

    # Emit errors to stderr immediately for separation from stdout.
    if error_checks:
        err_lines = []
        for check in error_checks:
            items = by_check[check]
            err_lines.append(f"[ERROR] {check} — {len(items)} issue(s):")
            for it in items[:50]:
                err_lines.append(f"  {it.file} — {it.message}")
            if len(items) > 50:
                err_lines.append(f"  …and {len(items) - 50} more")
            err_lines.append("")
        print("\n".join(err_lines).rstrip(), file=sys.stderr)

    lines = [header]
    for check in warn_checks:
        items = by_check[check]
        sev = items[0].severity.upper()
        lines.append(f"[{sev}] {check} — {len(items)} issue(s):")
        for it in items[:50]:
            lines.append(f"  {it.file} — {it.message}")
        if len(items) > 50:
            lines.append(f"  …and {len(items) - 50} more")
        lines.append("")
    return "\n".join(lines).rstrip()


# ── Orphans diagnostic (Fix §3) ───────────────────────────────────────────


def orphans_report(vault: Path) -> int:
    """List .md files with no incoming AND no outgoing wikilinks, grouped
    by parent directory, sorted by count desc. Always exits 0 (diagnostic)."""
    slug_to_file: dict[str, Path] = {}
    fm_by_file: dict[Path, dict] = {}
    body_by_file: dict[Path, str] = {}
    for md in iter_markdown(vault):
        rel = md.relative_to(vault)
        if should_skip_markdown(rel, md):
            continue
        try:
            text = md.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        fm, body = parse_frontmatter(text)
        if fm is None:
            continue
        fm_by_file[md] = fm
        body_by_file[md] = body
        slug = str(fm.get("slug", "")).strip()
        if slug:
            slug_to_file[slug] = md

    # Build outgoing-link map and the set of link_keys referenced anywhere.
    # Normalize via link_key so filename/alias links resolve like Obsidian
    # (audit 2026-07-03).
    outgoing: dict[Path, set[str]] = {}
    incoming: set[str] = set()
    for md, body in body_by_file.items():
        outs = {link_key(m.group(1).strip()) for m in WIKILINK_RE.finditer(body)}
        fm = fm_by_file[md]
        for k in ("related", "sources"):
            for s in list_values(fm.get(k)):
                if s.startswith("http://") or s.startswith("https://"):
                    continue
                outs.add(link_key(s))
        outs.discard("")
        outgoing[md] = outs
        incoming.update(outs)

    orphans: list[Path] = []
    for md, fm in fm_by_file.items():
        slug = str(fm.get("slug", "")).strip()
        # Referenced if slug OR filename stem OR any alias was linked.
        cand = {link_key(md.stem)}
        if slug:
            cand.add(link_key(slug))
        for al in list_values(fm.get("aliases")):
            cand.add(link_key(al))
        has_incoming = bool(cand & incoming)
        has_outgoing = bool(outgoing.get(md))
        if not has_incoming and not has_outgoing:
            orphans.append(md)

    if not orphans:
        print("lint-vault --orphans: no orphan .md files found.")
        return 0

    from collections import Counter
    by_dir: Counter[str] = Counter()
    for md in orphans:
        rel = md.relative_to(vault)
        parent = "/".join(rel.parts[:-1]) or "<root>"
        by_dir[parent] += 1

    total = sum(by_dir.values())
    print(f"lint-vault --orphans: {total} orphan .md file(s) "
          f"(no incoming AND no outgoing wikilinks)\n")
    print("By parent directory (desc):")
    for dirname, n in by_dir.most_common():
        print(f"  {n:5d}  {dirname}/")
    print("\n(Diagnostic only — orphans are not necessarily wrong. Use to "
          "find clusters of disconnected content to stitch.)")
    return 0


# ── Main ──────────────────────────────────────────────────────────────────

def _write_note(path: Path, frontmatter: str, body: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{frontmatter.strip()}\n---\n\n{body}", encoding="utf-8")


def self_test() -> int:
    with tempfile.TemporaryDirectory(prefix="janus-lint-test-") as tmp:
        vault = Path(tmp)
        _write_note(
            vault / "projects" / "valid-project.md",
            """
type: project
title: Valid Project
slug: valid-project
created: 2026-07-15
updated: 2026-07-15
captured_by: tester
audience: department
status: active
owner: tester
departments: [ai-office]
""",
            "A valid public page.",
        )
        (vault / "people" / "alice" / "private" / "broken.md").parent.mkdir(parents=True, exist_ok=True)
        (vault / "people" / "alice" / "private" / "broken.md").write_text(
            "no frontmatter, broken [[missing-link]]", encoding="utf-8"
        )
        (vault / "private" / "people" / "alice" / "legacy-broken.md").parent.mkdir(parents=True, exist_ok=True)
        (vault / "private" / "people" / "alice" / "legacy-broken.md").write_text(
            "legacy private path, also broken [[missing-link]]", encoding="utf-8"
        )
        worktree_note = (
            vault / "people" / "alice" / ".claude" / "worktrees" / "agent"
            / "people" / "alice" / "sources" / "laptop" / "pdfs" / "broken.md"
        )
        worktree_note.parent.mkdir(parents=True, exist_ok=True)
        worktree_note.write_text(
            "nested agent worktree, not vault content [[missing-link]]",
            encoding="utf-8",
        )
        _write_note(
            vault / "people" / "alice" / "sources" / "laptop" / "raw.md",
            """
type: source
source_type: laptop
title: Raw
slug: raw
created: 2026-07-15
captured_by: alice
audience: department
""",
            "Raw imported source with [[does-not-exist]].",
        )
        issues = lint(vault)
        files = {i.file for i in issues}
        if any("private/" in f or f.startswith("private/") for f in files):
            print("lint-vault self-test failed: private path produced lint issues", file=sys.stderr)
            return 1
        if any(".claude/" in f for f in files):
            print("lint-vault self-test failed: .claude worktree produced lint issues", file=sys.stderr)
            return 1
        if any(f.endswith("raw.md") and i.check == "wikilinks_resolve" for i in issues for f in [i.file]):
            print("lint-vault self-test failed: raw source wikilinks were linted", file=sys.stderr)
            return 1
    print("lint-vault self-test passed")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Lint a Prime Radiant vault for schema + integrity issues.")
    p.add_argument("--vault", help="Vault root (personal or department)")
    p.add_argument("--json", action="store_true", help="Emit machine-readable JSON instead of human report")
    p.add_argument("--strict", action="store_true", help="Treat warnings as errors for exit code")
    p.add_argument("--quiet", action="store_true", help="Only print the final summary line")
    p.add_argument("--self-test", action="store_true", help="Run linter regression tests and exit")
    p.add_argument(
        "--orphans",
        action="store_true",
        help="Diagnostic: list .md files with no incoming OR outgoing wikilinks, "
             "grouped by parent dir, sorted by count desc. Always exits 0.",
    )
    p.add_argument("--person", default="", help="Owner slug (for diagnostics log)")
    p.add_argument("--log-issue", action="store_true", help="Append summary to run-issues.jsonl")
    args = p.parse_args()

    if args.self_test:
        return self_test()
    if not args.vault:
        p.error("--vault is required unless --self-test is used")

    vault = Path(args.vault).expanduser().resolve()
    if not vault.is_dir():
        print(f"vault not found: {vault}", file=sys.stderr)
        return 2

    if args.orphans:
        return orphans_report(vault)

    issues = lint(vault, args.person)
    error_count = sum(1 for i in issues if i.severity == "error")
    warn_count = sum(1 for i in issues if i.severity == "warn")

    if args.json:
        # Per-check counts → category-style buckets so snapshot.lint.by_category
        # is read-only-friendly. Keys are the check names emitted by Issue.
        by_check: dict[str, int] = defaultdict(int)
        per_file: dict[str, int] = defaultdict(int)
        for it in issues:
            by_check[it.check] += 1
            per_file[it.file] += 1

        # Roll-up convenience counters consumed by health-snapshot.py. These
        # are computed here (vs. in the snapshot) because the linter already
        # owns the issue model and the check→bucket mapping; snapshot stays a
        # dumb reader.
        broken_wikilinks = by_check.get("wikilinks_resolve", 0)
        missing_frontmatter = (
            by_check.get("frontmatter_present", 0)
            + by_check.get("required_fields", 0)
        )
        orphan_pages = by_check.get("orphan", 0)
        # stale_pages: not yet a check — reserved for future date_format /
        # updated-staleness heuristic. Reported as 0 today so the snapshot
        # schema stays stable.
        stale_pages = 0

        # top_offenders: up to 5 vault-relative paths with the most issues,
        # path-redacted via _redact.py so the published snapshot stays PII-free.
        redact_fn = None
        try:
            sys.path.insert(0, str(Path(__file__).parent))
            from _redact import redact as _r  # type: ignore
            redact_fn = lambda p: _r(p, vault, args.person or "")  # noqa: E731
        except Exception:
            redact_fn = lambda p: p  # noqa: E731
        top_files = sorted(per_file.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
        top_offenders = [
            {"file": redact_fn(f), "issues": n} for f, n in top_files
        ]

        report = {
            "version": 1,
            "vault": str(vault),
            "ran_at": _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "stats": {"errors": error_count, "warnings": warn_count, "total": len(issues)},
            # Top-level counters health-snapshot.py copies verbatim into the
            # `lint` block of last-status.json.
            "errors": error_count,
            "warnings": warn_count,
            "orphan_pages": orphan_pages,
            "broken_wikilinks": broken_wikilinks,
            "missing_frontmatter": missing_frontmatter,
            "stale_pages": stale_pages,
            "by_category": dict(by_check),
            "top_offenders": top_offenders,
            "issues": [i.to_dict() for i in issues],
        }
        print(json.dumps(report, indent=2))
    elif args.quiet:
        print(f"lint-vault: errors={error_count} warnings={warn_count}")
    else:
        print(render_human(issues))

    if args.log_issue:
        try:
            sys.path.insert(0, str(Path(__file__).parent))
            from _run_issues import log_issue  # type: ignore
            severity = "warn" if error_count > 0 else "info"
            log_issue(
                vault, args.person, phase="phase-8", script="lint-vault.py",
                severity=severity, category="lint",
                summary=f"lint: errors={error_count} warnings={warn_count}",
                counts={"errors": error_count, "warnings": warn_count, "total": len(issues)},
            )
        except ImportError:
            pass

    exit_code = error_count + (warn_count if args.strict else 0)
    return min(exit_code, 1)  # exit codes >= 1 indicate failure; cap at 1 for shell convenience


if __name__ == "__main__":
    sys.exit(main())
