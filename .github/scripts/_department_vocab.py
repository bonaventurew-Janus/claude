#!/usr/bin/env python3
"""Department vocabulary helpers for Prime Radiant vault maintenance.

The locked vocabulary lives in config/departments.yaml, but several older
vaults contain pre-standardization labels. Keep alias normalization
deterministic so lint/heal can repair those without an LLM.
"""
from __future__ import annotations

import re
from pathlib import Path

DEFAULT_DEPTS = {
    "ai-office", "marketing", "hr", "it-ops", "finance",
    "office-of-ceo", "engineering", "training", "iso", "pm",
}

DEPT_ALIASES = {
    "aio": "ai-office",
    "ai office": "ai-office",
    "ai-office": "ai-office",
    "a i office": "ai-office",
    "executive-office": "office-of-ceo",
    "executive office": "office-of-ceo",
    "office of ceo": "office-of-ceo",
    "office-of-ceo": "office-of-ceo",
    "office-of-the-ceo": "office-of-ceo",
    "ceo": "office-of-ceo",
    "ceo-office": "office-of-ceo",
    "it": "it-ops",
    "it ops": "it-ops",
    "it-ops": "it-ops",
    "it operations": "it-ops",
    "it-operations": "it-ops",
    "it-support": "it-ops",
    "it support": "it-ops",
    "ops": "it-ops",
    "operations": "it-ops",
    "human-resources": "hr",
    "human resources": "hr",
    "people": "hr",
    "people-ops": "hr",
    "people ops": "hr",
    "project-management": "pm",
    "project management": "pm",
    "program-management": "pm",
    "programme-management": "pm",
    "engineering": "engineering",
    "engineer": "engineering",
    "finance": "finance",
    "accounting": "finance",
    "marketing": "marketing",
    "training": "training",
    "training & certifications": "training",
    "training and certifications": "training",
    "training-and-certifications": "training",
    "training & certification": "training",
    "training and certification": "training",
    "training-and-certification": "training",
    "certifications": "training",
    "certification": "training",
    "iso": "iso",
}


def skill_root_from_script(script_file: str | Path) -> Path:
    return Path(script_file).resolve().parent.parent


def load_department_slugs(skill_root: Path | None = None) -> set[str]:
    """Load department slugs from config/departments.yaml.

    This intentionally avoids PyYAML so the linter remains stdlib-only.
    Falls back to DEFAULT_DEPTS if the config file is absent or malformed.
    """
    if skill_root is None:
        skill_root = Path(__file__).resolve().parent.parent
    candidates = [
        skill_root / "config" / "departments.yaml",
        Path.cwd() / "config" / "departments.yaml",
    ]
    path = next((p for p in candidates if p.exists()), candidates[0])
    slugs: set[str] = set()
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return set(DEFAULT_DEPTS)
    in_departments = False
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("departments:"):
            in_departments = True
            continue
        if in_departments and line and not line.startswith((" ", "-")):
            break
        if not in_departments:
            continue
        m = re.match(r"\s*-\s+slug:\s*([a-z0-9][a-z0-9-]*)\s*(?:#.*)?$", line)
        if m:
            slugs.add(m.group(1))
    return slugs or set(DEFAULT_DEPTS)


def slugify_dept(raw: str) -> str:
    s = str(raw or "").strip().lower()
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")


def normalize_dept(raw: object, valid_depts: set[str] | None = None) -> tuple[str, bool]:
    """Return (slug, known).

    `known` means the result is already in the configured vocabulary after
    alias normalization. Unknown labels are slugified but still marked false.
    """
    valid = valid_depts or load_department_slugs()
    raw_s = str(raw or "").strip().strip("\"'")
    if not raw_s:
        return "", False
    if raw_s in valid:
        return raw_s, True
    folded = raw_s.lower().replace("_", "-").strip()
    alias = DEPT_ALIASES.get(folded) or DEPT_ALIASES.get(folded.replace("-", " "))
    if alias:
        return alias, alias in valid
    slug = slugify_dept(raw_s)
    return slug, slug in valid


def normalize_dept_list(values: list[str], valid_depts: set[str], fallback: str = "") -> tuple[list[str], list[dict[str, str]]]:
    normalized: list[str] = []
    unknowns: list[dict[str, str]] = []
    for value in values:
        slug, known = normalize_dept(value, valid_depts)
        if known and slug:
            normalized.append(slug)
        elif slug:
            unknowns.append({"raw": str(value), "slug": slug})
    if not normalized and fallback:
        normalized.append(fallback)
    return sorted(dict.fromkeys(normalized)), unknowns
