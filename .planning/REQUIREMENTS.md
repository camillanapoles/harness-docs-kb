# Requirements: Harness Docs Knowledge Plugin

**Defined:** 2026-12-08  
**Core Value:** Agents can reliably retrieve and cite the complete Harness documentation corpus without losing source fidelity.

## v1 Requirements

### Foundation and Governance

- [ ] **FOUND-01**: Workspace instructions require GSD Core and Ponytail to be installed/present and verified before project work.
- [ ] **FOUND-02**: Project rules define how GSD lifecycle gates interoperate with Ponytail's minimal-change soft-skill without bypassing requirements, AST invariants, or verification.
- [ ] **FOUND-03**: The source AST annex is retained as project orchestration memory with its C0–C9 taxonomy, four invariants, dependency rules, write matrix, and D1–D14 gaps.
- [ ] **FOUND-04**: Session continuity identifies canonical project state, current phase, blockers, and resume point.

### Knowledge Plugin

- [ ] **KNOW-01**: An agent skill/plugin explains how to search and consume the full `docs/` corpus, `INDEX.md`, and `graph.json` as knowledge sources.
- [ ] **KNOW-02**: Retrieval guidance covers topic navigation, exact-text search, graph neighbors, source citations, and empty/frontmatter-only pages.
- [ ] **KNOW-03**: Every corpus page remains available as source knowledge; derived metadata or summaries do not replace source documents.
- [ ] **KNOW-04**: A repeatable check measures corpus/graph/index consistency and flags empty-content pages and isolated graph nodes for review.

### Delivery and Governance

- [ ] **GOV-01**: Project requirements map to roadmap phases and executable plans with goal-backward must-haves.
- [ ] **GOV-02**: CI/GitOps validation protects corpus/plugin/index/graph integrity and the existing MkDocs deployment workflow.
- [ ] **GOV-03**: Planning is reviewed and validated before any autonomous execution; phase outcomes update durable continuity state.

## Out of Scope

| Feature | Reason |
|---------|--------|
| Implementing the AST kernel in application code | This repository's requested deliverable is Harness documentation knowledge; annex gaps require explicit specs/decisions first. |
| Rewriting/deleting the upstream documentation corpus | `docs/` is the authoritative knowledge source and must retain full coverage. |
| Automatically resolving D1–D14 policy decisions | These are critical gaps requiring explicit architectural decisions. |
| User-global plugin installation or changing branch identity | Scope is this workspace and current Arena branch. |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| FOUND-01 | Phase 1 | Pending |
| FOUND-02 | Phase 1 | Pending |
| FOUND-03 | Phase 1 | Pending |
| FOUND-04 | Phase 1 | Pending |
| KNOW-01 | Phase 2 | Pending |
| KNOW-02 | Phase 2 | Pending |
| KNOW-03 | Phase 2 | Pending |
| KNOW-04 | Phase 2 | Pending |
| GOV-01 | Phase 1 | Pending |
| GOV-02 | Phase 3 | Pending |
| GOV-03 | Phase 3 | Pending |

**Coverage:** 11 total v1 requirements; all 11 mapped; 0 unmapped.

---
*Requirements defined: 2026-12-08*  
*Last updated: 2026-12-08 after workspace foundation and project initialization.*
