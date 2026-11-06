# DESIGN.md — janusd.com

Direction: **Engineered calm.** Light-first, navy-led, orange used only for the one action that matters. The site should read like the instrument panel of a well-run building, not a sci-fi poster.

Status: v0.1, 2026-11-07. Built on the existing Janus Digital brand surface (Poppins + Roboto, orange `#F2A024`, navy `#0F3C72`). Tokens live in `tokens.css`; pages use token names, never raw values.

## Why this direction

Compared four real sites in the same space (seen live, 2026-11-07):

| Site | What it does | Lesson for Janus Digital |
|---|---|---|
| passivelogic.com | Light grey page, heavy condensed black headline (Roboto Condensed 900), black + **orange pill** buttons | Closest competitor already owns "orange + black, loud". Janus must lead with **navy**, not orange, or it looks like a copy. |
| willowinc.com | White, Inter 56px/630, one blue primary, real building photo with live UI chips over it | Best model: one primary colour, real asset + product UI in the hero proves the claim. |
| mapped.com | Dark, geometric sans, teal eyebrow + teal accent line in headline, outlined secondary button | Dark works for "physical AI" when it is restrained: one accent, real architecture photo, no glow. |
| brainboxai.com | Light 300-weight grotesk headline over soft architectural photo, red accent | Light weights read premium but lose punch; keep headlines 600. |

### Audit of the live www.janusd.com (measured 2026-11-07)

| Area | What it uses now | Change |
|---|---|---|
| Hero | Dark AI-generated image (glowing portal, binary code) | Real building + product UI chips |
| Below the hero | Light, warm orange-tinted backgrounds, white cards | Keep light; drop the tint, use `--surface` |
| Headings | Montserrat SemiBold (old brand font) | Poppins 600 (current brand) |
| Body | Arial 18/24, and PingFang SC Heavy on some labels | Roboto 17/1.6 |
| Orange | `#FCB745` (off-brand) | `#F2A024` |
| Text | `#1B2129` ink, `#455066` slate | `--text #18222E`, `--text-muted #58626E` (near-identical; keep) |
| Radius | 8px nearly everywhere | 6/10/16 scale |
| Structure | No `<h1>`–`<h3>` tags; headings are styled text | Real heading hierarchy (SEO + accessibility) |
| Layout | Feature cards and the technology section overflow the window at ~1040px wide (text cut off) | Fluid grid, tested at 375/768/1024/1440 |
| Strongest asset | Real dashboard screenshot ("Air Conditioning Terminal") in "Your Building's AI Brain" | Promote it to the hero |

The hero signals "generic AI" rather than "real assets", the type and orange have drifted from the brand, and the page lacks semantic structure. The new site moves to light-first with navy depth sections and puts the real product UI at the top.

## Colour

Light is default. Dark mode is supported via the same tokens.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--bg` | `#FFFFFF` | `#0A1626` | Page background |
| `--surface` | `#F7F9FB` | `#102033` | Alternate sections, cards |
| `--surface-navy` | `#0F3C72` | `#0F3C72` | Depth sections (technology, proof numbers, footer) |
| `--border` | `#E3E9EF` | `#22364F` | Dividers, card and input borders |
| `--text` | `#18222E` | `#EEF2F6` | Headings and body |
| `--text-muted` | `#58626E` | `#AFC0D6` | Ledes, captions, meta |
| `--text-on-navy` | `#FFFFFF` / `#AFC0D6` (body) | same | Text on navy sections |
| `--primary` | `#0F3C72` | `#7FA8DC` | Links, secondary buttons, focus ring, active nav |
| `--action` | `#F2A024` | `#F2A024` | **Primary CTA fill only** ("Request a demo"), 6px top band, one data highlight per view |
| `--action-hover` | `#E8941C` | `#F7B54D` | CTA hover |
| `--on-action` | `#18222E` | `#18222E` | Text on orange (never white: white on orange fails contrast) |
| `--success` | `#2E8B57` | `#4CB97E` | Savings up, compliant |
| `--warning` | `#B7791F` | `#E0A84A` | Attention states |
| `--error` | `#C0392B` | `#E5675A` | Form errors |

Rules: orange is never text on white (≈2:1). At most one orange element per viewport besides the top band. No gradients on text; the only gradient allowed is a navy-to-transparent scrim on photos for legibility.

## Typography

