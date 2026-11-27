---
type: source
source_type: meeting
title: Marketing Recruitment Rubric Screening Sync — 3 Aug 2026
slug: 2026-08-03-marketing-recruitment-rubric-screening-sync
created: 2026-08-03
recorded_at: "2026-08-03T14:00:00Z"
captured_by: bonaventure-wong
attendees: [bonaventure-wong, michael-long, matthew-s]
duration_min: 11
fireflies_id: 01KZ3ZB038B9QY57P10BF7E2W5
fireflies_url: "https://app.fireflies.ai/view/01KZ3ZB038B9QY57P10BF7E2W5"
audience: department
departments: [office-of-ceo]
dept_scope: [office-of-ceo]
sensitivity: dept
task_tracker: none
parsed_at: "2026-11-04T13:18:15Z"
parser_version: 6
page_layout: 5
summary: "Bonaventure checked whether the recruiting pair (Michael Long and Matthews) have Claude/Cowork available to help screen the marketing-role CV pile, and found tooling gaps on all three sides: Michael has no Claude seat, Bonaventure's own access is broken, and the Cowork desktop app needs an IT-assist"
topics: [recruitment, candidate-screening, scoring-rubric, workable, marketing-hire, ai-tooling, claude-cowork, google-drive]
decisions: [workable-rubric-as-interim-candidate-screening, benchmark-in-house-rubric-engine-against-workable-top-five]
action_items_count: 4
confidence_overall: medium
original_title: Recruitment call - Mike/Matt/Bonaventure
people_review: clear
speaker_resolution: labelled
people_binding_sha: 8d76b13400eaea06
related: [claude]
meeting_qa_at: 2026-11-27T13:15:58Z
meeting_qa_version: 1
meeting_qa_blocked_count: 3
meeting_qa_status: awaiting-curator
meeting_qa_blocked_on: "ambiguous_source, person_merge"
meeting_qa_score: 0.62
digest_body_sha: 20d6e8de1a9f52b8
---

# Marketing Recruitment Rubric Screening Sync — 3 Aug 2026

**Source:** Fireflies recording, 11 minutes, with [[bonaventure-wong|Bonaventure Wong]], [[michael-long|Michael Long]] and [[matthew-s|matthews@janusd.com]]. Speakers as labelled in Fireflies. Written by janus-brain from the transcript.

## Summary

Bonaventure checked whether the recruiting pair (Michael Long and Matthews) have Claude/Cowork available to help screen the marketing-role CV pile, and found tooling gaps on all three sides: Michael has no Claude seat, Bonaventure's own access is broken, and the Cowork desktop app needs an IT-assisted reinstall before he can share the rubric engine he has already built. In the meantime Michael, Matthews and Andrew Soane agreed that every marketing candidate is scored against Andrew's rubric, which is being loaded into Workable so each applicant gets an equal review and a percentage match ratio - Workable's AI is acknowledged as weaker than the in-house engine still under construction, but it is the only tool ready today. Michael demonstrated the live Workable scorecard with must-have / nice-to-have / disqualifier fields and a worked example (Katie Chung returning an 80% fit). Andrew revised the rubric late Friday, so Matthews will re-enter it and re-run the assessment. The agreed way forward is a benchmark: Michael and Matthews package the job description plus the top five rubric-scored candidates into a shared Google Drive folder, Bonaventure scores the same five with his own engine, and the two weightings are compared before anything is built around it. The unresolved constraint is the roughly 55 candidates who applied through Workable and cannot be mass-downloaded, so they cannot be fed to the external engine.

## Decisions and directions

- **Score all marketing candidates against Andrew's rubric inside Workable as the interim screen.** Until the in-house rubric engine is ready, every marketing candidate is assessed in Workable against Andrew Soane's rubric so each applicant gets the same review basis and a percentage match ratio. See workable-rubric-as-interim-candidate-screening.
- **Validate the in-house rubric engine by parallel-scoring the top five Workable candidates.** Michael and Matthews will hand over the job description and their top five Workable-rated candidates so Bonaventure can score the same five with his own engine and compare weightings before the team builds anything further around it. See benchmark-in-house-rubric-engine-against-workable-top-five.

