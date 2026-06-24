---
type: source
source_type: laptop
title: README (1)
slug: readme-1
created: 2026-06-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Downloads\README (1).md'
original_size: 3256
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-24T13:03:44Z'
language: en
sensitivity_reason: "canonical public repo doc — README v2.1 for internal Janus HTML deck tooling bundle; brand rule against writing 'Private and confidential' is instructional copy, not a confidentiality marker"
---
> **Related:** [[andrew-soane]], [[html-output-format]], [[corporate-identity]], [[google-shared-drive]], [[claude-projects]]

# README (1)

_Extracted from `Downloads/README (1).md` on 2026-06-24._

# Janus HTML deck - skill bundle (v2.1)

This folder is everything needed to build Janus-branded slide decks and render them
to client-ready PDFs. Put the whole folder on the shared drive and share that.

## What's in here

| File | What it is |
|---|---|
| `SKILL.md` | The rulebook: brand surface, golden rules, build workflow, checklist |
| `template.html` | The hardened starting point for every deck (copy and fill in) |
| `preflight-check.py` | Lint that catches brand/copy mistakes before delivery |
| `render-pdf.py` | Turns the finished HTML into a 960x540 client PDF |
| `README.md` | This file |

## What changed in v2.1

Two rule corrections, both now enforced in `template.html` and checked by the lint:

1. **Copyright line is entity + year only**, e.g. `© Janus Digital Singapore Pte. Ltd 2026`. No "Private and confidential", no "Confidential", no "Copyright" word.
2. **The strapline logo ("Real Asset Intelligence") is used on the title slide only.** Every other dark/navy slide uses the white logo *without* the strapline; light slides use the colour logo. The logo is now the supplied Janus Digital brand asset (colour, reversed to white on dark) rather than the legacy inline symbol.

Everything else is identical to v2.0.

## One-time setup (each person, once per machine)

Two things, done once:

**1. Install the PDF renderer.** Open Terminal and run:

```
pip install playwright
playwright install chromium
```

(If `pip` isn't found, try `pip3`. This downloads a small headless browser used only
to make the PDF. You only ever do this once.)

**2. Install the skill in Claude.** Open the Claude desktop app, go to
**Settings > Capabilities**, and add/replace the `janus-html-deck` skill using the
files in this folder (or install the `.skill` file directly). After that, any "make me
a deck" request follows v2.1 automatically.

## How to use it day to day

You don't need to touch the scripts by hand; Claude runs them for you. The flow is:

1. Ask Claude to build a deck. It will ask two quick questions first: which legal
   entity (Janus Digital Global or Singapore, for the copyright line), and whether a
   client logo is needed (default: no, Janus-only cover).
2. Claude builds the deck from `template.html`.
3. Claude runs `preflight-check.py` to catch any brand/copy slips, and
   `render-pdf.py` to produce the PDF.
4. You get a PDF. That's the file you send to clients (never the HTML).

If you ever want to run them yourself:

```
python preflight-check.py mydeck.html     # check it - fix any ERRORs
python render-pdf.py mydeck.html          # -> mydeck.pdf
```

## Good to know

- The **HTML file is the master** you edit; the **PDF is generated** from it. Don't
  hand-build a separate PDF. Because the page size is fixed, the PDF looks exactly
  like the on-screen version.
- A **client logo is optional**. The default cover is Janus-only. When a deck is
  co-branded, the client's real logo file is dropped in; logos are never redrawn.
- The brand surface is Poppins + Roboto type, orange `#F2A024` and navy `#0F3C72`,
  on a 960x540 page. If the agency ships a refreshed brand kit later, the palette
  and logo update and this bundle re-versions.

## Version

v2.1 (2026-06-24). Owner: Andrew Soane, Marketing.
