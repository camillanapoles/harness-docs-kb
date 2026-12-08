# AST governance rules

This project uses `.planning/reference/AST.md` (the user-provided Architecture & Categorization annex) as the normative orchestration model. It is not merely background reading.

## Invariants (must not be weakened)

1. **Physical isolation:** execution is isolated through the prescribed LayerFS mount boundary.
2. **Context isolation:** production receives only `contract_spec` plus the SDK.
3. **Write monopoly:** only DEV writes to `FOUNDATION_CORE`.
4. **Documentation determinism:** `doc = render(template[TIPO], objeto[ID])`.

## Category/dependency constraints

Use C0–C9 as detailed in `.planning/reference/AST.md`. C0 governs all; C7 → C1 → C2 → C3 → C4 → C5; C6 is transversal but its write path is limited to C2/C3 through DEV; C8 validates C2–C5; C9 reads C2–C5. Prohibit C5→C3/C4 direct access, C4→C5, C9→C5, and any C*→C1 except through `sandboxed()`.

## Write authority

- DEV: `foundation/`, `backend/`, `migrations/`, `contracts/`.
- Planner/Coder/QA/Doc/Ops: `src/app/`, `src/bff/`, `docs/generated/`.
- GUARDIAN/INSPECTOR: read-only.
- Enforce with runtime wrappers and CI fitness checks before any implementation is considered complete.

## Gaps and decisions

Keep D1–D14 visible and explicitly unresolved until a spec or user decision closes them. In particular, do not infer the TemplateFactory or Result interfaces, registry semantics, outbox/cache strategy, render-on-demand truth, flow state machine, contract SemVer, idempotency, timeout, measurable gates, or auth/tenancy scope.

## Change control

Any proposal that crosses a category boundary, changes a write owner, or alters an invariant requires a documented rationale and an explicit decision before execution. Plans list the affected category, dependency edges, write paths, and verification gate.
