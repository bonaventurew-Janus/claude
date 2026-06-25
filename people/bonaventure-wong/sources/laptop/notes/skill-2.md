---
type: source
source_type: laptop
title: Downloads — SKILL
slug: skill-2
created: 2026-06-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.92
original_path: 'C:\Users\bonav\Downloads\Claude Janus-html-deck v2.1-20260624T142452Z-3-001\Claude Janus-html-deck v2.1\SKILL.md'
original_size: 18832
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-25T08:02:25Z'
language: en
sensitivity_reason: "Internal tooling documentation (current v2.1 Claude skill for Janus-branded HTML decks); no credentials, PII, or deal economics — dept-visible by nature."
---
> **Related:** [[janus-brain]], [[andrew-soane]], [[janus-digital-rebrand]]

# Downloads — SKILL

_Extracted from `Downloads/Claude Janus-html-deck v2.1-20260624T142452Z-3-001/Claude Janus-html-deck v2.1/SKILL.md` on 2026-06-25._

---
name: janus-html-deck
description: Build a Janus-branded HTML presentation as a single self-contained file, then render it to a client-ready PDF. Use this skill whenever the user asks to create a deck, slides, or presentation that should follow Janus brand identity - typical triggers include "make a deck for X", "build slides on Y", "create a Janus presentation about Z", "convert this to an HTML deck", or any deck-building request inside the Janus workspace. Covers the canonical brand surface (Poppins + Roboto typography, orange/navy palette, inline-SVG logo with four lockup roles), a hardened template whose CSS structurally enforces the golden rules, a pre-flight lint, and a one-command PDF render. Pairs with the janus-html-deck-brand-guideline document.
---

# Skill: Janus HTML deck

**Version:** 2.1
**Owner:** Andrew Soane, Marketing
**Last updated:** 2026-06-24
**Scope:** Self-contained single-file HTML decks that render to a fixed-page PDF. One source file; the PDF is generated, never hand-maintained.

---

## What changed in v2.1 (read this first)

v2.1 is v2.0 with two rule corrections, both enforced in `template.html`:

1. **Copyright line.** The footer copyright reads `© <legal entity> <year>` and nothing else, e.g. `© Janus Digital Singapore Pte. Ltd 2026`. Do **not** append "Private and confidential", "Confidential", or the word "Copyright". The legal entity is still set by the set-up question; for the Singapore entity the exact form is **Janus Digital Singapore Pte. Ltd**.
2. **Strapline logo, title slide only.** The white logo **with** the "Real Asset Intelligence" strapline is used **only on the title/cover slide**. **Every other dark or navy slide** (section dividers, closing, appendix) uses the white logo **without** the strapline. Light slides use the colour logo (which has no strapline). This was the single most-corrected logo mistake; it is now the template default.

Everything else is identical to v2.0 below.

---

## What changed in v2.0

v2.0 makes the **ADIA/PAG rebuild** the canonical brand surface and moves the golden rules **out of prose and into the template**, so they are enforced structurally rather than corrected by hand. Three things are new:

1. **New brand surface.** Poppins (display) + Roboto (body) replaces Montserrat. Refined palette (orange `#F2A024`, navy `#0F3C72`). Fixed **960 x 540** page. Four logo lockup roles.
2. **Hardened template.** The recurring corrections (unequal column depth, missing safe zones, accent colours diverging within a box, footer crowding the copyright) are now **prevented by the CSS** in `template.html`. You should not be able to make these mistakes by accident.
3. **One workflow, two scripts.** `preflight-check.py` lints the deck before delivery; `render-pdf.py` produces the PDF. The HTML file is the single source of truth.

> **Why:** a review of two weeks of deck sessions found ~28% of all reactive editing time was spent re-fixing the same brand/layout rules across sessions, because the rules lived in chat, not in the asset. v2.0 puts them in the asset.

---

## Workflow (follow in order)

