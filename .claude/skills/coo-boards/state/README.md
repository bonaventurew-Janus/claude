# coo-boards run state

Both files here are gitignored — they are machine-local operating state, not knowledge.

- `processed.json` — the idempotency ledger: which meeting slugs have been handled and
  what came of each. Regenerable: the authoritative record is the `source` column on the
  boards themselves, so if this is lost, rebuild it by reading `source` across all boards
  rather than reprocessing the corpus from scratch.
- `config.local.json` — `{"mode": "preview"}` or `{"mode": "direct-write"}`. Absent means
  preview. A scheduled run reads this and must never change it.
