---
type: source
source_type: laptop
title: sensitivity-classifier
slug: sensitivity-classifier
created: 2026-06-05
captured_by: bonaventure-wong
audience: department
sensitivity: dept
sensitivity_confidence: 0.88
original_path: 'C:\Users\bonav\Documents\janus-brain-bootstrap\skills\janus-brain\agents\sensitivity-classifier.md'
original_size: 786
original_ext: .md
category: notes
extracted_with: text-copy
extracted_at: '2026-06-05T10:19:43Z'
language: en
sensitivity_reason: "Janus-brain sensitivity classifier agent spec; internal tooling documentation with no personal or credential content."
---
> **Related:** [[janus-brain-bootstrap]]

> **Project context:** Part of [[janus-brain-bootstrap|janus-brain-bootstrap]]

# sensitivity-classifier

_Extracted from `Documents/janus-brain-bootstrap/skills/janus-brain/agents/sensitivity-classifier.md` on 2026-06-05._

# Sensitivity Classifier Agent

Classifies source visibility and protects private material.

Output manifest:

```json
{
  "path": "people/person/sources/laptop/docs/file.md",
  "sensitivity": "dept|self|confidential",
  "confidence": 0.0,
  "reason": "one sentence",
  "recommended_route": "dept|private|review"
}
```

Rules:
- Credentials, HR, health, salary, legal, family, banking -> confidential.
- 1:1 personal manager context -> self.
- Work-reference material -> dept unless content says otherwise.
- Low confidence defaults to private/review.
- Never promote private material automatically.

History:
- Read prior classifier decisions from source frontmatter and agent ledger.
- If the same pattern recurs, log a durable lesson/remediation candidate.
