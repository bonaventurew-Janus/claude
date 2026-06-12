# entities/clients/

Client entity pages.

One file per client. Frontmatter `type: vendor` (clients use the same schema as vendors — external organisations the dept engages with) with `status`, `confidence`, and the common fields. For internal Janus people, use the top-level `people/<slug>.md`. For external vendors/tools, use the top-level `vendors/<slug>.md`.

Canonical under the single-vault layout (restored 2026-05-22 per the v1.2 amendment). Note: `entities/internal/`, `entities/external/`, and `entities/vendors/` are deprecated — use `people/<slug>.md` and `vendors/<slug>.md` instead.
