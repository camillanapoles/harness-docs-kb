# GSD Core + Ponytail interoperability

- **GSD Core 1.24.0** is the lifecycle and quality-gate authority: discovery, requirements, roadmap, phase discussion/specification, executable plans, execution, verification, GitOps/CI, milestone close, and continuity.
- **Ponytail 5.3.3 skill** is the implementation soft-skill: YAGNI, smallest complete diff, reuse existing patterns, avoid gratuitous abstractions/dependencies, retain security/validation/error handling, and test non-trivial changes.
- These roles are complementary. If minimizing scope conflicts with an explicit requirement or AST invariant, preserve the requirement/invariant and explain the cost. If a task is vague, GSD asks/records a decision; Ponytail does not invent scope.
- Plan verification remains mandatory; a tiny change still needs the checks GSD identified. Never use Ponytail to bypass review, traceability, security, CI, or documentation acceptance criteria.
- Persistent state lives in `.planning/`; repo/session instructions live in `AGENTS.md`; domain source knowledge remains in `docs/`, `INDEX.md`, and `graph.json`.
- For runtimes that cannot dispatch GSD commands, distinguish **installed and validated artifacts** from **workflow execution**. Do not claim `/gsd-autonomous` ran without the command runtime and its required agent dispatch.
