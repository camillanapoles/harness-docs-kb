# GSD Graph evaluation — manual fallback outcome

**Status:** Inconclusive; full-corpus build timed out before producing a graph. GSD Graph is not adopted. The existing `docs/`, `INDEX.md`, and root `graph.json` remain authoritative.

## Provenance and conditions

- **Execution mode:** User-authorized manual serial Phase 2 fallback after the manual plan review at `.planning/continuity/manual-review-phase-02-plans.md`. This was not a GSD subagent review, GSD executor run, or `/gsd-autonomous` execution.
- **Exact package version:** `@opengsd/gsd-graph@0.4.0`, MIT, Node `>=22.0.0` (npm registry rechecked 2026-12-08).
- **Store:** `/tmp/harness-kb-graph-eval.nccs9Q` (temporary; removed after confirming it contained only a stale `.build.lock` and no `graph.v1.json`).
- **Command:** `npx -y -p @opengsd/gsd-graph@0.4.0 gsd-graph --dir /tmp/harness-kb-graph-eval.nccs9Q build --corpus "$PWD/docs" --full`.
- **Mode:** Full corpus, local deterministic build. No `enable`, sync, hooks, MCP installation, LLM, semantic mode, or embeddings were invoked.

## Result

- The build command produced no graph or progress output and exceeded the 1,800-second tool timeout. The child Node build process continued after the shell timeout; it was explicitly terminated. Before cleanup, `gsd-graph status` reported `exists:false`, `build_in_progress:true`, and `graph.v1.json missing`.
- Post-termination inspection found no active build process and only a 119-byte `.build.lock`; no graph was present. The verified incomplete temporary store was removed. No project-local `.gsd-graph` was created.
- Nodes/triples/sources: **not produced**. Query classes attempted: **0**. Successful queries: **0**. Abstentions: **0**. Citation paths/line spans: **not available or validated**. Latency: **greater than 1,800 seconds without completion**.
- Therefore typed-edge coverage, source-citation quality, retrieval improvement, and citation correctness remain **untested**, not failed/passed.

## Recommendation

**Defer adoption.** This release did not build the full 8,061-page corpus within the 30-minute execution window, so there is no graph evidence to justify adding a second retrieval system. Keep the repository's existing index/graph as the sole graph authority and continue the planned skill work without making GSD Graph a dependency. Do not retry this full build or substitute a sample corpus/unpinned version without a new, reviewed plan decision.
