# GSD module selection and operating strategy

**Status:** Planning input, not an installation authorization. Review with the GSD phase plan before activating any additional module.

## Selection rule

Use the smallest GSD surface that directly supports a validated project requirement. GSD Core remains the lifecycle, spec, planning, execution, verification, GitOps, and continuity authority. Companion products are opt-in capabilities; do not install several overlapping orchestrators by default. Before enabling a module, record the use case, version, input/output, persistence, network behavior, permissions/hooks, validation, and rollback in the relevant GSD plan. Read `STATE.md` and `continue-here.md` at session start; update state and resume instructions at each phase boundary.

## Relevant tools and current decision

| Module | Fit for this project | Decision |
|---|---|---|
| `@opengsd/gsd-core` | Required project lifecycle and spec-driven workflow | Keep as the controlling framework; do not let a companion bypass its gates. |
| `@opengsd/gsd-graph` | Potential grounded multi-hop relationship graph over local Markdown, with citation-bearing answers | **Evaluated 2026-12-08; defer adoption.** Pinned 0.4.0 full-corpus build exceeded 30 minutes without producing a graph; see `.planning/phases/02-knowledge-plugin/02-01-GSD-GRAPH-EVALUATION.md`. Keep `docs/`, `INDEX.md`, and existing `graph.json` authoritative. Do not retry or adopt without a new reviewed decision and evidence.
| GSD Core `/gsd-graphify` | Optional planning/codebase graph in `.planning/graphs/` | Not a replacement for the docs corpus graph. Use only if a planning task benefits from it and its project-local config/persistence are explicitly planned. |
| `@opengsd/gsd-pi` | Separate standalone agent harness | Do not migrate from GSD Core for this project; no demonstrated need to replace the current host. Reconsider only in a dedicated migration plan. |
| `@opengsd/gsd-loop` | Human-gated GitHub issue/PR queue automation | Not needed for the current local knowledge-plugin work; no queue automation requested. |
| `@opengsd/gsd-browser` | Browser automation and MCP | Not needed for documentation corpus retrieval or current MkDocs validation; reconsider if UI/browser acceptance becomes a requirement. |
| `@opengsd/gsd-path` | Alternative gated project pipeline with its own state/worktree model | Do not run alongside GSD Core; it would duplicate lifecycle and continuity authority. |
| `gsd-workbench` | Desktop orchestration surface | No current action: user-supplied roadmap calls it coming soon and the workspace is already in Arena. |

## GSD Graph evidence and caveats

At the 2026-12-08 registry check, npm reported `@opengsd/gsd-graph` version `0.4.0`, MIT license, Node `>=22`, and binaries `gsd-graph`/`gsd-graph-mcp`. The checked package README describes `.gsd-graph/graph.v1.json` as the authoritative local store and deterministic, offline extraction by default. It describes an **optional embedding sidecar** and optional LLM extraction; free prose alone may not produce typed multi-hop relationships without those opt-ins. Its docs mention SQLite/Neo4j as later backends, not as the current authoritative store. This differs from the user-provided strategic summary's SQLite-vector phrasing; verify the current published release before any later deployment claim.

This project already has 8,061 source pages, 26,213 graph links, and exact page-set parity between `docs/`, graph nodes, and `INDEX.md` (checked locally). GSD Graph is therefore a candidate for relationship-level query/grounding, **not** a reason to replace the existing index or duplicate the 8,061-page corpus.

## Safe evaluation contract for Phase 2

1. Start only after the Phase 2 plan review gate is satisfied. Prefer the actual GSD workflow when its runtime exists; when it does not and the user explicitly authorizes fallback, a serial manual run after documented manual rubric review is permitted. Label it non-independent manual execution; never claim `/gsd-autonomous` ran.
2. Check the current npm release and its Node requirement; pin the exact version in the evaluation report.
3. Use deterministic local `build --corpus docs --full` with `--dir /tmp/<unique-eval-store>`; do not use `enable` in the project because it can write local config/hooks and optionally register MCP.
4. Do not use `--llm`, `--semantic`, `embeddings build`, or network endpoints during the baseline evaluation. Any such change requires separate explicit scope/security review.
5. Evaluate selected product-area and cross-link questions; inspect exact source citations, abstention on unsupported questions, typed-edge coverage, processing/runtime, and reproducibility. Never treat extracted facts as stronger than source pages.
6. Record results and a keep/reject recommendation in the phase artifacts. If keeping, propose a separate, explicit decision for local store location, ignore policy, rebuild/update, CI behavior, and plugin fallback. Do not silently make it a required dependency.
7. If the experiment is interrupted, do not assume it completed: inspect the temporary store and CLI status, then update STATE/continuity with the actual result before continuing.

## Provenance

- User's strategic note in chat: GSD v2 companion ecosystem (Pi, Graph, Loop, Browser, Path, Workbench).
- npm registry metadata: `https://registry.npmjs.org/@opengsd/gsd-graph`.
- Package source/docs: `https://github.com/open-gsd/gsd-graph` (README, `docs/QUICK-GUIDE.md`, `docs/FULL-GUIDE.md`, and `docs/DESIGN.md`).
