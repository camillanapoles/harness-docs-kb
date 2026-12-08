# Workspace tool installation and verification

This file records the project-local setup required for a new session in this repository. Root `AGENTS.md` is the operational rule source; this is the audit trail and recovery procedure.

## GSD Core

- Installed local Claude Code assets: `.claude/` (recorded version: `1.24.0`).
- Installer used: `npx -y @opengsd/gsd-core@latest --claude --local`.
- Verify version and package identity:

```bash
cat .claude/gsd-core/VERSION
node .claude/gsd-core/bin/gsd-tools.cjs runtime-identity --raw
node .claude/gsd-core/bin/gsd-tools.cjs query init.new-project --auto
```

Expected identity: `@opengsd/gsd-core`; expected agent runtime `claude` when checking this local installation. The GSD package declares Node >=24.0.0; use a supported runtime. If the system default is older, this invocation was verified: `npx -y --package=node@24 node .claude/gsd-core/bin/gsd-tools.cjs <command>`.

## Ponytail

- Official Skills CLI install used: `npx -y skills add DietrichGebert/ponytail --skill '*' --agent claude-code --copy --yes --json` (all six official skills).
- Primary soft-skill: `.claude/skills/ponytail/SKILL.md`.
- Portable project soft-skill/rules: `.agents/skills/ponytail/SKILL.md` and root `AGENTS.md`; auxiliary review/audit/debt/gain/help skills are installed under `.claude/skills/`.
- Verify with `npx -y skills list --json`; compare the main portable and Claude skill files with `cmp`.
- The Claude marketplace lifecycle hooks are distinct from the Skills CLI package. Arena Agent Mode does not expose `/plugin marketplace` management; this installation verifies all official skills, but does not assert the Claude lifecycle hooks are running.

## Runtime boundary

The workspace contains local GSD assets and portable skill instructions. A host must actually support the GSD slash commands/agent tools for `/gsd-plan-phase`, plan-checker subagents, and `/gsd-autonomous` to execute. File presence and CLI validation do not prove those workflows ran. Record a blocker rather than simulate or falsely claim an autonomous run.
