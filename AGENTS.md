# Workspace operating rules

## Required workflow tools

- This workspace carries **GSD Core 1.24.0** under `.claude/` and **Ponytail** under `.agents/skills/ponytail/SKILL.md` and `.claude/skills/ponytail/SKILL.md`. Keep them available in each workspace/session; when absent, install and verify them before project work.
- GSD governs project context, specs, phases, plans, verification, GitOps/CI, and continuity. Follow `.planning/` as the durable source of truth. For a Claude Code runtime, use the installed `/gsd-*` commands; the local command source is `.claude/commands/`.
- Ponytail is the default coding soft-skill: prefer the smallest complete solution, avoid unrequested scope, preserve validation/security, and state what was not checked and any material risk.
- Interoperability: GSD sets *what, why, sequence, gates, and evidence*; Ponytail constrains *how much implementation* to write. Ponytail never skips a GSD gate or user requirement. GSD plans must include the tests and verification needed for the minimal solution.
- `.planning/config.json` injects Ponytail and Harness Docs KB skills into GSD planner, executor, checker, verifier, research, and documentation agents; verify with `gsd-tools query agent-skills <agent-type>`.
- Select additional GSD modules only when a validated requirement needs them; follow `.planning/reference/GSD-MODULE-STRATEGY.md`. GSD Core remains the sole lifecycle/continuity authority unless a separately reviewed migration explicitly changes it.
- Before an autonomous run, review and validate requirements, roadmap, and executable phase plans. Do not start implementation phases before the plan review gate is satisfied.
- Do not claim that a slash command or plugin runtime action was executed unless the runtime actually exposed and ran it. If the user explicitly authorizes continuation without GSD subagents, use the installed GSD workflows/templates and CLI as a **manual, serial fallback**; record each plan review/execution/verification as manual, keep all remaining gates visible, and never label it as GSD subagent review or `/gsd-autonomous`.

## Project governance: AST

`.planning/reference/AST.md` is the architecture/orchestration instruction and memory for this project, sourced from the user's `KNOWLEDGE-AST.md` annex. Preserve its invariants, category boundaries, dependency direction, write permissions, and D1–D14 open decisions in every relevant spec and plan. Do not silently resolve unspecified policy decisions.

## Knowledge corpus

`docs/` is the primary Harness documentation knowledge source; `INDEX.md` and `graph.json` are its navigation/link metadata. Cite and read the relevant corpus pages before giving repository-specific Harness guidance. See `.agents/skills/harness-docs-kb/SKILL.md` for the retrieval workflow. Do not treat a missing/empty body as evidence that a topic has no documentation; follow graph links and record coverage gaps.

## Continuity

At session start, read `.planning/STATE.md`, `.planning/PROJECT.md`, and the current roadmap/phase artifacts. At each phase boundary, update state, roadmap progress, decisions, blockers, and resume instructions. Record verifiable outcomes, not assumptions.