- **Poppins** (display, 500–700): headings, eyebrows, big numbers, buttons.
- **Roboto** (body, 400/500): paragraphs, form fields, tables, footer.

| Step | Size / line-height | Weight | Use |
|---|---|---|---|
| `--fs-display` | 56 / 1.08 (36 mobile) | Poppins 600, -0.015em | Hero headline only |
| `--fs-h1` | 40 / 1.12 (30) | Poppins 600 | Page titles |
| `--fs-h2` | 30 / 1.2 (24) | Poppins 600 | Section titles |
| `--fs-h3` | 20 / 1.3 | Poppins 600 | Card and feature titles |
| `--fs-lede` | 20 / 1.55 (18) | Roboto 400 | Section intros |
| `--fs-body` | 17 / 1.6 | Roboto 400 | Running text |
| `--fs-small` | 14 / 1.5 | Roboto 400 | Captions, meta, footer |
| `--fs-eyebrow` | 12 / 1.2, uppercase, 0.14em | Poppins 600, `--primary` | Section labels |
| `--fs-stat` | 48 / 1 | Poppins 700 | Proof numbers (e.g. % energy saved) |

Body measure: max 68ch.

## Spacing and layout

- 8px base scale: `4, 8, 12, 16, 24, 32, 48, 64, 96, 128`.
- Section padding: 96px desktop, 64px mobile.
- Content width 1200px; text columns 720px. Side gutter 24px (16px under 480px).
- Grid: 12 columns, 24px gap. Prefer asymmetric splits (7/5, 5/7) over centred stacks; centre only the final CTA band.

## Shape and depth

- Radius: `--r-sm 6px` (inputs, chips), `--r-md 10px` (buttons, cards), `--r-lg 16px` (hero media, large panels). Not pills — that is PassiveLogic's look.
- Shadows: one only, `--shadow-1: 0 1px 2px rgba(15,60,114,.06), 0 8px 24px rgba(15,60,114,.08)` for floating UI chips and the demo form. Cards use a 1px border, no shadow.

## Components

- **Top band:** 6px `--action` bar across the top of every page (carries the deck brand into the web).
- **Nav:** white, sticky, 72px; colour logo left; 4–5 links in `--text`; one orange "Request a demo" button right. On navy hero variants, white logo without strapline.
- **Buttons:**
  - Primary: `--action` fill, `--on-action` text, Poppins 600 15px, 12×20 padding, `--r-md`. Hover `--action-hover`. Focus: 3px `--primary` ring offset 2px. Disabled: `--border` fill, `--text-muted` text.
  - Secondary: 1.5px `--primary` border, `--primary` text, transparent. Hover `--surface` fill.
  - Quiet: `--primary` text link with arrow, underline on hover.
- **Links:** `--primary`, underline offset 3px on hover; visited unchanged.
- **Inputs:** 48px tall, 1px `--border`, `--r-sm`, Roboto 16px; label above (never placeholder-only); focus border `--primary` + ring; error border and message in `--error`.
- **Cards:** `--surface` or white with 1px border, `--r-md`, 32px padding. Vary layouts — mix one large feature card with smaller ones; never five identical cards.
- **Stat block:** big number in Poppins 700 navy, one orange underline on the headline stat only, source note in `--fs-small`.
- **Navy depth section:** `--surface-navy` background, white headings, `#AFC0D6` body; used max twice per page (technology explainer, proof).
- **Footer:** navy, white logo without strapline, entity list (SG, UK), `info@janusd.com`, legal links.

## Imagery and icons

- **Photos:** real buildings and plant rooms (chillers, AHUs, control rooms), ideally from actual deployments, cool natural light. Overlay product UI chips ("Chiller 2 · setpoint adjusted · −14% kWh") with `--shadow-1` — Willow's technique proves the product rather than describing it.
- **Product UI:** real dashboard screenshots in a `--r-lg` frame; no fake 3D twins.
- **Banned:** glowing portals, binary/matrix rain, robot hands, blue-purple neon, AI-generated cityscapes (the current hero).
- **Icons:** Lucide, 1.5px stroke, 20/24px, `--primary`. No emoji.
- **Video:** short, muted, looped clips of the product working; poster frame required.

## Avoid

Purple-blue gradients, glassmorphism, gradient headline text, centred everything, five identical numbered feature cards (current site), pill buttons, orange used for decoration.
