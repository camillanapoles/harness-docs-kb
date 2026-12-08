# Harness Docs Knowledge Plugin

## What This Is

This project turns the repository's complete Harness documentation corpus into a reusable, agent-consumable knowledge plugin, while preserving the corpus itself as the source of truth. It uses GSD Core to govern project lifecycle and the user's AST annex as the architecture/orchestration model; Ponytail is the implementation soft-skill.

## Core Value

An agent can reliably find, interpret, and cite relevant Harness documentation from the full repository corpus without replacing source pages with lossy summaries.

## Requirements

### Validated

- The repository contains a Harness docs corpus, MkDocs configuration, hierarchical `INDEX.md`, and graph metadata (baseline recorded in `.planning/STATE.md`).
- GSD Core 1.24.0 was installed locally and its project-init query recognizes the installed agent set.
- Ponytail's upstream skill is present in both the generic `.agents/skills/` location and the Claude project skill location.

### Active

- [ ] Preserve the AST annex as normative orchestration memory and apply its four invariants, C0–C9 category model, dependency rules, write authority, and D1–D14 gaps.
- [ ] Package the full `docs/` corpus as a discoverable agent knowledge skill/plugin with retrieval instructions and coverage/quality checks.
- [ ] Establish reproducible workspace foundation, session continuity, and explicit GSD/Ponytail interoperability rules.
- [ ] Add CI/GitOps checks that verify corpus/index/graph/plugin integrity without rewriting the source corpus.
- [ ] Validate GSD requirements, roadmap, and plans before autonomous phase execution.

### Out of Scope

- Implementing the AST software kernel or closing D1–D14 in application code — this repository is a documentation knowledge base and the annex says gaps require decisions before implementation.
- Replacing Harness documentation with generated summaries — source pages remain authoritative.
- Installing user-level tools outside this repository or changing the current branch — workspace-local files and current branch are the scope.

## Context

- Existing repository: 8,061 markdown pages/nodes, 26,213 directed links, 1,273 isolated graph nodes; `INDEX.md` is about 1.25 MB and `graph.json` about 14.35 MB.
- The corpus is organized under `docs/`; MkDocs Material publishes it to GitHub Pages via `.github/workflows/deploy-mkdocs.yml` on pushes to `main`.
- Some markdown files contain frontmatter only and many graph nodes report zero `chars_text`; knowledge packaging must preserve these distinctions and detect incomplete/empty pages rather than assume content exists.
- Runtime available in this workspace is Arena Agent Mode. GSD's Claude Code commands are installed as workspace assets, but slash-command dispatch and GSD Agent subagent spawning are not exposed to this session. CLI validation can be performed; the autonomous command must not be represented as executed unless an actual GSD runtime invokes it.

## Constraints

- **AST architecture**: `.planning/reference/AST.md` and `.planning/rules/AST-GOVERNANCE.md` govern architecture and orchestration.
- **Source fidelity**: `docs/` is the complete source of truth; do not delete pages or conflate missing bodies with missing topics.
- **Interoperability**: GSD owns lifecycle/gates; Ponytail owns minimal implementation style and cannot bypass requirements.
- **Runtime**: Node v22.22.3 is installed; GSD Core 1.24.0 reports Node >=24 as its package engine requirement. The installer and CLI initialization query succeeded on Node 22, but a supported Node 24 runtime remains to be verified.
- **Git**: stay on `arena/bb3d5f3a-harness-docs-kb`; no branch creation or switching.

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Keep corpus pages as source; make the plugin a retrieval layer | Prevent lossy duplication and keep future source refreshes straightforward | — Pending |
| Use AST as project governance, not as permission to build the absent AST kernel | User explicitly frames this repo as KNOWLEDGE and says unresolved gaps must be addressed before code | — Pending |
| Evaluate companion GSD modules only when directly useful; GSD Graph is a Phase 2 candidate | The user provided the companion-tool ecosystem; source retrieval and local multi-hop citations are relevant, but extra stores/hooks must not bypass GSD gates or replace current corpus metadata | — Pending |
| Store project rules and the Ponytail skill locally, with portable `.agents/skills/` placement | Makes the skill discoverable by generic skill-capable runtimes and locally available in Claude Code | — Pending |

---
*Last updated: 2026-12-08 after GSD Core and Ponytail foundation setup.*