## Action items

### By Tue 4 Aug

- [ ] **Share marketing candidate CVs in a Google Drive folder with Bonaventure.** Owner: Michael Long (not certain). Due Tue 4 Aug. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Bonaventure's rubric engine lives outside Workable, so it can only score candidates whose CVs are available as files in a shared folder.
  - Definition of done: Shared Google Drive folder with the marketing CVs created and shared with Bonaventure Wong.
  - Depends / related: Depends on Michael Long and Matthews collecting the CVs; the ~55 Workable-sourced applicants are excluded because Workable blocks mass download.
  - Owner reasoning: Direct delegation from Bonaventure to the recruiting pair on the call; Michael Long is the one who holds the CV pile and later confirms 'we'll put it in a share file'. He is not on the departments.yaml roster, so assignee_slug is null. Bonaventure asked for it 'before you leave', so the due date is the day after the call at the latest.
  - Parent task: Marketing role candidate screening
  - Search terms: marketing CVs, Google Drive folder, Workable, Bonaventure, candidate pack
  - Evidence: Bonaventure Wong: Just put all those CVs in a shared folder, share drive on Google and invite me.
- [ ] **Resolve Claude/Cowork access for the recruitment screeners with IT.** Owner: [[bonaventure-wong|Bonaventure Wong]] (not certain). Due Tue 4 Aug.
  - Why: The rubric engine Bonaventure built cannot be shared with the recruiters while Claude access is broken and the Cowork desktop app is out of date.
  - Definition of done: Claude access restored/provisioned and the latest Cowork desktop app installed for the recruitment screeners.
  - Depends / related: Depends on IT; blocks handover of the in-house rubric engine to Michael Long and Matthews.
  - Owner reasoning: First-person commitment by Bonaventure ('I'll check with the guys tomorrow'). A second, adjacent utterance about speaking to the IT guys to get the newer desktop app installed is labelled Bonaventure but reads as the other party answering his question, so the split of IT follow-up between Bonaventure and Michael Long is not fully reliable.
  - Search terms: Claude access, Cowork desktop, IT licensing, recruitment screening tooling
  - Evidence: Bonaventure Wong: Yeah, I'm included just because it's not working. I'll check with the guys tomorrow to see if that can be okay.

### This week

- [ ] **Send job description plus top five rated marketing candidates for engine benchmark.** Owner: Michael Long. Raised by [[bonaventure-wong|Bonaventure Wong]].
  - Why: Bonaventure wants to compare his engine's ranking against Workable's percentage match on the same five candidates before the team builds further on either.
  - Definition of done: JD plus the five top-rated candidates delivered to Bonaventure in the shared folder.
  - Depends / related: Depends on the shared Google Drive folder task and on the updated rubric assessment being re-run in Workable; joint work with Matthews.
  - Owner reasoning: First-person commitment by Michael Long immediately after Bonaventure asked for the best five; Michael names Matthews as joint executor. Neither is on the roster, so assignee_slug is null.
  - Parent task: Rubric engine benchmark vs Workable AI scoring
  - Search terms: job description, top five candidates, rubric benchmark, Workable scoring, marketing hire
  - Evidence: Michael Long: Yeah, I'll get you the JD and the top five. Or I'll do it with Matthews.
- [ ] **Update Workable rubric with Andrew's revised version and re-run the assessment.** Owner: Matthews (not certain). Raised by [[andrew-soane|Andrew Soane]].
  - Why: Andrew revised the marketing rubric late Friday; scores generated from the old rubric do not reflect the criteria he now wants applied.
  - Definition of done: Revised rubric entered in Workable and the assessment re-run across the candidate pool.
  - Depends / related: Depends on Andrew Soane's updated rubric; owner is either Matthews or Michael Long - the transcript names both.
  - Owner reasoning: Michael Long states 'Matt's going to go through and update it', but later says 'what he wants is me to update the rubrics with the new rubrics from late Friday and then run this assessment again' - so the update sits with the Michael/Matthews pair and the exact owner is ambiguous. Neither is on the roster, so assignee_slug is null.
  - Parent task: Marketing role candidate screening
  - Search terms: rubric update, Workable scorecard, Andrew Soane rubric, re-run assessment, marketing hire
  - Evidence: Michael Long: He's updated it so Matt's going to go through and update it and it's got a measuring measurement on the scorecard.
- Run the rubric-engine comparison with the recruiting pair this week and get the screening setup complete. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Continue the current Workable screening run, filter down to the strongest marketing candidates and move the shortlist forward. Owner: Michael Long.
- Explore distributing the in-house rubric engine's logic as a markdown document the recruiters can use while tool access is blocked. Owner: Bonaventure Wong. Raised by [[bonaventure-wong|Bonaventure Wong]].

### Longer horizon

- Build an in-house rubric-based candidate screening engine that supersedes Workable's AI scoring as the company's assessment system. Horizon: weeks.
- Converge the recruiting workflow on a single scoring standard so every candidate is reviewed on identical criteria with a comparable match percentage. Owner: [[andrew-soane|Andrew Soane]]. Horizon: quarter.

## Blockers

- Bonaventure cannot share the rubric engine he has already built because his Claude access is not working and the Cowork desktop application on the recruiting side needs an IT-assisted update. Blocks [[bonaventure-wong]]. Owner: [[bonaventure-wong|Bonaventure Wong]].
- Michael Long has no Claude seat, so the AI-assisted screening approach cannot be used on the recruiting side at all yet. Owner: [[bonaventure-wong|Bonaventure Wong]].
- The in-house rubric engine is not finished, which forces the team onto Workable's weaker AI scoring for this hiring round.

## Findings

- Roughly 55 candidates applied through Workable and their records cannot be mass-downloaded, so that cohort cannot be exported to any external scoring engine.
- The Workable shortlist was seeded with hand-picked 'best' candidates from the other sourcing platform rather than the whole pool, which partially undercuts the stated goal of reviewing everyone on identical criteria. (not certain)
- The Workable rubric build is already live and producing fit descriptors with match percentages - a worked example in the meeting returned an 80% fit for one of the candidates Andrew had flagged.
- **Speaker diarization on this recording collapsed.** 'Matthews' never appears as a speaker label despite attending, and several utterances that are clearly the recruiters answering Bonaventure's questions are attributed to Bonaventure.

## Open questions

- How can the roughly 55 candidates who applied through Workable be scored by the in-house rubric engine given Workable blocks mass download? (Bonaventure Wong)
- Which scoring system becomes canonical for candidate assessment - Workable's built-in AI or the in-house rubric engine? (Bonaventure Wong)

## Topics

- recruitment
- candidate-screening
- scoring-rubric
- workable
- marketing-hire
- ai-tooling
- claude-cowork
- google-drive

## Related

- Person: [[andrew-soane]] — authored the marketing hiring rubric, revised it late Friday and requires all candidates reviewed on identical criteria; not present on the call
- Vendor: [[workable]] — the ATS where the rubric screen is running; its export limit is the meeting's central constraint
- Vendor: [[accessify]] — source platform for the hand-picked shortlist and the home of the in-house rubric engine under construction; name uncertain in transcript
- Concept candidate: Rubric Based Candidate Screening — the meeting's operating method: must-have / nice-to-have / disqualifier criteria producing a fit descriptor and percentage match ratio per candidate

## Tool mentions

- [[workable]] — ATS holding the marketing applicants; the rubric and AI scoring are being configured inside it
- [[claude]] — intended AI assistant for CV screening; seats/access are incomplete across the three participants
- [[claude-cowork]] — desktop tool Bonaventure wants the recruiters to use; install needs an IT-assisted update
- [[google-drive]] — delivery mechanism for the CV pack, job description and top-five candidates
- [[accessify]] — the other sourcing/assessment platform the shortlist was picked from and where the more advanced rubric engine is being built; the name is garbled in the transcript as 'accessify' / 'SSify'

## Transcript

Raw transcript stays in Fireflies: [original meeting](https://app.fireflies.ai/view/01KZ3ZB038B9QY57P10BF7E2W5).
