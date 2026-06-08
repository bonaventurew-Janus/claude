---
type: source
source_type: laptop
title: Dhyey-Mehta_IT-Support-Specialist_Evaluation
slug: dhyey-mehta-it-support-specialist-evaluation
created: 2026-05-24
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.5
original_path: 'C:\Users\bonav\Downloads\Janus Slack Download\Dhyey-Mehta_IT-Support-Specialist_Evaluation.docx'
original_size: 21323
original_ext: .docx
category: docs
extracted_with: pandoc
extracted_at: '2026-06-08T02:05:58Z'
language: en
---

# Dhyey-Mehta_IT-Support-Specialist_Evaluation

_Extracted from `Downloads/Janus Slack Download/Dhyey-Mehta_IT-Support-Specialist_Evaluation.docx` on 2026-06-08._

**IT Support Specialist — Candidate Evaluation**

**Dhyey Mehta**

*Confidential — Internal Use Only*

|  |  |
|:---|:---|
| **Interview date** | 2026-04-09 |
| **Duration** | ~48 minutes |
| **Interviewers** | Andrey Tarasenko + technical evaluator |
| **Cases used** | Case 1, Case 2, Case 3 |
| **Device for Case 3** | Yes |
| **Recording reviewed** | Yes (Fireflies ID: 01KNRYM4V79HPFKJSXACY6W8ED) |
| **Scoring guide** | it-support-specialist_problem-solving_scoring-guide_v2.md |
| **Evaluator** | Claude (Opus 4.6) — structured review against v2 rubric |

**Executive Summary**

**Recommendation: Hire**

**Weighted score:** 41.5 / 60.75 *(Strong band, 38–50)*

**Minimum thresholds:** All passed.

**Confidence level:** Moderate. *The interview delivered approximately
70% of the intended structured assessment — Case 1 follow-up prompt and
the closing self-awareness question were not administered, and off-topic
conversation reduced Case 3 depth.*

Dhyey Mehta demonstrated solid end-to-end capability for the IT Support
Specialist role. His strongest case (Case 2 — email security incident)
scored 16.0/20.25, driven by genuinely empathetic user handling and a
complete resolution chain ending in structural prevention (2FA
enforcement). His weakest observable area was Case 3 communication,
where he focused on technical execution without addressing stakeholder
notification for the data exposure.

His technical breadth — managing 15 Google Workspaces, building a
make.com automation bridging ClickUp and JIRA, enforcing 2FA at scale,
DevOps/AWS work — is above the typical profile for this role level and
closely matches the Janus Digital stack. The most significant concern is
verbal delivery: he knows the right things to do but his explanations
are verbose and tangential, which could erode user confidence in live
support situations. This is coachable, not disqualifying.

**Interview Protocol Deviations**

These deviations materially affected the assessment and should be
considered when interpreting scores:

- **Case 1 follow-up was not delivered.** The prompt about moving the
  start date to tomorrow and granting 'same access as Sarah' was
  skipped. This is the primary discriminator for Case 1 — it tests
  pushback on unrealistic timelines and awareness of the security risk
  in cloning permissions without review. No data on either.

- **Closing self-awareness question was not asked.** Dimension G
  (Self-Awareness and Discipline, ×1.0) is unscored.

- **Significant off-topic conversation.** Extended discussion of layoffs
  at current employer, name pronunciation, personal life, licensing
  strategy, and VM infrastructure consumed roughly one-third of the
  48-minute interview, reducing structured case time.

- **Interviewers provided leading information in Case 2.** Key facts (no
  suspicious logins, 'I gave him my password') were fed rather than
  letting Dhyey arrive at them through investigation. This inflates
  apparent performance on Problem Framing and Structured Thinking.

- **Case 3 test environment constrained execution.** The Google
  Workspace was on a free/expired plan, disabling some admin features
  (e.g., email log search). This is an environment issue, not a
  candidate issue.

**Scoring Summary**

| **Dimension** | **Weight** | **Case 1** | **Case 2** | **Case 3** | **Wtd. Total** |
|:---|:--:|:--:|:--:|:--:|:--:|
| A. Problem Framing | ×1.0 | 2 | 2 | 2 | **6.0** |
| B. Structured Thinking | ×1.0 | 2 | 2 | 2 | **6.0** |
| C. Judgment & Prioritization | ×1.25 | 2 | 2 | 2 | **7.5** |
| D. Handling Uncertainty | ×1.0 | 2 | 2 | 2 | **6.0** |
| E. Communication & Diplomacy | ×1.5 | 2 | 3 | 1 | **9.0** |
| F. Practical Problem Solving | ×1.0 | 2 | 3 | 2 | **7.0** |
| **Case weighted total** |  | **13.5** | **16.0** | **12.0** | **41.5 / 60.75** |

