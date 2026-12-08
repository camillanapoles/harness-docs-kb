# Roadmap: Harness Docs Knowledge Plugin

## Overview

Establish reproducible GSD/Ponytail governance and AST continuity, then package the existing complete Harness corpus as a retrieval-first agent knowledge skill, and finally add automated integrity checks aligned with the repository's MkDocs/GitOps delivery. Execution does not begin until this roadmap and the plans are reviewed and validated.

## Phases

- [ ] **Phase 1: Foundation and Continuity** - Install and verify GSD Core/Ponytail, preserve AST governance, initialize GSD project state and validate plans.
- [ ] **Phase 2: Harness Knowledge Plugin** - Create reusable retrieval skill and map the full corpus/index/graph without source loss.
- [ ] **Phase 3: GitOps, CI/CD, and Release Validation** - Automate integrity/coverage checks and preserve the existing MkDocs deployment path.

## Phase Details

Requirements source and traceability: `.planning/REQUIREMENTS.md`.

### Phase 1: Foundation and Continuity
**Goal**: Every future session has verified workflow tools, enforceable AST/GSD/Ponytail rules, and reviewable project/phase state.
**Depends on**: Nothing (first phase)
**Requirements**: [FOUND-01, FOUND-02, FOUND-03, FOUND-04, GOV-01]
**Success Criteria** (what must be TRUE):
  1. A new session can locate installation state and follow workspace rules for GSD Core and Ponytail.
  2. AST annex and its invariants, categories, dependencies, write authority, and open gaps remain available and referenced by project rules.
  3. PROJECT, REQUIREMENTS, ROADMAP, STATE, and executable phase plans are present; all v1 requirements are traceable.
  4. GSD CLI reports project initialization and phase structure without errors; a plan review gate is recorded before execution.
**Plans**: 1 plan

Plans:
- [ ] 01-01: Establish workspace governance, AST memory, GSD/Ponytail interoperability, and validated planning artifacts.

### Phase 2: Harness Knowledge Plugin
**Goal**: A compatible agent skill can navigate, retrieve, and cite the complete Harness documentation corpus.
**Depends on**: Phase 1
**Requirements**: [KNOW-01, KNOW-02, KNOW-03, KNOW-04]
**Success Criteria** (what must be TRUE):
  1. The plugin describes the full repository corpus as its knowledge base and provides repeatable topic, text, and graph navigation.
  2. Agents can trace recommendations back to source markdown paths and use linked pages to resolve context.
  3. Empty/frontmatter-only pages and isolated nodes are explicitly surfaced as coverage gaps, not silently represented as complete knowledge.
  4. No source documentation page is removed or replaced by derived summaries.
  5. GSD Graph is adopted only if a planned offline evaluation demonstrates improved source-grounded retrieval; otherwise the existing graph remains the only graph authority.
**Plans**: 2 plans

Plans:
- [ ] 02-01: Evaluate GSD Graph safely and finalize the portable source-grounded knowledge skill.
- [ ] 02-02: Add repeatable corpus/index/graph consistency checks and fixture tests.

### Phase 3: GitOps, CI/CD, and Release Validation
**Goal**: Changes to the knowledge plugin and its navigation metadata are continuously checked and safely deployed with existing docs.
**Depends on**: Phase 2
**Requirements**: [GOV-02, GOV-03]
**Success Criteria** (what must be TRUE):
  1. CI verifies docs/page/index/graph counts and referential integrity with actionable failures.
  2. CI verifies plugin metadata and retrieval documentation are present and discoverable.
  3. Existing MkDocs Material GitHub Pages deployment remains functional and branch behavior is documented.
  4. State/roadmap/verification artifacts identify release evidence and next-session resume point.
**Plans**: 1 plan

Plans:
- [ ] 03-01: Add corpus/plugin integrity checks to GitOps CI and verify MkDocs deployment compatibility.

## Progress

**Execution Order:** 1 → 2 → 3

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Foundation and Continuity | 0/1 (GSD) | Manual rubric review and both verification tasks passed; no GSD SUMMARY/formal phase closure is claimed | 2026-12-08 (manual) |
| 2. Harness Knowledge Plugin | 0/2 (GSD); 2/2 manually | Validator and eight fixture tests pass over 8,061 pages; source docs/index/graph unchanged. GSD Graph full build timed out (>30 min), no graph created, adoption deferred. Manual review only. | 2026-12-08 (manual) |
| 3. GitOps, CI/CD, and Release Validation | 0/1 (GSD); 1/1 manually | Separate PR/main validation workflow and local checks pass; existing MkDocs deployment workflow is unchanged; no deployment occurred. Manual review/execution only, no GSD SUMMARY/VERIFICATION. | 2026-12-08 (manual) |
