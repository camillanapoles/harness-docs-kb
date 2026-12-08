# Phase 3: GitOps, CI/CD, and Release Validation — Context

**Gathered:** 2026-12-08
**Status:** Manual rubric review completed with revisions; independent GSD subagent review remains unavailable

<domain>
## Phase Boundary

Add automated, non-destructive checks for the Harness documentation corpus, plugin metadata, navigation graph, and agent skill; preserve the existing MkDocs Material deployment workflow and provide actionable CI evidence. Do not publish from this feature branch or alter deployment credentials/branch policy.

</domain>

<decisions>
## Implementation Decisions

### Source integrity
- CI must compare source Markdown page paths with graph node paths and detect dangling graph endpoints and index references where feasible.
- Empty-content nodes and isolated nodes should be reported as measurable warnings/coverage data, not treated as automatic errors or deleted.
- Checks must be deterministic and read-only; do not rewrite `docs/`, `INDEX.md`, or `graph.json` during validation.

### CI/CD and GitOps
- Reuse repository GitHub Actions and existing Python runtime conventions where practical; avoid adding dependencies for simple consistency checks.
- Preserve `.github/workflows/deploy-mkdocs.yml` behavior: deploy existing docs using MkDocs Material on pushes to `main`.
- Do not trigger or claim deployment from this working branch; keep branch protections and secrets unchanged.

### Verification output
- CI should fail on structural inconsistencies (missing source nodes or broken references) with the specific path/reason, and report known coverage limitations separately.
- Local and CI checks should use the same command where practical so failures are reproducible.

### Claude's Discretion
- Exact script location and workflow step organization, provided no dependency or deployment policy is silently introduced.
- Whether checks run on pull requests, pushes, or both, while retaining existing deploy triggers.

</decisions>

<specifics>
## Specific Ideas

- Cover all documentation pages rather than a sampled subset.
- Validate the generated skill's paths/metadata and that its retrieval guide identifies `docs/`, `INDEX.md`, and `graph.json`.
- Keep the MkDocs publish workflow independent from validation failures unrelated to documentation build correctness where possible, but require validation before merging.

</specifics>

<canonical_refs>
## Canonical References

- `.planning/PROJECT.md` — source fidelity and runtime constraints.
- `.planning/REQUIREMENTS.md` — GOV-02 and GOV-03.
- `.planning/reference/AST.md` — governance constraints; C8 delivery and fitness gates.
- `.planning/rules/AST-GOVERNANCE.md` — CI fitness function and write-authority principles.
- `graph.json` — expected nodes/edges schema.
- `INDEX.md` — hierarchical navigation.
- `.github/workflows/deploy-mkdocs.yml` — current GitHub Pages deployment trigger and build commands.
- `.agents/skills/harness-docs-kb/` — plugin metadata and retrieval guide.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `.github/workflows/deploy-mkdocs.yml` already builds/publishes MkDocs Material with Python 3.12 on pushes to `main`.
- Existing `graph.json` includes summary counts, nodes with degrees/paths/text lengths, and source/target edges.
- `docs/` holds the Markdown tree; repository `.gitignore` excludes generated `site/` output.

### Established Patterns
- Current workflow declares Python setup and dependency installation in GitHub Actions; follow that style unless a minimal dependency-free script fits better.
- Preserve current deployment workflow trigger and artifact behavior; add a separate validation job/workflow rather than broadening deployment scope.

### Integration Points
- GitHub Actions under `.github/workflows/`.
- Local integrity checker and tests (if required) must run with Python 3.11+ standard library unless repo evidence justifies an existing dependency.

</code_context>

<deferred>
## Deferred Ideas

- Automatic graph/index regeneration and content rewriting.
- Publishing the plugin from `main` or packaging the full docs corpus as a release artifact.
- Security/authorship policy changes, branch protection changes, deployment token changes, or cross-repository sync.

</deferred>

---

*Phase: 03-gitops-cicd-release-validation*
*Context gathered: 2026-12-08*
