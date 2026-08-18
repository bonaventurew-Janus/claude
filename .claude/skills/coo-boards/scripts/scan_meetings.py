#!/usr/bin/env python3
"""Find unprocessed enriched meeting pages and parse their board-relevant sections.

This is the deterministic half of a coo-boards run: locating candidate meetings,
excluding ones already handled, and pulling the structured sections and annotations out
of each page. Doing it in code rather than by hand keeps every run consistent and leaves
the model's attention for the part that actually needs judgement — the abstraction filter
and the routing.

Emits JSON on stdout. Reads and writes the ledger at ../state/processed.json.

Usage
  python3 scan_meetings.py                      # meetings newer than the last run
  python3 scan_meetings.py --since 2026-08-01   # seeding / backfill from a date
  python3 scan_meetings.py --dry-run            # list only, never touch the ledger
  python3 scan_meetings.py --vault /path/to/vault
  python3 scan_meetings.py --mark slug1,slug2 --outcome written
                                                # record an outcome after a write pass

The ledger is advisory. The authoritative record of what has been processed is the
`source` column on the boards themselves, so a lost ledger is recoverable — see
SKILL.md "Idempotency".
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

# Sections worth parsing. Matched by prefix because older pages use variants such as
# "Decisions / positions reached" and "Open questions / Blockers".
SECTIONS = {
    "summary": "Summary",
    "decisions": "Decisions",
    "long_horizon": "Long horizon",   # heading carries a 🏔️ emoji prefix
    "blockers": "Blockers",
    "findings": "Findings",
    "action_items": "Action items",
    "this_week": "This week",         # heading carries a 🎯 emoji prefix
    "open_questions": "Open questions",
    "related": "Related",
}

# Sections the model should reason over for board content. The others are context.
PRIMARY = ("summary", "decisions", "long_horizon", "blockers")

# Placeholder identities in `attendees` that are meeting rooms or untagged speakers,
# not people. Never treat these as owners or routing signals.
NON_PEOPLE = {
    "jdg-cr01", "jdg-cr02", "jdg-cr03", "jdg-cr02-dxb-office", "michael-dxb-office",
    "dxb-wework-cr01", "dxb-wework-cr02-ideahub", "patrimium-boardroom",
    "speaker-2-unknown", "unknown-speaker-2", "platform-partner", "incoming-cto",
}

# The corpus uses two annotation forms, and mixing them up silently loses data:
#   colon form  — blocks, owner, horizon, due, confidence   e.g. "(owner: @ann-greed)"
#   space form  — raised by, stated by                      e.g. "(stated by @joyce-woo)"
# Both can appear in one paren group, separated by ';', e.g.
# "(stated by @bonaventure-wong; confidence: medium)".
ANNOTATION_KEYS = ("blocks", "owner", "horizon", "confidence", "due",
                   "raised by", "stated by", "blocked by")
_KEYS_RE = "|".join(k.replace(" ", r"\s+") for k in ANNOTATION_KEYS)
# Capture the whole paren group, then split on ';' — matching a single pair would
# swallow every later pair into the first pair's value.
ANNOTATION_GROUP = re.compile(r"\(\s*(?:" + _KEYS_RE + r")\s*:?\s[^)]*\)", re.IGNORECASE)
ANNOTATION_PAIR = re.compile(
    r"(?P<key>" + _KEYS_RE + r")\s*:?\s+(?P<val>.*)", re.IGNORECASE
)
WIKILINK = re.compile(r"\[\[([^\]|]+)")

# Meeting pages whose parser run produced nothing leave literal placeholders behind.
# Treating them as content makes the model reason over empty scaffolding.
PLACEHOLDER = re.compile(r"^\((?:populated|to be populated|stub)\b", re.IGNORECASE)


def parse_frontmatter(text: str) -> dict:
    """Extract the YAML frontmatter without a YAML dependency.

    The corpus is machine-generated and uniform, so flat `key: value` and
    `key: [a, b]` cover it. Anything unparsed is simply absent, which the caller
    treats as unknown rather than as a failure.
    """
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    out: dict = {}
    for line in text[3:end].splitlines():
        if not line or line.startswith((" ", "#", "-")) or ":" not in line:
            continue
        key, _, raw = line.partition(":")
        key, raw = key.strip(), raw.strip()
        if not re.fullmatch(r"[a-z_]+", key):
            continue
        if raw.startswith("[") and raw.endswith("]"):
            out[key] = [v.strip().strip("'\"") for v in raw[1:-1].split(",") if v.strip()]
        else:
            out[key] = raw.strip("'\"")
    return out


def split_sections(text: str) -> dict[str, list[str]]:
    """Return {section_key: [bullet lines]} plus summary prose under 'summary'."""
    found: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            # Strip leading emoji/symbols so "🎯 This week" matches "This week".
            plain = re.sub(r"^[^\w]+", "", heading)
            current = next(
                (k for k, v in SECTIONS.items() if plain.lower().startswith(v.lower())),
                None,
            )
            continue
        if current is None:
            continue
        stripped = line.strip()
        if not stripped or PLACEHOLDER.match(stripped):
            continue
        if current == "summary":
            found.setdefault(current, []).append(stripped)
        elif stripped.startswith("- "):
            found.setdefault(current, []).append(stripped[2:].strip())
    return found


def parse_bullet(bullet: str) -> dict:
    """Split a bullet into prose plus its trailing annotations."""
    annos: dict[str, str] = {}
    for group in ANNOTATION_GROUP.finditer(bullet):
        inner = group.group(0)[1:-1]  # drop the surrounding parens
        for part in inner.split(";"):
            m = ANNOTATION_PAIR.match(part.strip())
            if m:
                key = re.sub(r"\s+", "_", m.group("key").strip().lower())
                annos[key] = m.group("val").strip()
    prose = ANNOTATION_GROUP.sub("", bullet).strip()
    prose = re.sub(r"^\[[ x]\]\s*", "", prose).strip()  # drop action-item checkboxes
    item: dict = {"text": prose}
    if annos:
        item["annotations"] = annos
    # `blocks: [[project-slug]]` names the project-level thing being held up, which is
    # usually the real objective. Surface it explicitly — it is the strongest signal
    # in the corpus for telling an objective apart from a task.
    if "blocks" in annos:
        links = WIKILINK.findall(annos["blocks"])
        if links:
            item["blocks_project"] = links[0].strip()
    return item


def load_ledger(path: Path) -> dict:
    if not path.exists():
        return {"processed": {}, "last_run": None}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        # A corrupt ledger must not silently look like "nothing processed yet" —
        # that would reprocess the entire corpus.
        print(
            f"ledger at {path} is unreadable; refusing to treat it as empty. "
            "Rebuild it from the boards' `source` column, or delete it deliberately.",
            file=sys.stderr,
        )
        raise SystemExit(2)


def meeting_files(vault: Path) -> list[Path]:
    """Meeting pages in canonical-source-first order.

    Order matters: `_archive/merged-meetings/` contains pages whose `slug:` frontmatter
    duplicates a page in `sources/meetings/` under a *different filename*, so filename
    dedup misses them. Listing the canonical directory first lets the caller keep the
    first occurrence of each slug and drop the archive copy. Processing both would put
    every objective from those meetings on the boards twice.
    """
    roots = [
        vault / "sources" / "meetings",              # canonical
        *sorted((vault / "people").glob("*/meetings")),
        vault / "_archive" / "merged-meetings",      # archived duplicates, lowest priority
    ]
    files: list[Path] = []
    for root in roots:
        if root.is_dir():
            files.extend(sorted(p for p in root.glob("*.md") if p.name != "README.md"))
    return files


SLUG_DATE = re.compile(r"^(\d{4}-\d{2}-\d{2})-")


def meeting_date(slug: str, created: str) -> tuple[str, str | None]:
    """Return (date_for_ordering, conflict_note).

    One page in the corpus carries a `created:` that contradicts its slug's date prefix
    (`2026-07-13-it-meeting` with `created: 2026-06-08`). The slug is the page's canonical
    identity and is the more trustworthy of the two, so order by it — but surface the
    disagreement rather than quietly picking, because chronological order decides which
    of two conflicting claims about an objective wins.
    """
    m = SLUG_DATE.match(slug)
    if not m:
        return created, None
    slug_date = m.group(1)
    if created and created != slug_date:
        return slug_date, f"slug date {slug_date} disagrees with created: {created}"
    return slug_date, None


def main() -> int:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", type=Path, default=here.parents[3],
                    help="vault root (default: inferred from this script's location)")
    ap.add_argument("--since", help="only meetings created on/after YYYY-MM-DD")
    ap.add_argument("--dry-run", action="store_true",
                    help="list candidates without updating the ledger")
    ap.add_argument("--mark", help="comma-separated slugs to record as processed")
    ap.add_argument("--outcome", default="written",
                    choices=["written", "no-content", "skipped", "flagged"],
                    help="outcome to record with --mark")
    args = ap.parse_args()

    ledger_path = here.parent / "state" / "processed.json"
    ledger = load_ledger(ledger_path)

    if args.mark:
        today = date.today().isoformat()
        for slug in (s.strip() for s in args.mark.split(",") if s.strip()):
            ledger["processed"][slug] = {"outcome": args.outcome, "run": today}
        ledger["last_run"] = today
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
        ledger_path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"marked": args.mark.split(","), "outcome": args.outcome}))
        return 0

    if not (args.vault / "CLAUDE.md").exists():
        print(f"{args.vault} does not look like the vault root (no CLAUDE.md). "
              "Pass --vault explicitly.", file=sys.stderr)
        return 2

    candidates, skipped = [], []
    seen_slugs: set[str] = set()
    for path in meeting_files(args.vault):
        text = path.read_text(encoding="utf-8", errors="replace")
        fm = parse_frontmatter(text)
        slug = fm.get("slug") or path.stem
        created, date_conflict = meeting_date(slug, fm.get("created") or fm.get("date") or "")

        if slug in ledger["processed"]:
            continue
        if slug in seen_slugs:
            # An archived copy of a meeting already taken from a canonical directory.
            skipped.append({"slug": slug, "path": str(path.relative_to(args.vault)),
                            "reason": "duplicate slug; canonical copy already taken"})
            continue
        # Claim the slug before the date filter, so a canonical page excluded by --since
        # cannot be replaced by its archived duplicate carrying a different date.
        seen_slugs.add(slug)
        if args.since and created and created < args.since:
            continue
        # Confidential material is normally routed out of the shared repo entirely, but
        # check anyway rather than trusting that upstream always did its job.
        sensitivity = fm.get("sensitivity", "dept")
        if sensitivity != "dept":
            skipped.append({"slug": slug, "reason": f"sensitivity: {sensitivity}"})
            continue

        sections = split_sections(text)
        parsed = {
            key: [parse_bullet(b) for b in sections.get(key, [])]
            for key in SECTIONS
            if key != "summary" and sections.get(key)
        }
        has_primary = any(parsed.get(k) for k in PRIMARY if k != "summary")
        candidates.append({
            "slug": slug,
            "created": created,
            "date_conflict": date_conflict,
            "title": fm.get("title", ""),
            "path": str(path.relative_to(args.vault)),
            "attendees": [a for a in fm.get("attendees", []) if a not in NON_PEOPLE],
            "attendees_excluded": [a for a in fm.get("attendees", []) if a in NON_PEOPLE],
            "confidence_overall": fm.get("confidence_overall", ""),
            "decisions_frontmatter": fm.get("decisions", []),
            "topics": fm.get("topics", []),
            "summary": " ".join(sections.get("summary", [])),
            "sections": parsed,
            "has_primary_content": has_primary or bool(sections.get("summary")),
        })

    candidates.sort(key=lambda c: (c["created"], c["slug"]))

    if not args.dry_run and candidates:
        ledger["last_run"] = date.today().isoformat()
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
        ledger_path.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8")

    newest = max((c["created"] for c in candidates if c["created"]), default=None)
    print(json.dumps({
        "vault": str(args.vault),
        "last_run": ledger.get("last_run"),
        "already_processed": len(ledger["processed"]),
        "candidate_count": len(candidates),
        "newest_candidate": newest,
        "skipped": skipped,
        "candidates": candidates,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