1. **Ask the two set-up questions at the start, before building:**
   - **Which legal entity?** "Janus Digital Global" or "Janus Digital Singapore"? This sets the cover footer and the copyright line (same question).
   - **Is a client/partner logo required?** Default is **no** - a Janus-only cover is correct and common. Only if the answer is yes, ask for the supplied asset file and place it in the `.cobrand` slot. Never add a client logo unprompted, and never proceed to co-brand a cover without the real asset in hand.
2. **Copy `template.html`** to your working location. Build the deck by duplicating `<section class="slide">` blocks and filling content. Keep to **8 to 12 slides** for the main deck; push everything else behind the appendix divider.
3. **Use the layout primitives** (`.cols`, `.card`, `.callout`, `.bignum`, `.pill`). They already encode the rules. Do not write bespoke box CSS that bypasses them.
4. **Run the lint:** `python preflight-check.py yourdeck.html`. Fix every ERROR, review every WARN.
5. **Render the PDF:** `python render-pdf.py yourdeck.html`. This is the client deliverable.
6. **Eyeball the PDF** for the three things the lint cannot see: equal column depth, no split words at line ends, content sitting comfortably inside the safe zone.
7. **Deliver the PDF.** Clients receive PDFs, never HTML. Keep the HTML as the editable master.

---

## The deliverable is a PDF, rendered from one HTML master

Decks are authored and edited in HTML because that is the fastest medium to iterate in and the only one where the golden rules can be CSS-enforced. The PDF is **generated** from that HTML with a single command, not rebuilt by hand and not authored separately.

- The page is **fixed at 960 x 540**, so what you see on screen is what lands in the PDF. There is no "looked fine in the browser, broke in the PDF" gap. This was a recurring source of late-stage rework; it is designed out.
- `render-pdf.py` uses headless Chromium (Playwright), which honours modern CSS (flexbox, grid) faithfully. Do **not** fall back to a renderer that mangles fl/grid layout: the equal-depth rule depends on it.
- One-time setup: `pip install playwright && playwright install chromium`. Fallback without Playwright: `google-chrome --headless=new --print-to-pdf=deck.pdf --no-pdf-header-footer deck.html`.
- On screen the deck shows one slide at a time, scaled to the window, with arrow / space / Home / End navigation. In print each slide is its own 960 x 540 page.

Do **not** author directly to PDF or drop the HTML step. PDF authoring tools cannot enforce the golden rules and are far slower to edit, which increases rework rather than reducing it.

---

## Brand surface (canonical, v2.0 - from the ADIA/PAG rebuild)

This is the brand surface: **type + colour + logo + the 6px orange top band + the 960 x 540 page.** Everything else (layout, motif) is open, provided it keeps that surface intact. A refreshed brand kit from the agency is expected; this re-versions to v3.0 when it lands.

### Typography

Two families, loaded from Google Fonts at the top of every deck:

- **Poppins** - display: headlines, eyebrows, the big numerals, anything at weight **500 or above**.
- **Roboto** - body: running text, captions, data, footer, page numbers, anything at weight **400**.

Stacks: display `'Poppins','Roboto',Arial,sans-serif`; body `'Roboto',Arial,Helvetica,sans-serif`. Embedded weights: Poppins 300/400/500/600/700 + italics; Roboto 400/500/700 + italics.

| Element | Family | Size | Weight | Notes |
|---|---|---|---|---|
| Cover title (`.hero`) | Poppins | 40px | 700 | letter-spacing -0.015em |
| Slide title (`.title`) | Poppins | 30px | 600 | line-height 1.12, ls -0.01em |
| Eyebrow (`.eyebrow`) | Poppins | 10px | 600 | uppercase, ls 2px, colour `#E8941C` |
| Subtitle (`.subtitle`) | Poppins | 17px | 500 italic | orange |
| Lede (`.lead`) | Roboto | 13px | 400 | line-height 1.55, grey |
| Subhead (`.subhead`) | Poppins | 13px | 600 | ink |
| Card body (`.cardbody`) | Roboto | 11px | 400 | line-height 1.5, grey |
| Big numeral (`.bignum`) | Poppins | 42px | 700 | numerals are always Poppins 700 |
| Pill (`.pill`) | Poppins | 9.5px | 700 | uppercase, ls 1.4px |
| Caption (`.caption`) | Roboto | 12px italic | - | grey |
| Footer (`.foot`) | Roboto | 9px italic | - | grey, bottom-left |
| Page no (`.pageno`) | Roboto | 9px | 500 | ls 1px, bottom-right, auto-numbered |

