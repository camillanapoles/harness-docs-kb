---
title: "harness-skills"
path: /harness-ai/use-harness-ai/govern-ai-output/harness-skills.md
depth: 3
in_degree: 6
out_degree: 5
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- that skills use to establish scope and verify dependencies.
- and invoke them by their fully qualified names.
- for a task.
- in the full catalog.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you invoke a skill from this catalog, ensure you have the following:
- **AI coding assistant**: Claude Code, Cursor, GitHub Copilot, OpenAI Codex, or Windsurf, configured to load skill instructions. Go to to configure skill loading.
- **Harness MCP Server**: A configured [MCP server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md) for tool execution.
- **Harness API key**: An [API key](../../../harness-ai/use-harness-platform/automation/api/add-and-manage-api-keys.md) to authenticate with the Harness platform.
* * *

### Operating modelDirect link to heading(operating-model)

The best Harness skills follow the same flow of control even when they target different resource types. This consistency keeps skill behavior predictable regardless of the resource you are working with.
1. **Establish scope first**: Confirm account, org, and project context before listing, creating, updating, or deleting resources.
2. **Verify dependencies before generating dependents**: Confirm that every connector, secret, environment, infrastructure definition, and template exists before a generated resource references it.
3. **Discover schema before writing payloads**: Use `harness_describe` and API validation feedback instead of guessing field names or payload shape.
* * *

### Install skills as pluginsDirect link to heading(install-skills-as-plugins)

Skills ship as nine Claude Code plugins, each covering one platform area. Install only the plugins you need:

On older Claude Code versions, add the marketplace first, then install:

After installing, invoke a skill by its fully qualified name, which is the plugin name and the skill name separated by a colon, such as `/harness-fme:create-feature-flag`. To update your installed plugins, run `/plugin marketplace update harness-skills`.

Plugin installs do not load the repository level rules in `AGENTS.md`, which cover scope establishment, dependency checks, and schema validation. FME skills load their shared rules from `references/fme/`, and the remaining skills rely on their own instructions. To pick up the repository level rules, work from a clone of the repository instead. Go to to configure skill loading from a repository clone.
* * *

### Workflow modesDirect link to heading(workflow-modes)

Skills are grouped into four workflow modes based on the type of task you are performing. Use this table to identify which skills apply to your current task.

Workflow mode

Representative skills

When to use

**Create and scaffold**

`create-pipeline`, `create-service`, `create-connector`, `create-template`, `create-feature-flag`

Define or generate new Harness resources and their YAML or MCP payloads.

**Run and debug**

`run-pipeline`, `debug-pipeline`, `migrate-pipeline`, `manage-delegates`, `update-flag-targeting`

Execute, diagnose, or repair behavior for resources that already exist.

**Govern and secure**

`manage-roles`, `manage-users`, `create-policy`, `security-report`, `audit-report`, `exempt-vuln`

Handle RBAC, policy, compliance, or security workflows.

**Analyze and report**

`dora-metrics`, `analyze-costs`, `scorecard-review`, `template-usage`, `review-experiment-results`

Generate structured reports, recommendations, or adoption analysis.
* * *

### Available skillsDirect link to heading(available-skills)

The skills repository groups 71 skills into nine plugins, based on the platform area each one covers. Each section below lists the plugin name, its install command, and every skill it provides.

#### Harness Pipelines & ExecutionDirect link to heading(harness-pipelines)

Create v0 and v1 pipelines, triggers, templates and freeze windows, then run, debug and migrate them. The `harness-pipelines` plugin provides 8 skills from the `skills/pipelines/` folder.

Install the plugin in Claude Code:

Skill

Invoke in Claude Code

Description

[`create-pipeline`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/create-pipeline/SKILL.md)

`/harness-pipelines:create-pipeline`

Generate v0 pipeline YAML \(CI, CD, combined, approvals\).

[`create-pipeline-v1`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/create-pipeline-v1/SKILL.md)