**Interpretation band:** Strong (38–50) — solid competency across most
areas, ready with standard onboarding.

**Minimum Threshold Check**

| **Threshold** | **Status** | **Evidence** |
|:---|:--:|:---|
| Communication (E) scored above 0 in every case | **Pass** | Scores: 2, 3, 1 |
| Communication (E) average ≥ 1.5 | **Pass** | Average = 2.0 |
| No case has 3+ dimensions at zero | **Pass** | No zeros anywhere |
| Candidate asked at least one clarifying question | **Pass** | Multiple in Case 1 (department, OS, office) |

**Case 1 — New Hire Setup**

**Weighted total:** 13.5 / 20.25

**Scoring Detail**

| **Dimension** | **Wt** | **Raw** | **Weighted** | **Notes** |
|:---|:--:|:--:|:--:|:---|
| A. Problem Framing | ×1.0 | 2 | 2.0 | Asked about department, OS preference, office location, employee details. Went to HR first. Did not explicitly frame risks of acting without info. |
| B. Structured Thinking | ×1.0 | 2 | 2.0 | Sequence: HR → credentials → workstation → asset tracking → checklist. Delivery scattered; backtracked ('maybe I forgot to mention sorry'). |
| C. Judgment & Prioritization | ×1.25 | 2 | 2.5 | Considered Thursday vs. Friday workload. Follow-up not delivered — timeline pushback untested. |
| D. Handling Uncertainty | ×1.0 | 2 | 2.0 | Acknowledged unknowns, planned to source from HR, made explicit 'standard setup' assumption. |
| E. Communication & Diplomacy | ×1.5 | 2 | 3.0 | Professional approach to HR and manager. Verbose verbal delivery obscures good instincts. |
| F. Practical Problem Solving | ×1.0 | 2 | 2.0 | Good breadth: credentials, hardware, access (fingerprint/Slack/ClickUp), make.com automation. No edge-case thinking. |

**Key Strengths**

- Asked clarifying questions before acting — correct instinct for this
  scenario.

- Drew from a real, practiced onboarding workflow rather than theory.

- Mentioned ticketing, asset tracking, and checklists unprompted.

**Key Concerns**

- Follow-up prompt was not delivered; the primary discriminators for
  this case (timeline pushback and access-cloning risk) remain untested.

- Verbal delivery is disorganized — would need coaching on structured
  communication.

- No mention of edge cases (hardware unavailable, permission review
  before cloning access).

**Case 2 — "Someone Hacked My Email"**

**Weighted total:** 16.0 / 20.25 *(strongest case)*

**Scoring Detail**