### Colour palette (the only tokens; do not hard-code hex elsewhere)

| Token | Hex | Role |
|---|---|---|
| `--brand-orange` | `#F2A024` | Top band, primary accent, subtitle |
| `--eyebrow-orange` | `#E8941C` | Eyebrow label only |
| `--brand-navy` | `#0F3C72` | Navy slide background |
| `--navy-text` | `#103C70` | Navy used as text / pill on light slides |
| `--ink` | `#18222E` | Primary text on light slides |
| `--blue` | `#2C7BC4` | Secondary data-viz accent (sparing) |
| `--green` | `#2E8B57` | Positive / ESG (sparing) |
| `--red` | `#C0392B` | Cost / alert (sparing) |
| `--body-grey` | `#58626E` | Body copy, captions |
| `--foot-grey` / `--foot-grey-navy` | `#8A94A0` / `#7E93AE` | Footer + page no (light / navy) |
| `--card-bg` | `#F7F9FB` | Info-box fill (every box gets this) |
| `--card-border` | `#E3E9EF` | Box border |
| `--callout-bg` | `#FBF3DF` | Soft orange callout fill |
| `--navy-lead` | `#AFC0D6` | Lede / body text on navy |

### Logo - Janus Digital asset, lockup roles (v2.1)

The Janus Digital logo is the supplied brand asset (colour wordmark, and white reversed-out version), embedded in `template.html`. **Never redraw, re-source or substitute it.** Standard slot: top-right, `top:25px; right:40px`, ~150-190px wide.

Three slide roles, plus an optional co-brand. The strapline rule is strict:

1. **Title / cover slide ONLY - white logo WITH strapline.** The full white marketing lockup, including the "Real Asset Intelligence" strapline, appears on the title slide and nowhere else. Do not recreate the strapline in text.
2. **All other dark / navy slides - white logo WITHOUT strapline.** Section dividers, closing slides, appendix dividers: the reversed-out (white) wordmark with **no** strapline. In `template.html` this is produced by reversing the colour asset to white (`filter: brightness(0) invert(1)`), which is the one-line wordmark with no strapline.
3. **Light slides - colour logo.** The colour wordmark (which carries no strapline) on white/light backgrounds.
4. **Co-brand (optional)** - a client/partner logo on the title slide only, in a partnership lockup immediately to the left of the Janus Digital logo (top area), sized to sit level with it. Used only when the deck is explicitly co-branded; the default cover is Janus-only. Use the client's supplied asset; never redraw a client logo.

**Do NOT use the strapline logo anywhere except the title slide.** Re-using the strapline lockup on interior dark slides is the most common error this rule exists to stop.

**White-on-colour (core rule).** The entire logo must be **fully white** on any navy or coloured background. The template does this automatically on `.slide.navy`. Do not apply the white treatment on light slides.

---

## Golden rules - now enforced by the template

Each rule below is marked **[CSS]** (the template prevents the mistake structurally), **[LINT]** (`preflight-check.py` flags it), or **[EYE]** (you must check it on the rendered PDF). Build with the primitives and most of these take care of themselves.

