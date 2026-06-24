---
type: source
source_type: laptop
title: README
slug: readme
created: 2026-06-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.95
original_path: 'C:\Users\bonav\Downloads\README.md'
original_size: 2578
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-24T13:03:44Z'
language: en
sensitivity_reason: "canonical public repo doc — README for internal Janus HTML deck tooling bundle; no credentials, no PII, no deal economics"
---
> **Related:** [[andrew-soane]], [[html-output-format]], [[corporate-identity]], [[google-shared-drive]], [[claude-projects]]

# README

_Extracted from `Downloads/README.md` on 2026-06-24._

# Janus HTML deck - skill bundle (v2.0)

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
files in this folder. After that, any "make me a deck" request follows v2.0
automatically.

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

v2.0 (2026-06-22). Owner: Andrew Soane, Marketing.