| **Dimension** | **Wt** | **Raw** | **Weighted** | **Notes** |
|:---|:--:|:--:|:--:|:---|
| A. Problem Framing | ×1.0 | 2 | 2.0 | Went to admin logs first. Explicitly considered non-malicious explanations ('I'm not directly blaming him'). Didn't independently spot the 'no external compromise + professional messages = internal cause' pattern. |
| B. Structured Thinking | ×1.0 | 2 | 2.0 | Logical flow: logs → device sessions → inform employee → password change → investigate. Some structure came from interviewer prompting. |
| C. Judgment & Prioritization | ×1.25 | 2 | 2.5 | Investigated before concluding, changed password as precaution, escalated when credential sharing revealed. Appropriate triage. |
| D. Handling Uncertainty | ×1.0 | 2 | 2.0 | When logs showed nothing, pivoted to device sessions. Did not jump to conclusions. |
| E. Communication & Diplomacy | ×1.5 | 3 | 4.5 | Strongest dimension. Repeatedly calmed the user, adapted language for technical/non-technical audiences, handled the credential sharing revelation without blame, proposed diplomatic manager education. |
| F. Practical Problem Solving | ×1.0 | 3 | 3.0 | Complete chain: password reset → session logout → escalation → affected client review → corrective emails → 2FA enforcement with 7-day grace. Real prevention, not just one-time fix. |

**Key Strengths**

- Genuinely empathetic handling of a stressed user — calmed first,
  investigated in parallel.

- Complete resolution chain ending in structural prevention (2FA
  enforcement).

- Real-world experience at scale — 2FA enforcement across 15 Google
  Workspaces.

- Recognized credential sharing as both mystery resolution AND a policy
  violation requiring escalation.

**Key Concerns**

- Some investigation steps were prompted rather than self-directed.

- Did not independently frame the key diagnostic signal (professional
  message style + no external compromise).

- Verbose delivery obscures strong underlying judgment.

**Case 3 — AI-Assisted Troubleshooting (Google Drive Exposure)**

**Weighted total:** 12.0 / 20.25

**Scoring Detail**

| **Dimension** | **Wt** | **Raw** | **Weighted** | **Notes** |
|:---|:--:|:--:|:--:|:---|
| A. Problem Framing | ×1.0 | 2 | 2.0 | Identified sharing misconfiguration ('anyone with link' → 'restricted'). Understood folder/subfolder inheritance. Limited evidence of AI-framed problem statement. |
| B. Structured Thinking | ×1.0 | 2 | 2.0 | Sequence: sharing settings → change to restricted → activity logs → identify anonymous viewers. Audit check was interviewer-prompted. |
| C. Judgment & Prioritization | ×1.25 | 2 | 2.5 | Contained before investigating — correct priority. Exposure scope investigation was interviewer-prompted. |
| D. Handling Uncertainty | ×1.0 | 2 | 2.0 | Navigated admin console successfully. Adapted when email log search failed due to plan limitations. |
| E. Communication & Diplomacy | ×1.5 | 1 | 1.5 | Narrated technical steps but did not address stakeholder communication — no plan for management, client, or conversation with the team member who misconfigured sharing. |
| F. Practical Problem Solving | ×1.0 | 2 | 2.0 | Found and fixed sharing, checked audit logs, identified anonymous viewers. No prevention proposal (sharing policies, DLP alerts). |

**Key Strengths**

- Successfully found and fixed the sharing misconfiguration in a live
  admin console.

- Correctly applied containment-first priority (lock down before
  investigating).

- Showed genuine familiarity with Google Workspace admin tools (audit
  logs, email log search, device sessions).

**Key Concerns**

- No stakeholder communication plan for the data exposure — a critical
  omission for a security incident.

- AI tool usage was essentially unvalidated. Because he already knew the
  platform, the case did not force him into AI-assisted problem solving
  as designed.

- Off-topic drift (licensing, VM infrastructure) reduced available
  signal on the follow-up prompt.

**Closing Question — Self-Awareness and Discipline**

**Status:** *Not formally asked. Dimension G is unscored.*

Indirect indicators gathered during the interview: Dhyey referenced his
transition from pure IT admin to DevOps/AWS work (self-awareness of
growth path), described ClickUp dashboards and KPI tracking for his own
work (discipline instruments), and acknowledged his limitations with
unfamiliar systems. Insufficient signal to score against the rubric.

**Communication Assessment**

Communication carries the highest weight in the rubric (×1.5) and
deserves dedicated analysis.

**Substance: Strong**

His communication instincts are genuinely good. He calms users before
acting, adjusts language for technical level, walks people through
steps, and avoids blame. In Case 2, his handling of the employee was
empathetic and would work well in practice. He also thinks about
educating users proactively — for example, guiding managers on password
hygiene without being confrontational.

**Delivery: Needs Development**

His verbal output is verbose, tangential, and hard to follow. He starts
sentences, backtracks, adds tangents, and circles back. Quantitatively:
the transcript shows him frequently saying things like 'maybe I forgot
to mention sorry' and 'let me check — maybe I'm not sure.' In a written
support context (Slack, email, tickets), this is likely less
problematic. In live user-facing support (phone, video, in-person), it
could cause confusion or erode user confidence in his authority.

**English Proficiency**

Functional and sufficient for the role. Non-native patterns are present
but do not impede understanding. Per the scoring guide, accent and
non-native English patterns should not be over-penalized.

**Net Assessment**

Substance 2.5–3 average; delivery 1.5–2 average. Combined, a solid 2
with genuine strength in the empathy/diplomacy dimension. Delivery is
coachable with structured templates (e.g., canned ticket responses,
runbooks, escalation scripts) and practice.

**AI Tool Usage Assessment**

Limited data. In Case 3, Dhyey appeared to work primarily from existing
Google Workspace expertise rather than relying on AI tools. The
transcript shows him navigating the admin console directly. He
acknowledged having ChatGPT available but did not appear to use it
meaningfully during the case.

Contributing context: his current role uses ClickUp's built-in 'Brain
Max' AI for task summaries and catch-up workflows, so he has day-to-day
AI-as-productivity-tool experience. The case simply did not force him
into an unfamiliar technical domain where AI would be necessary.

**Scoring impact:** Inconclusive, not negative. To validate AI tool
usage genuinely, a follow-up exercise in a deliberately unfamiliar
platform (e.g., Azure Entra admin or a specific Intune scenario) would
be needed.

**Technical Breadth**

Dhyey demonstrated working experience with a broad stack that closely
matches the Janus Digital environment:

| **Area** | **Evidence** |
|:---|:---|
| **Google Workspace** | Strong. Manages 15 workspaces. Enforces 2FA at scale with grace period policy. Uses admin console, email log search, device management, sharing settings, audit logs. |
| **Ticketing / PM** | JIRA ITSM + ClickUp. Built make.com automation bridging ClickUp → JIRA for ticket routing. |
| **Identity / Access** | On-prem Active Directory, Google Workspace, Duo 2FA, Dashlane password manager. |
| **Infrastructure** | AWS (recent — 5–6 months, building pipelines), Cisco VPN, BitBucket. |
| **DNS / Domains** | Cloudflare, Namecheap. Manages 300–400 domains for his current employer. |
| **Microsoft** | 365 licensing familiarity, Intune/Entra concepts, Home vs Pro upgrade paths. |
| **Automation** | make.com (built the ClickUp-JIRA integration from scratch). |

This breadth is above typical for the role level and notably matches
Janus Digital's stack (Google Workspace, Slack, Intune, Entra ID). The
make.com automation initiative is a positive signal for someone who will
be expected to build rather than just maintain.

**Flags and Signals**

**Major Red Flags — None Triggered**

- Never asks clarifying questions → He asked multiple in Case 1.

- Blames employee aggressively in Case 2 → Opposite — empathetic
  throughout.

- Cannot use AI tool productively → Inconclusive, not failed.

- No awareness of user experience → Strong user awareness, especially
  Case 2.

- Escalates everything immediately → Investigated first, then escalated
  appropriately.

- Cannot adapt to new information → Adapted in Case 2 when credential
  sharing was revealed.

**Moderate Red Flags — 2 Triggered**

- **Long explanations with unclear prioritization.** His verbal delivery
  includes extensive tangential detail that obscures his actual
  priorities. He knows what matters; it takes effort to extract it.

- **Occasionally confident before fully verifying.** Declared things
  fixed or understood before all checks completed. Likely a
  communication style issue rather than a judgment issue, but worth
  monitoring.

**Strong Positive Signals**

- Asked questions before acting (Case 1).

- Navigated sensitive conversation with honesty and empathy (Case 2).

- Proposed preventive measures (2FA enforcement), not just fixes.

- Recognized credential sharing security implications without being
  told.

- Communicated in a way that would make a non-technical user feel heard.

- Willingly flexible on multi-timezone support (Singapore, Europe,
  Asia).

- Offered unprompted cost-saving insight (VMs vs. second laptops for
  developer sandboxes).

**Candidate Context**

- Second interview with Janus Digital — the first was apparently a more
  informal meeting; this one delivered the structured case studies.

- Currently employed at an AI company focused on building-maintenance
  IoT / preventive maintenance. The employer is cost-cutting and
  conducting incremental layoffs. He is still employed and looking
  proactively, not desperately.

- Based in the UAE. Comfortable supporting multiple time zones
  (Singapore, Europe, Asia).

- Preferred name: Mehta (his first name Dhyey is difficult for
  non-Indian speakers to pronounce and he expressed no preference either
  way).

- Volunteered an infrastructure cost-saving idea unprompted (VMs for
  developer sandboxes), showing initiative and commercial awareness.

**Final View**

Dhyey Mehta would be likely ready for the IT Support Specialist role at
Janus Digital. His practical experience, security awareness, and user
empathy are genuine strengths aligned with the team's stated priority of
soft skills over deep technical knowledge. The communication delivery
issue is real but coachable. His technical breadth is a strong match for
the environment.

The incomplete assessment (missing Case 1 follow-up, missing closing
question, off-topic drift in Case 3) means there is more uncertainty in
this recommendation than ideal. If any doubt remains, a brief 20–30
minute follow-up focused on two things would close the gaps:

- Deliver the Case 1 follow-up scenario verbally (timeline change +
  'same access as Sarah') to test pushback and security judgment.

- Place him in a genuinely unfamiliar technical scenario (e.g.,
  Azure/Entra admin or a specific Intune task) to validate AI-assisted
  problem solving.

*— End of Evaluation —*
