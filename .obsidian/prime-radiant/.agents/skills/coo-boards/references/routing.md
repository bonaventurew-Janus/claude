# Routing an objective to a board

## The rule that overrides everything else

**Route by what the objective is about, not by who mentioned it or where it came up.**
A hiring blocker raised in a Finance meeting belongs on HR & People. A cloud-spend
objective raised in an AI Office meeting belongs on IT & Ops.

The meeting only sets a *prior*. The objective's own subject matter decides.

## Why the vault's frontmatter cannot do this

`departments:` and `dept_scope:` are tagged `office-of-ceo` on 109 of 114 meeting pages —
this is the CEO's vault, so every meeting he attends is tagged to his department. There is
effectively no departmental signal in the frontmatter. Do not try to route from it.

## The prior: recurring meetings map cleanly to boards

The CEO runs a stable weekly cadence, and the meeting title plus the non-CEO participant
identifies the board almost deterministically. Observed in both the vault corpus and
Fireflies:

| Meeting title | Non-CEO participant | Default board |
|---|---|---|
| Finance | anng@ (Ann Greed) | Finance |
| Marketing -CEO / marketing | andrews@ (Andrew Soane) | Marketing |
| IT Meeting | euclidw@, andreyt@ | IT & Ops |
| AI Native - CEO | michaelb@, jehada@ | AI Office |
| CTO update | jona@ (Jon Austin) | Engineering & Platform |
| HR / HR meeting | theresaw@ (Theresa Wong) | HR & People |
| Emma / Certification-Trading weekly | emmam@ (Emma McCall) | Training & Certification |
| Singapore update / Joyce update / Singapore catch-up | joycew@ (Joyce Woo) | Singapore |
| P to J Transition CEO weekly | euclidw@, rosaw@ | PJ Office |
| — | lysanderl@ (Lysander Liu) | Delivery & PMO |
| Townhall, external investor and partner calls, market-entry calls | external domains | Office of CEO |

Board IDs and the canonical head per board are in
`processes/monday-coo-office-config.json`. Read them from there rather than hardcoding —
that file is the single source of truth and is verified against the live workspace at the
start of every run.

## Meetings to skip entirely

Fireflies records things that are not meetings. In the 20 Jul – 18 Aug window these
appeared and none carry board content:

- **Untitled time-stamped recordings** — `Jul 30, 02:10 PM`, `Jul 28, 02:15 PM`,
  `Jul 27, 03:05 PM`. Accidental or ambient captures.
- **Email-thread recordings** — titles beginning `RE:` or `Re:`, e.g.
  `RE: Janus Digital Global Holdings - CAY [...]`, `Re: H&B TWO JANUS DIGITAL GLOBAL`.
  These are corporate-services email threads, not conversations.
- **`Lunch`** and similar social entries.
- **Duplicate pairs** — Fireflies emits both `Meet – <title>` and `<title>` for the same
  slot. Treat them as one meeting; prefer the entry with the longer transcript.

## Multi-board meetings

One meeting routinely touches several boards, and that is normal rather than a problem.
The 2026-06-04 Singapore setup meeting alone produced Finance, Legal, IT, HR, Operations
and Marketing material. Split the candidates and route each independently; do not force a
meeting onto a single board.

## Country boards versus department boards

Singapore is a **country** board, not a department board. An objective goes on Singapore
when it is about standing up or running the Singapore market — entity, local banking, local
hires, local go-to-market. It goes on a department board when it is a group-level function
that happens to have been discussed with the Singapore CEO.

The split that matters in practice: "Singapore bank account open" is Singapore. "Group
treasury policy adopted" is Finance, even if Joyce raised it.

Country boards have five workstream groups instead of one, so a create needs the right
`groupId`: Entity & Legal (`topics`), Finance & Banking, Office & IT, People, Go-to-market.
Group IDs are in the config.

## When routing is genuinely ambiguous

Do not guess and do not split one objective across two boards. Pick the board that owns the
*outcome*, and if that is still unclear after reading the objective's substance, skip it and
put it in the run summary's "flagged for your call" line with both candidate boards named.
One line in a summary costs nothing; a duplicated objective on two boards costs the CEO
trust in the numbers.

## Functions without their own board

Legal, BD & Partnerships, and ISO have no boards yet — no head is in seat and on Monday.
Until they do:

- Legal, BD, Partnerships objectives → **Office of CEO**
- ISO objectives → **Training & Certification**

The config records this. When a board is added for one of these, the config changes first.
