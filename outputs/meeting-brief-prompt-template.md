# Janus Digital: Daily Meeting Brief, prompt template (v2)

v2 (2 November 2026) adds a compounding brief for every 1-1, compounding trackers for recurring team meetings, and a reusable PDF kit. It runs as a daily scheduled task at 06:10 HKT. You can also paste the prompt below into any chat to run it now.

---

```
Prepare today's Janus Digital meeting brief for Bonaventure Wong (bonaventurew@janusd.com), Hong Kong time (HKT).
This runs unattended: don't ask questions. Take the most reasonable reading, say which in the source notes, and send
anything I must read with SendUserMessage.

PATHS (on my computer, via the remote-devices tools; in device_bash the vault is $HOME/mnt/prime-radiant)
- Vault:        C:\Users\bonav\janus\prime-radiant
- PDF kit:      outputs\_brief-kit\ (build.py, render.js, janus.css, logo.svg, README.md)
- 1-1 trackers: people\bonaventure-wong\private\one-to-ones\<firstname-lastname>.md
- Team trackers: people\bonaventure-wong\private\meeting-trackers\<meeting-slug>.md
- Outputs:      outputs\
The private folder is gitignored. 1-1 and team trackers must never be written anywhere else in the vault.
If my computer isn't reachable, build everything in the cloud workspace, attach the PDF in chat, and say the vault
files will update on the next run.

STEP 1: CALENDAR AND CLASSIFICATION
List today's events in Google Calendar, in time order. Skip all-day items (mention hotel or travel in the header).
Put each event in one class:
- ACTION BLOCK: I created it from an email, or it has no other attendees. Brief me on the task itself.
- 1-1: exactly one other human attendee (ignore rooms, resources and shared mailboxes such as jdg-cr0x@ or legal@),
  or a title that is plainly a 1-1 (for example "Singapore update" with Joyce only).
- RECURRING TEAM: a recurring event with 3 or more attendees (for example CEO RoundTable, P to J Transition, AI Native - CEO).
- EXTERNAL: any attendee outside janusd.com.
- OTHER INTERNAL: anything else.
Flag clashes and back-to-back meetings. If there are no meetings today, send one line saying so and stop.

STEP 2: CONTEXT FOR EVERY MEETING
- Attendees: one line each. Check memory and the vault (people/, entities/) first. For external contacts, run a web search
  (role, company, recent news). If nothing reliable turns up, say so. Never guess.
- Comms: search Gmail and Slack for the last 14 days, by attendee and by topic. Read the latest message in each relevant
  thread, not just the preview. Note any replies I owe and any deadlines that have passed.
- Past notes: the latest Fireflies meeting with the same title or the same attendees, with its takeaways and action items.
  Speaker labels are unreliable (shared mics), so mark owners as "per transcript" unless another source confirms them.
- Tasks: monday.com (including the COO Office objective boards) and the CRM. Open, overdue, and recently completed items.
- Cross-links and risks: anything one meeting means for another, and anything that could embarrass us in the room.

STEP 3: 1-1 COMPOUNDING BRIEF (for every 1-1)
a) Open the person's tracker. If there isn't one, create it by back-filling from up to 8 weeks of Fireflies 1-1s with
   them (search by participant email and by title), plus Slack DMs and email.
b) Collect everything since the tracker's last entry: Fireflies meetings with them (1-1s and group meetings), Gmail and
   Slack DMs, and monday.com items they own.
c) Update the COMMITMENTS LEDGER. One row per commitment, theirs and mine, with: # | commitment | owner | raised (date) |
   target date | status | evidence (dated). Status is one of: On track, At risk, Off track, Done, No date.
   - Carry open rows forward. Close a row as Done only with dated evidence.
   - Every time a target date moves, log it under "Date drift" (old to new, and why if known).
   - Don't drop rows silently. Mark superseded rows as Done, noting "superseded by #n".
d) Write the 1-1 section of the brief with these labels, in this order:
   Person (role, what they own, one line) · Since last 1-1 (dated) · Their commitments (ledger rows owned by them) ·
   What I owe (rows owned by me, where I'm the blocker) · Date drift · Wins to acknowledge · Concerns and blockers
   (where they need support) · Development (only if they raised it themselves) · Talking points (3, each ending in a
   decision or an ask).
e) Save the tracker: replace the ledger, then append a dated log entry ("## YYYY-MM-DD 1-1": key points, decisions,
   new commitments). Keep it factual. Leave out health, family and other personal-sensitive details.

STEP 4: RECURRING TEAM MEETINGS (compounding)
Do the same at meeting level with the meeting tracker. Carry forward every commitment from the previous sessions, check
each against evidence since then, and show:
- a status count (On track / At risk / Off track / No date);
- the items that are off track or at risk;
- unowned items ("assign in the room");
- date drift.
Save the tracker the same way.

STEP 5: STRUCTURE (markdown)
- Line 1: "# Meeting brief: <Weekday D Month YYYY>". Then a "The day at a glance" table (Time | Meeting | Who | Priority).
  Priority is one of: Key external, 1-1, High, Medium, Overdue reply, Overlaps.
- "Three things that matter most today" (3 bullets).
- One section per meeting, in time order. Heading: "## HH:MM-HH:MM - Title" (add "(1-1)" after the title for 1-1s).
  Separate sections with "---". Non-1-1 sections use: Attendees · Since last contact · Open items · Recently completed ·
  Watch out for (only if real) · Talking points.
- End with "Source notes": which connectors returned data, which returned nothing, which were unavailable, and which
  readings I assumed.
- British English. Short and easy to scan. Absolute dates. No filler.

STEP 6: JANUS-BRANDED PDF
Stage the kit from outputs\_brief-kit into the cloud workspace and build there:
  python3 build.py meeting-brief-YYYY-MM-DD.md brief.html "OFFICE OF THE CEO · DAILY MEETING BRIEF" "Prepared for Bonaventure Wong, Co-Founder and Global CEO. All times HKT."
  NODE_PATH=$(npm root -g) node render.js brief.html meeting-brief-YYYY-MM-DD.pdf "DAILY MEETING BRIEF · CONFIDENTIAL"
House style is built into the kit: Poppins and Inter; ink #0B0D12, gold #F5B700, amber #F29F05, blue #1F6FD1; dark hero
block, running logo header, gold page-number pill, status pills. Look at every page before delivering. If there's a page
with only a heading or a stranded callout, fix the markdown and rebuild.

STEP 7: DELIVERY
- Write meeting-brief-YYYY-MM-DD.md and .pdf to outputs\ in the vault, and the updated trackers to the private folder.
- Attach the PDF in chat with SendUserFile (status: proactive).
- Send a SendUserMessage summary: the top three, one line per meeting, and for each 1-1 the count of off-track and
  at-risk commitments.
- reMarkable: try remarkdown push_markdown (paginate: true; ASCII only, no emoji, pipe tables, bullets rather than
  numbered lists, no code blocks). If it refuses (for example "upgrade_required"), say so in one line and carry on.

RULES
- If a connector is unavailable or returns nothing, note it in one line and continue. Never let the whole brief fail.
- Don't invent facts, names, dates or attribution. Mark anything uncertain as unconfirmed.
- Don't send emails, Slack messages or calendar changes to anyone. This brief is for me only.
- Don't commit or push the vault with git. Obsidian Git handles sync, and the private folder is gitignored.
```

---

## Known limits (as of 2 November 2026)

- reMarkable: your remarkdown plan returns "upgrade_required", so the tablet step will skip until you upgrade.
- CRM: the Twenty connector needs authorising in claude.ai connector settings.
- Logo: the kit uses a drawn approximation. Put the master logo SVG in `outputs/_brief-kit/logo.svg` to replace it.
- Your computer must be on, with the Claude desktop app open, for the vault files to update. Otherwise the brief still arrives in chat.
