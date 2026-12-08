# Phase 2: Harness Knowledge Plugin — Context

**Gathered:** 2026-12-08
**Status:** Manual rubric review completed with revisions; independent GSD subagent review remains unavailable

<domain>
## Phase Boundary

Deliver a portable agent skill/plugin that lets an agent retrieve and cite knowledge from the complete repository documentation corpus (`docs/`) using `INDEX.md` and `graph.json` as navigation metadata. Preserve source documents as the source of truth. Do not change Harness product documentation.

</domain>

<decisions>
## Implementation Decisions

### Knowledge source authority
- The complete repository `docs/` tree is the source-of-truth content, not generated summaries.
- The skill must work in this repository/workspace with the corpus checked out; do not imply the standalone skill copy embeds or transports all 8,061 pages.
- Any future standalone distribution that needs access to source content must explicitly include or resolve the corpus; no silent lossy subset is acceptable.

### Retrieval and citations
- Retrieval must support exact text search, hierarchical index navigation, and graph-based neighbor traversal.
- Answers must be grounded in the source markdown paths and distinguish source facts, inference, and corpus gaps.
- Product boundaries and release-note freshness must be checked; conflicting source pages must be reported rather than silently reconciled.

### Corpus gaps
- Baseline graph records 8,061 nodes, 26,213 edges, 1,273 isolated nodes, and 2,789 nodes with `chars_text: 0`.
- Empty metadata, isolated graph nodes, or frontmatter-only pages are not proof that a topic is absent; inspect the actual markdown and related pages.

### Strategic GSD module use
- Evaluate `@opengsd/gsd-graph` because source-grounded multi-hop relationships could improve retrieval across this corpus.
- Evaluate only after the Phase 2 plan has a documented review and the execution gate is met. If GSD subagent/runtime dispatch is available, use the actual GSD workflow; if unavailable, the user's explicit authorization permits a serial manual fallback after a non-independent rubric review. Label manual execution honestly and never claim `/gsd-autonomous`. Use a throwaway `/tmp` store; do not run project `enable`, install hooks/MCP, or commit a second graph.
- Keep current `docs/`, `INDEX.md`, and `graph.json` authoritative; adopt GSD Graph only if the evaluation proves improved citations/retrieval and acceptable maintenance.
- The checked npm 0.4.0 README describes JSON as the authoritative store and embeddings as optional; re-check package release and do not assume the user-supplied SQLite-vector description applies to that release.

### Claude's Discretion
- File layout and wording for a lightweight skill, as long as it remains compatible with Skills CLI and preserves complete source access.
- Whether a generated corpus map is static or refreshed, provided counts are clearly dated and checks do not mutate source pages.

</decisions>

<specifics>
## Specific Ideas

- The repository itself is the KNOWLEDGE. The plugin is a retrieval/instruction layer over its full documentation, not a new replacement corpus.
- Keep a baseline corpus map for the product sections and quality caveats.

</specifics>

<canonical_refs>
## Canonical References

- `.planning/PROJECT.md` — product scope, constraints, and source-fidelity decision.
- `.planning/REQUIREMENTS.md` — KNOW-01 through KNOW-04.
- `.planning/reference/AST.md` — AST model is governance context, not a source of Harness product facts.
- `.planning/reference/GSD-MODULE-STRATEGY.md` — selection criteria and safe evaluation contract for companion GSD tools.
- `.agents/skills/harness-docs-kb/SKILL.md` — current retrieval-skill draft.
- `.agents/skills/harness-docs-kb/plugin.json` — current plugin metadata draft.
- `INDEX.md` — hierarchical navigation index.
- `graph.json` — source-page node/edge metadata.
- `docs/` — authoritative documentation content.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `.agents/skills/harness-docs-kb/` and `.claude/skills/harness-docs-kb/` — initial skill copies already installed and tracked by Skills CLI.
- `.agents/skills/harness-docs-kb/references/corpus-map.md` — generated baseline product-area and corpus statistics.
- `docs/`, `INDEX.md`, and `graph.json` — full content plus navigation metadata.

### Established Patterns
- Current plugin should use the repository's existing Skills CLI/GSD agent-skill configuration, not introduce another runtime or dependency.
- Preserve exact docs paths; graph paths are relative to `docs/`.

### Integration Points
- `.planning/config.json` injects the skill into GSD research, planning, execution, review, and documentation agents.
- Future CI checks belong in Phase 3 and should validate the content/source index rather than produce a second truth corpus.

</code_context>

<deferred>
## Deferred Ideas

- Full corpus export or sync to unrelated repositories, including external storage strategy and versioned corpus releases — requires explicit distribution requirements.
- Automated source-document updates or summarization.
- Changing upstream Harness documentation, graph-generation logic, or MkDocs navigation behavior.

</deferred>

---

*Phase: 02-harness-knowledge-plugin*
*Context gathered: 2026-12-08*