1. **Equal column depth. [CSS]** Side-by-side boxes must align at the bottom. Use `.cols` (CSS grid, `align-items:stretch`); never hand-roll columns. Equal depth is then automatic.
2. **Content safe zone. [CSS]** All content lives in `.slide-body`, a fixed inset (`top:76px` clear of the logo, `bottom:46px` clear of the footer) with `overflow:hidden`. Content cannot enter the top buffer or collide with the copyright.
3. **Footer clears the copyright. [CSS]** Footer note (`.footer-note`) sits above the footer slot; copyright (`.foot`) and page number (`.pageno`) are in fixed bottom slots. Nothing crowds the copyright.
4. **One accent per box. [CSS]** Set `--card-accent` once on a `.card`; its left strip, subhead marker and icons all inherit it. Accent colours cannot diverge across a box. Icons use `currentColor`.
5. **Full white logo on dark/colour. [CSS]** Handled by `.slide.navy`. Never a part-colour logo on a coloured background.
6. **Every box has the grey fill. [CSS]** `.card` carries `--card-bg` (#F7F9FB) and `border-radius:5px` by default. No floating text on bare white.
7. **Arrows/connectors on light backgrounds are navy, not orange. [CSS/EYE]** Orange lacks contrast on white for small glyphs. Use navy on light slides; orange arrows only on navy.
8. **Inline SVG icons, never emojis. [LINT]** Emojis render inconsistently and break in PDF. Stroke-based SVG only, coloured to the box accent.
9. **No bare "Janus". [LINT]** Always "Janus Digital" in copy, or the legal entity ("Janus Digital Global" / "Janus Digital Singapore") for the footer and copyright. "Janus" alone is never acceptable.
10. **No em-dashes. [LINT]** Use comma, colon, semicolon, brackets or a full stop. Em-dashes read as AI-generated and are a house style ban.
11. **Sentence case throughout. [LINT-WARN/EYE]** Titles and headings in sentence case, capitalising only the first word and proper nouns. "The Fairfax, activated", not "The Fairfax, Activated".
12. **Units on both ends of a range. [EYE]** "£1M-£2M", "97%-98%", not "£1-2M" or "97-98%".
13. **Dates must be consistent. [LINT-WARN/EYE]** The cover eyebrow, any in-slide date and the footer must all show the same month and year. (The rebuild shipped a cover reading "May 2026" when the deck was June; the lint now warns on multiple month-year strings.)
14. **Never split a word across lines. [EYE]** No "re-" stranded on one line and "optimises" on the next. Control the line break so whole words stay together. Avoid orphaned title fragments too.
15. **No first names alone on client slides. [EYE]** Use role or organisation ("Round Hill Capital's team"), never a bare first name.
16. **No client/Janus name TEXT in the cover top-left. [EYE]** Co-branding goes in the logo lockup; the cover top-left is reserved for the co-brand logo slot or open space.
17. **Never redraw a client/partner logo. [EYE]** Embed the supplied asset. For a raster-in-SVG export, embed inline with renamed IDs; for white-on-dark use `filter: brightness(0) invert(1)`.
18. **Currency symbol in a circle uses SVG `<text>`, not a drawn path. [EYE]** `<circle r="9"/>` plus `<text ... >£</text>` renders the real glyph.
19. **Copyright line is entity + year only. [LINT/EYE]** Footer reads `© <legal entity> <year>`, e.g. `© Janus Digital Singapore Pte. Ltd 2026`. No "Private and confidential", no "Confidential", no "Copyright" word. The lint flags those strings in the footer.
20. **Strapline logo on the title slide only. [CSS/EYE]** The white-with-strapline lockup appears on the cover and nowhere else; all other dark slides use the white no-strapline wordmark; light slides use the colour logo. The template default enforces this.

---

## Pre-flight checklist (run before every delivery)

```
[ ] Set-up questions asked: legal entity? client logo required (default no)?
[ ] python preflight-check.py yourdeck.html  -> 0 errors
[ ] Legal entity confirmed; cover footer + copyright match it
[ ] All month-year dates identical across cover, slides, footer
[ ] 8-12 main slides; everything else behind the Appendices divider
[ ] Eyeball PDF: columns equal depth and aligned at the bottom
[ ] Eyeball PDF: no split words / orphaned fragments at line ends
[ ] Eyeball PDF: nothing crowding the top band or the copyright
[ ] Eyeball PDF: arrows/connectors navy on light slides
[ ] If (and only if) co-branded: client logo is the supplied asset, sized level with Janus
[ ] python render-pdf.py yourdeck.html  -> final PDF for the client
```

---

## What NOT to do

- No fonts other than Poppins and Roboto (Arial is the fallback only).
- No colours outside the palette tokens for the main identity. Blue/green/red are sparing data-viz accents only.
- No logo substitution or redraw; no part-colour logo on dark/colour backgrounds.
- No taglines from the old brand book ("Where Data Meets Destiny" etc.) - stale, pending agency refresh.
- No reuse of the brand book's billboard/letterhead mock-ups as slide layouts.
- No authoring directly to PDF and no hand-maintained second file. One HTML master, generated PDF.
- No bespoke box CSS that bypasses `.cols` / `.card` - it reintroduces the rules the template exists to enforce.

---

## What ships with this skill

- `SKILL.md` (this file)
- `template.html` - the hardened starting point. Copy it and extend. Ships with a cover, an equal-depth card slide, a stat+callout slide, and an appendix divider, plus screen navigation and the print stylesheet.
- `render-pdf.py` - one-command HTML to 960 x 540 PDF (headless Chromium).
- `preflight-check.py` - the golden-rule lint.

---

## Provenance + version notes

- **v2.1 (2026-06-24):** Two rule corrections from the Janus Digital x Keppel deck review, both enforced in `template.html`: (1) the footer copyright is entity + year only (`© Janus Digital Singapore Pte. Ltd 2026`), with "Private and confidential" / "Confidential" / "Copyright" removed and now flagged by the lint; (2) the white-with-strapline logo is used on the title slide only, every other dark slide uses the white no-strapline wordmark, and light slides use the colour logo. Logo mechanism switched to the supplied Janus Digital brand asset (colour, reversed to white on dark) in place of the legacy inline "JANUS" SVG symbol.
- **v2.0 (2026-06-22):** Canonical brand surface switched to the ADIA/PAG rebuild - Poppins + Roboto, palette `#F2A024`/`#0F3C72`, 960 x 540 page, four logo lockup roles. Golden rules moved into the template as structural CSS enforcement (equal-depth grid, fixed safe-zone insets, one-accent-per-box variable, footer slots). Added `preflight-check.py` lint and `render-pdf.py` PDF renderer; PDF is now the defined deliverable rendered from a single HTML master. New rules folded in from the rebuild: never split a word across lines, avoid orphaned title fragments, date consistency across cover/slide/footer, co-brand logo sized level with Janus on the cover, logo dropped to `top:25px`, content safe zone ~2cm from top clear of the logo, bottom band finishing clear of the copyright.
- **v1.2 (2026-06-09):** Round Hill Capital review. Added 15 rules (full white logo, sentence case, naming tiers, no first names, units on both ends of a range, grey box fill, equal column depth, footer clearance, no em-dashes, never redraw a client logo, SVG icons not emojis, currency-in-circle, navy arrows on light, no width-capped lede). Montserrat / `#FCB745` / 1280 x 720.
- **v1.1 (2026-05-21):** aligned with `janus-html-deck-brand-guideline` v1.1.
- **v1.0 (2026-05-19):** initial release.
- **Future (v3.0):** when the agency brand refresh lands, update the palette tokens and swap the logo artwork. Layout primitives and golden rules carry forward.

---

## Quick reference card

```
Type     Poppins (display, 500+) + Roboto (body, 400)
Palette  Orange #F2A024  Eyebrow #E8941C  Navy #0F3C72  Ink #18222E
         Card #F7F9FB  Callout #FBF3DF   (blue/green/red sparing)
Page     960 x 540 fixed. Screen scales; print = one page per slide.
Logo     inline SVG <use href="#janus-logo">; white on navy auto; 4 lockup roles
Build    copy template.html -> use .cols/.card/.callout -> lint -> render
Lint     python preflight-check.py deck.html
Render   python render-pdf.py deck.html
Deliver  the PDF (never the HTML)
```