`/harness-pipelines:create-pipeline-v1`

Generate v1 simplified pipeline YAML.

[`create-template`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/create-template/SKILL.md)

`/harness-pipelines:create-template`

Create reusable step, stage, pipeline, and step group templates.

[`create-trigger`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/create-trigger/SKILL.md)

`/harness-pipelines:create-trigger`

Create webhook, scheduled, and artifact triggers.

[`debug-pipeline`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/debug-pipeline/SKILL.md)

`/harness-pipelines:debug-pipeline`

Diagnose pipeline execution failures.

[`manage-freeze-windows`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/manage-freeze-windows/SKILL.md)

`/harness-pipelines:manage-freeze-windows`

Create, toggle, and manage deployment freeze windows and the project-level global freeze.

[`migrate-pipeline`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/migrate-pipeline/SKILL.md)

`/harness-pipelines:migrate-pipeline`

Convert v0 pipelines to v1 format.

[`run-pipeline`](https://github.com/harness/harness-skills/blob/main/skills/pipelines/run-pipeline/SKILL.md)

`/harness-pipelines:run-pipeline`

Execute and monitor pipeline runs.

#### Harness Infrastructure & ResourcesDirect link to heading(harness-infrastructure)

Define services, environments, infrastructure, connectors and secrets for Harness deployments. The `harness-infrastructure` plugin provides 5 skills from the `skills/infrastructure/` folder.

[`create-connector`](https://github.com/harness/harness-skills/blob/main/skills/infrastructure/create-connector/SKILL.md)

`/harness-infrastructure:create-connector`

Create connectors \(GitHub, AWS, GCP, Azure, Docker, K8s\).

[`create-environment`](https://github.com/harness/harness-skills/blob/main/skills/infrastructure/create-environment/SKILL.md)

`/harness-infrastructure:create-environment`

Create environments \(PreProduction, Production\) with overrides.

[`create-infrastructure`](https://github.com/harness/harness-skills/blob/main/skills/infrastructure/create-infrastructure/SKILL.md)

`/harness-infrastructure:create-infrastructure`

Define infrastructure \(K8s, ECS, Serverless\).

[`create-secret`](https://github.com/harness/harness-skills/blob/main/skills/infrastructure/create-secret/SKILL.md)

`/harness-infrastructure:create-secret`

Manage secrets \(SecretText, SecretFile, SSHKey, WinRM\).

[`create-service`](https://github.com/harness/harness-skills/blob/main/skills/infrastructure/create-service/SKILL.md)

`/harness-infrastructure:create-service`

Define services \(Kubernetes, Helm, ECS\) with artifact sources.

#### Harness Access Control & UsersDirect link to heading(harness-access-control)

Manage users, user groups, service accounts, roles, resource groups and RBAC assignments. The `harness-access-control` plugin provides 2 skills from the `skills/access-control/` folder.

[`manage-roles`](https://github.com/harness/harness-skills/blob/main/skills/access-control/manage-roles/SKILL.md)

`/harness-access-control:manage-roles`

RBAC roles, assignments, permissions, and resource groups.

[`manage-users`](https://github.com/harness/harness-skills/blob/main/skills/access-control/manage-users/SKILL.md)

`/harness-access-control:manage-users`

Manage users, user groups, and service accounts.

#### Harness Feature Management & Experimentation \(FME\)Direct link to heading(harness-fme)

Discover, create, target, roll out, clean up and experiment with Harness FME feature flags, segments and metrics. The `harness-fme` plugin provides 16 skills from the `skills/fme/` folder.

[`choose-metric`](https://github.com/harness/harness-skills/blob/main/skills/fme/choose-metric/SKILL.md)

`/harness-fme:choose-metric`

Recommend primary/guardrail metrics for an experiment or rollout, judged against a good-metric checklist.

[`cleanup-feature-flags`](https://github.com/harness/harness-skills/blob/main/skills/fme/cleanup-feature-flags/SKILL.md)

`/harness-fme:cleanup-feature-flags`

Remove a launched FME flag from code and open a PR; archive is handed to manage-flag-lifecycle.

[`create-experiment`](https://github.com/harness/harness-skills/blob/main/skills/fme/create-experiment/SKILL.md)

`/harness-fme:create-experiment`

Creation-only entry point to the manage-experiments workflow.

[`create-feature-flag`](https://github.com/harness/harness-skills/blob/main/skills/fme/create-feature-flag/SKILL.md)

`/harness-fme:create-feature-flag`

Create an FME flag that follows project conventions, with safe-default definitions.

[`create-metric`](https://github.com/harness/harness-skills/blob/main/skills/fme/create-metric/SKILL.md)

`/harness-fme:create-metric`

Design and create an FME metric, with intent-to-config guidance, traffic type, events, cap, and owners.

[`discover-feature-flags`](https://github.com/harness/harness-skills/blob/main/skills/fme/discover-feature-flags/SKILL.md)

`/harness-fme:discover-feature-flags`

Inventory, targeting-pattern search, promotion-aware rollout report, and stale-flag audit \(read-only\).

[`explain-flag`](https://github.com/harness/harness-skills/blob/main/skills/fme/explain-flag/SKILL.md)

`/harness-fme:explain-flag`

Explain one flag's purpose, treatments, and per-environment targeting, flagging inconsistencies \(read-only\).

[`feature-flag-onboarding`](https://github.com/harness/harness-skills/blob/main/skills/fme/feature-flag-onboarding/SKILL.md)

`/harness-fme:feature-flag-onboarding`

Set up and verify a first feature flag in an existing project; resume partial onboarding.

[`fme-pipeline`](https://github.com/harness/harness-skills/blob/main/skills/fme/fme-pipeline/SKILL.md)

`/harness-fme:fme-pipeline`

Generate FME pipelines for rollout scenarios, gates, and flag lifecycle.

[`instrument-feature-flag`](https://github.com/harness/harness-skills/blob/main/skills/fme/instrument-feature-flag/SKILL.md)

`/harness-fme:instrument-feature-flag`

Gate application code through an extensible flag abstraction, after stack detection and clarification.

[`instrument-metric`](https://github.com/harness/harness-skills/blob/main/skills/fme/instrument-metric/SKILL.md)

`/harness-fme:instrument-metric`

Wire up a track\(\) call for a metric's event, placed at the real outcome, and verify it arrives.

[`manage-experiments`](https://github.com/harness/harness-skills/blob/main/skills/fme/manage-experiments/SKILL.md)

`/harness-fme:manage-experiments`

Feature-flag experiment design/lifecycle; delegates metrics and states CLI update limitations.

[`manage-flag-lifecycle`](https://github.com/harness/harness-skills/blob/main/skills/fme/manage-flag-lifecycle/SKILL.md)

`/harness-fme:manage-flag-lifecycle`

Flag metadata, archive readiness, archive/unarchive, and delete.

[`manage-segments`](https://github.com/harness/harness-skills/blob/main/skills/fme/manage-segments/SKILL.md)

`/harness-fme:manage-segments`

Segment metadata, STANDARD membership, and RULE\_BASED editor workflows with mandatory pre-write reference checks.

[`review-experiment-results`](https://github.com/harness/harness-skills/blob/main/skills/fme/review-experiment-results/SKILL.md)

`/harness-fme:review-experiment-results`

Explain experiment results, including winner, significance, guardrail impact, and data-quality caveats.

[`update-flag-targeting`](https://github.com/harness/harness-skills/blob/main/skills/fme/update-flag-targeting/SKILL.md)

`/harness-fme:update-flag-targeting`

Ramp, rules, individual targets, allocation, treatments, kill/restore, env-to-env copy, and initializing definitions.

#### Harness Database DevOpsDirect link to heading(harness-database)

Generate, review and run Liquibase changesets with Harness Database DevOps. The `harness-database` plugin provides 1 skills from the `skills/database/` folder.

[`dbops-changeset`](https://github.com/harness/harness-skills/blob/main/skills/database/dbops-changeset/SKILL.md)

`/harness-database:dbops-changeset`

Generate, refine, review, and execute Liquibase changesets with Harness DBOPS.

#### Harness Platform OperationsDirect link to heading(harness-platform)

Operate delegates, IaCM workspaces, cloud development environments, artifact registries, SBOMs, supply chain and pull requests. The `harness-platform` plugin provides 8 skills from the `skills/platform/` folder.

[`create-sbom`](https://github.com/harness/harness-skills/blob/main/skills/platform/create-sbom/SKILL.md)

`/harness-platform:create-sbom`

Add SBOM Orchestration \(generation/attestation\) to existing pipelines.

[`enforce-sbom`](https://github.com/harness/harness-skills/blob/main/skills/platform/enforce-sbom/SKILL.md)

`/harness-platform:enforce-sbom`

Add SBOM Policy Enforcement \(verify attestation \+ OPA policy sets\).

[`manage-artifacts`](https://github.com/harness/harness-skills/blob/main/skills/platform/manage-artifacts/SKILL.md)

`/harness-platform:manage-artifacts`

Artifact registry setup, security scanning, and cross-region replication.

[`manage-cde`](https://github.com/harness/harness-skills/blob/main/skills/platform/manage-cde/SKILL.md)

`/harness-platform:manage-cde`

Cloud development environments, workspace templates, and auto-hibernation.

[`manage-delegates`](https://github.com/harness/harness-skills/blob/main/skills/platform/manage-delegates/SKILL.md)

`/harness-platform:manage-delegates`

Monitor delegate health and manage registration tokens.

[`manage-iacm`](https://github.com/harness/harness-skills/blob/main/skills/platform/manage-iacm/SKILL.md)

`/harness-platform:manage-iacm`

Terraform workspaces, drift detection, cost estimation, and approval workflows.

[`manage-pull-requests`](https://github.com/harness/harness-skills/blob/main/skills/platform/manage-pull-requests/SKILL.md)

`/harness-platform:manage-pull-requests`

List, create, update, merge, review, and comment on Harness Code pull requests.

[`manage-supply-chain`](https://github.com/harness/harness-skills/blob/main/skills/platform/manage-supply-chain/SKILL.md)

`/harness-platform:manage-supply-chain`

SBOM generation, artifact signing, and supply chain policy enforcement.

#### Harness Security Testing & Supply ChainDirect link to heading(harness-security)

Add STO code, secret, container and DAST scans, SLSA provenance and artifact signing, and manage exemptions and PR attestation. The `harness-security` plugin provides 11 skills from the `skills/security/` folder.

[`approve-exempt`](https://github.com/harness/harness-skills/blob/main/skills/security/approve-exempt/SKILL.md)

`/harness-security:approve-exempt`

Approve pending STO exemptions at current scope or elevate to Project, Org, or Account.

[`configure-agent-pr-attestation`](https://github.com/harness/harness-skills/blob/main/skills/security/configure-agent-pr-attestation/SKILL.md)

`/harness-security:configure-agent-pr-attestation`

Install and configure the Claude Code PR attestation hook for signed in-toto attestations to the Harness Evidence Vault.

[`configure-container-scan`](https://github.com/harness/harness-skills/blob/main/skills/security/configure-container-scan/SKILL.md)

`/harness-security:configure-container-scan`

Add container image scanning to pipelines using Harness STO scanners \(Trivy, Grype, Snyk, and more\).

[`configure-dast-scan`](https://github.com/harness/harness-skills/blob/main/skills/security/configure-dast-scan/SKILL.md)

`/harness-security:configure-dast-scan`

Add DAST scanning to pipelines for runtime application security testing \(Traceable, Burp Suite, ZAP, Nikto, Nmap\).

[`configure-repo-scan`](https://github.com/harness/harness-skills/blob/main/skills/security/configure-repo-scan/SKILL.md)

`/harness-security:configure-repo-scan`

Configure code scanning in pipelines with STO security scanners.

[`configure-secret-scan`](https://github.com/harness/harness-skills/blob/main/skills/security/configure-secret-scan/SKILL.md)

`/harness-security:configure-secret-scan`

Add secret detection scanning to pipelines to find exposed credentials and API keys \(Gitleaks, Semgrep, Snyk, and more\).

[`enforce-slsa`](https://github.com/harness/harness-skills/blob/main/skills/security/enforce-slsa/SKILL.md)

`/harness-security:enforce-slsa`

Add SLSA Verification \(verify attestation \+ OPA policy sets on provenance\) to pipelines.

[`exempt-vuln`](https://github.com/harness/harness-skills/blob/main/skills/security/exempt-vuln/SKILL.md)

`/harness-security:exempt-vuln`

Create STO vulnerability exemptions \(waivers\) scoped to Project, Pipeline, or Target.

[`generate-slsa`](https://github.com/harness/harness-skills/blob/main/skills/security/generate-slsa/SKILL.md)

`/harness-security:generate-slsa`

Add SLSA Generation \(provenance \+ optional Cosign attestation\) to existing pipelines.

[`sign-artifact`](https://github.com/harness/harness-skills/blob/main/skills/security/sign-artifact/SKILL.md)

`/harness-security:sign-artifact`

Add Artifact Signing \(Cosign sign \+ optional .sig upload\) to existing pipelines \(SSCA\).

[`verify-sign`](https://github.com/harness/harness-skills/blob/main/skills/security/verify-sign/SKILL.md)

`/harness-security:verify-sign`

Add Artifact Verification \(verify Cosign signature\) to existing pipelines \(SSCA\).

#### Harness Observability & GovernanceDirect link to heading(harness-observability-governance)

Costs, DORA, SLOs, chaos, scorecards, audits, OPA policies, IDP, SEI analytics and deployment risk insights. The `harness-observability-governance` plugin provides 18 skills from the `skills/observability-governance/` folder.

[`ai-operations`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/ai-operations/SKILL.md)

`/harness-observability-governance:ai-operations`

Predictive failure analysis and intelligent alert correlation \(AIDA\).

[`analyze-costs`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/analyze-costs/SKILL.md)

`/harness-observability-governance:analyze-costs`

Cloud cost analysis, recommendations, and anomaly detection.

[`audit-report`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/audit-report/SKILL.md)

`/harness-observability-governance:audit-report`

Audit trails and compliance evidence \(SOC2, GDPR, HIPAA\).

[`chaos-dr-test`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/chaos-dr-test/SKILL.md)

`/harness-observability-governance:chaos-dr-test`

Create and edit DR Test pipelines with chaos steps.

[`chaos-experiment`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/chaos-experiment/SKILL.md)

`/harness-observability-governance:chaos-experiment`

Create, edit, and reference chaos experiments \(faults, probes, actions\).

[`create-policy`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/create-policy/SKILL.md)

`/harness-observability-governance:create-policy`

Create OPA governance policies for supply chain security.

[`deployment-readiness`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/deployment-readiness/SKILL.md)

`/harness-observability-governance:deployment-readiness`

Pre-deployment readiness checks, environment drift, and canary decisions.

[`dora-metrics`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/dora-metrics/SKILL.md)

`/harness-observability-governance:dora-metrics`

DORA metrics and engineering performance reports.

[`gitops-status`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/gitops-status/SKILL.md)

`/harness-observability-governance:gitops-status`

GitOps application health, sync status, and pod logs.

[`incident-response`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/incident-response/SKILL.md)

`/harness-observability-governance:incident-response`

Deployment-incident correlation, blast radius analysis, and postmortems.

[`manage-idp`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/manage-idp/SKILL.md)

`/harness-observability-governance:manage-idp`

Service catalog, self-service workflows, documentation, and developer onboarding \(IDP\).

[`manage-slos`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/manage-slos/SKILL.md)

`/harness-observability-governance:manage-slos`

SLO definition, error budgets, incident detection, and operational runbooks.

[`optimize-pipeline`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/optimize-pipeline/SKILL.md)

`/harness-observability-governance:optimize-pipeline`

Pipeline speed optimization, parallel testing, caching, and monorepo builds.

[`pr-analysis`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/pr-analysis/SKILL.md)

`/harness-observability-governance:pr-analysis`

PR pipeline impact, security review, and PR-to-production tracking.

[`scorecard-review`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/scorecard-review/SKILL.md)

`/harness-observability-governance:scorecard-review`

IDP scorecards and service maturity review.

[`security-report`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/security-report/SKILL.md)

`/harness-observability-governance:security-report`

Security vulnerabilities, SBOMs, and compliance reports.

[`sei-analytics`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/sei-analytics/SKILL.md)

`/harness-observability-governance:sei-analytics`

Sprint analytics, investment allocation, capacity forecasting, and release readiness.

[`template-usage`](https://github.com/harness/harness-skills/blob/main/skills/observability-governance/template-usage/SKILL.md)

`/harness-observability-governance:template-usage`

Template dependency tracking, impact analysis, and adoption.

#### Harness AI AgentsDirect link to heading(harness-agents)

Create Harness AI agents and agent templates for agentic pipeline workflows. The `harness-agents` plugin provides 2 skills from the `skills/agents/` folder.

[`create-agent`](https://github.com/harness/harness-skills/blob/main/skills/agents/create-agent/SKILL.md)

`/harness-agents:create-agent`

Create and update Harness AI agent instances for agentic pipeline workflows.

[`create-agent-template`](https://github.com/harness/harness-skills/blob/main/skills/agents/create-agent-template/SKILL.md)

`/harness-agents:create-agent-template`

Generate AI agent templates \(metadata.json, pipeline.yaml, wiki.MD\).
* * *

### Related articlesDirect link to heading(related-articles)

For more depth on Harness Skills, see the following topics:
- [Harness Skills overview](../../../harness-ai/use-harness-ai/govern-ai-output.md): Prerequisites and editor setup.
- [Workflows and reference](../../../harness-ai/use-harness-ai/govern-ai-output/workflow-and-references.md): Chain skills into end-to-end workflows and review the skill file structure.

| [Previous Govern AI Output](../../../harness-ai/use-harness-ai/govern-ai-output.md) | [Next Rules](../../../harness-ai/use-harness-ai/govern-ai-output/harness-ai-rules.md) |

Last updated 1 month ago

Was this helpful?
```bash
/plugin install harness-fme --marketplace harness/harness-skills
```
```perl
/plugin marketplace add harness/harness-skills
/plugin install harness-fme@harness-skills
```
```bash
/plugin install harness-pipelines --marketplace harness/harness-skills
```
```bash
/plugin install harness-infrastructure --marketplace harness/harness-skills
```
```bash
/plugin install harness-access-control --marketplace harness/harness-skills
```
```bash
/plugin install harness-database --marketplace harness/harness-skills
```
```bash
/plugin install harness-platform --marketplace harness/harness-skills
```
```bash
/plugin install harness-security --marketplace harness/harness-skills
```
```bash
/plugin install harness-observability-governance --marketplace harness/harness-skills
```
```bash
/plugin install harness-agents --marketplace harness/harness-skills
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Skills follow a shared operating model irrespective of the resource type they target, and group into workflow modes so you can quickly find the right skill for a task. This topic describes every available skill, grouped by the plugin that provides it.