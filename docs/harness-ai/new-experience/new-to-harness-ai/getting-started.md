---
title: "getting-started"
path: /harness-ai/new-experience/new-to-harness-ai/getting-started.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### How Agents WorkDirect link to heading(how-agents-work)

Agents follow a consistent execution flow from trigger to pull request. Every agent adheres to this lifecycle regardless of its specific task.
1. **Trigger:** An agent is triggered from the Harness UI, API, or automatically in response to events \(e.g., CI failure, new PR\).
2. **Clone:** The agent clones the target repository using configured SCM credentials.
3. **Analyze:** AI analyzes the codebase, logs, or PR diff to understand context.
4. **Execute:** The coding agent performs the task — writing code, generating tests, or creating fixes.
5. **Review:** Changes are pushed to a new branch and a pull request is created for human review.
6. **No Auto-Merge:** All agent-generated changes require human approval before merging.

**PR-BASED WORKFLOW**

Agents follow a strict PR-based workflow. No changes are ever auto-merged - every modification goes through your team's standard review process.
* * *

### AI Model Connectors \(Bring Your Own Model\)Direct link to heading(ai-model-connectors-bring-your-own-model)

Agents use `AIModel` connectors to communicate with LLMs. You can connect SaaS providers, self-hosted endpoints, or MCP servers. Each connector respects Harness RBAC and scoping \(Account / Org / Project\) and can run on Delegates \(inside your network\) or on the Harness Platform.

Provider

SaaS

Self-Hosted

MCP Support

OpenAI

Yes

Yes \(custom endpoint\)

Anthropic

Gemini

Each connector requires a token \(stored as a Harness secret\) and an optional endpoint for self-hosted or gateway URLs.

#### Connector ScopingDirect link to heading(connector-scoping)

`AIModel` connectors follow the same scoping rules as all Harness connectors. Define them at Account, Org, or Project level depending on your team's access needs. Once created, a connector can be passed as an `llm` input to any agent.
* * *

### System Agents vs Custom AgentsDirect link to heading(system-agents-vs-custom-agents)

Agents come in two flavors: System Agents shipped by Harness and Custom Agents built by your team. Both are implemented as pipeline templates and governed by the same RBAC and policy controls.

Aspect

System Agents

Custom Agents

Source

Shipped and maintained by Harness

Built by your team

Editable

No \(fork to customize\)

Delivery

Auto-loaded as pipeline templates

Created via agent steps \+ standard steps

Versioning

Managed by Harness releases

Versioned via GitX

Scope

Account / Org / Project

Customization

Fork, then modify prompts, containers, steps

Full control over all components

#### Forking System AgentsDirect link to heading(forking-system-agents)

You can fork any System Agent to create a Custom Agent that you fully control. This lets you adjust prompts, target languages, containers, and approval flows while starting from a proven template. Forked agents can be stored in Git using GitX and versioned like any other pipeline template.
* * *

### Template ArchitectureDirect link to heading(template-architecture)

Each agent template is a directory under `templates/` containing the files that define the agent's identity, pipeline logic, and documentation.

File

Required

Purpose

`metadata.json`

Name, description, semantic version

`pipeline.yaml`

Harness CI pipeline v1 YAML defining stages, steps, containers, and inputs

`wiki.MD`

Optional

User-facing documentation with overview, capabilities, and troubleshooting

`logo.svg`

Visual icon displayed in the Harness UI
* * *

### Agent CatalogDirect link to heading(agent-catalog)

Harness provides a growing catalog of pre-built agents spanning code quality, security, developer productivity, and library upgrades. Each agent is a self-contained template that can be configured, triggered independently, or forked and customized.

Agent

Category

Description

Key Capability

Code Review

Code Quality

Reviews PR changes and posts intelligent feedback

3-stage review process with AI-generated comments

Code Coverage

Generates comprehensive unit tests for 90%\+ coverage

Up to 300 AI iterations, auto-posted coverage reports

Autofix

Diagnoses and fixes CI pipeline failures automatically

Two-stage AI: remediation agent \+ coding agent

Zero Day Remediation

Security

Remediates critical vulnerabilities across multiple repos

CVE-based fixes across Java, JS, Python, Go, C\#

Manifest Remediator

Analyzes K8s/Helm deployment failures and generates fixes

Root cause analysis from execution logs

Feature Flag Cleanup

Productivity

Removes stale feature flags from codebases

AI-powered flag reference detection and removal

React Upgrade

Automates React upgrades and code modifications

Accepts custom prompts for any upgrade task

Onboarding

Imports repos into Harness and auto-generates CI pipelines

Uses Sonnet for analysis, Opus for pipeline generation

Library Upgrade — Java

Upgrades

Scans Maven/Gradle projects for outdated dependencies

Updates `pom.xml` / `build.gradle` with optional test runs

Library Upgrade — Python

Reviews Python dependencies \(requirements/Poetry/Pipenv\)

Regenerates lockfiles and opens a PR

Helm Chart Autofix

Troubleshoots failed Helm releases and diagnoses misconfigurations

Proposes fixed templates and values as a PR

Unified Agent

Orchestration

Central orchestration agent for services, environments, connectors, secrets, and pipelines

Can create and update pipelines in-line

Vulnerability Remediation

Takes SAST/SCA scan results and generates targeted fixes

Wires fixes back to the failing pipeline
* * *

### Input TypesDirect link to heading(input-types)

Agents use three standardized input types to accept configuration values. These types ensure consistent handling of plain text, encrypted credentials, and platform integrations across all agent templates.

Type

Example

`string`

Plain text values like repo names, branch names, URLs

`repo`, `branch`, `prompt`

`secret`

Encrypted credentials, never logged or exposed

`anthropicKey`, `harnessKey`, `repoAccessToken`

`connector`

Pre-configured Harness connectors for SCM and AI services

`llmConnector`, `gitConnector`

Inputs are referenced in pipeline YAML via expression syntax. Use `<+inputs.inputName>` to reference an input value, `<+steps.stepName.output.outputVariables.VAR>` for step outputs, and built-in variables like `<+account.identifier>` for platform context.
* * *

### Using Agents in PipelinesDirect link to heading(using-agents-in-pipelines)

Agents appear in the Step Palette under an **Agents / AI** section. When you add an Agent step to a pipeline, you choose the agent \(System or Custom\), configure its inputs \(LLM connector, prompt, repo details\), and optionally add approval steps before the agent applies changes.

#### Agent Template DefinitionDirect link to heading(agent-template-definition)

Create the `pr-autofix` agent in the catalog with the definition below. `agent.uses` selects the Harness AI template, `agent.with` supplies the prompt and connectors, and `agent.inputs` defines reusable parameters. Replace `harness_hosted_mcp` with your MCP connector identifier.

#### Referencing an Agent in a PipelineDirect link to heading(referencing-an-agent-in-a-pipeline)

Reference an agent by name and template from within any pipeline stage. Agent inputs can be fixed in YAML or provided at runtime.

#### Agent StepsDirect link to heading(agent-steps)

Agents are built from reusable AI steps implemented as containers \(similar to Drone plugins\). Step types include `ai-code-review`, `ai-autofix`, `ai-dep-upgrade`, `ai-error-analyzer`, and `ai-ff-cleanup`. Each step receives LLM credentials, repo context, and task-specific inputs. These steps can be used directly or composed into higher-level agents.
* * *

### SCM IntegrationDirect link to heading(scm-integration)

Agents support multiple SCM providers with automatic detection. The platform determines the correct SCM provider and authentication method based on the repository configuration.

SCM Provider

Push Support

PR Creation

Auto-Detection

Harness Code

Yes \(via API\)

GitHub

GitLab

Bitbucket

Agents analyze the git remote URL to determine the SCM provider and configure authentication accordingly. The `create-pr-plugin` container handles multi-SCM PR creation, abstracting provider-specific API differences into a single unified step.

**INPUT PATTERNS**

Two input patterns exist across agents: newer agents use connector-based inputs \(`llmConnector`, `gitConnector`\) while older agents use direct secret inputs \(`anthropicKey`\). Both patterns are fully supported.
* * *

### Governance, RBAC & SecurityDirect link to heading(governance-rbac-and-security)

Agents respect all the controls you already expect from Harness. Every AI action is a pipeline step - fully auditable, subject to OPA policies, and eligible for template approval workflows.

#### RBAC PermissionsDirect link to heading(rbac-permissions)

Permission

View

See agent templates and execution history

Create

Create new custom agents

Edit

Modify custom agent templates \(System Agents cannot be edited\)

Execute

Run agents via UI, YAML, or API

Delete

Remove custom agent templates

#### ScopingDirect link to heading(scoping)

Visibility

Account

Global across the entire account

Org

Shared across all projects in an organization

Project

Visible only within that project

#### Security PrinciplesDirect link to heading(security-principles)
- **No hardcoded secrets**: All credentials are passed via Harness secrets or connectors
- **PR-based review**: All changes go through pull requests; no direct commits to main branches
- **No auto-merge**: Agent-generated PRs always require human approval
- **OPA policy enforcement**: Agent steps are subject to OPA policies like any other pipeline step
- **Full audit trail**: Every agent execution is logged with inputs, outputs, and user context
- **Container isolation**: Each agent step runs in an isolated container with no persistent state

**SECRET MANAGEMENT**

Never commit API keys or secrets directly in agent templates. Always use Harness secrets \(`type: secret`\) or connectors \(`type: connector`\) for sensitive values.
* * *

### Calling Agents via APIDirect link to heading(calling-agents-via-api)

In addition to using agents from the UI or YAML, you can invoke agents programmatically via the Harness API. Since agents are pipelines with AI steps, they use the same API surface as standard pipeline executions.
- **Trigger an agent run**: Start an agent execution with specified inputs
- **Pass inputs**: Provide connector, repo, prompt, and other parameters
- **Track execution**: Monitor status and outputs like any other pipeline
* * *

| [Previous Harness AI](../../../harness-ai/new-experience.md) | [Next Get Started](../../../harness-ai/new-experience/new-to-harness-ai/getting-started/harness-create-with-ai.md) |

Last updated 1 month ago

Was this helpful?
```
connector:
 name: Anthropic_SaaS
 identifier: Anthropic_SaaS
 type: AIModel
 spec:
  provider: Anthropic
  credentials:
   type: Token
   tokenRef: account.anthropic_api_key
```
```
connector:
 name: Anthropic_SelfHosted
 identifier: Anthropic_SelfHosted
 orgIdentifier: default
 projectIdentifier: default
 type: AIModel
 spec:
  provider: Anthropic
  credentials:
   type: Token
   tokenRef: account.anthropic_api_key
  endpoint: https://anthropic.mycompany.internal/v1
```
```
{
 "name": "code review",
 "description": "Reviews code changes in pull requests and posts intelligent feedback",
 "version": "1.0.0"
}
```
```
pipeline:
 clone:
  depth: 50
 stages:
  - name: agent-stage
   steps:
    - name: analyze
     run:
      container:
       image: agent-container:latest
      env:
       API_KEY: <+inputs.apiKey>
      script: |
       # Agent logic here
   platform:
    os: linux
    arch: arm64
 inputs:
  apiKey:
   type: secret
   description: API key for AI service
```
```typescript
pipeline:
 inputs:
  llmConnector:
   type: connector
   description: LLM connector for AI operations
  gitConnector:
   type: connector
   description: Git connector for repository access
  repo:
   type: string
   description: Repository name
  branch:
   type: string
   description: Target branch
   default: main
  harnessKey:
   type: secret
   description: Harness API key for platform operations
```
```typescript
agent:
 uses: harnessAI@1.0.0
 with:
  prompt: |
   <+inputs.prompt>
   Repository: <+inputs.repo>
   Branch: <+inputs.ref>
   Pull request: <+inputs.pr>
   Use Harness MCP to retrieve the pull request and its diff before making changes.
  connector: account.harnessLlm
  mcp:
   - harness_hosted_mcp
 inputs:
  ref:
   type: string
   default: main
  pr:
   type: string
   required: true
  prompt:
   type: string
   default: Detect and fix common lint, import, and simple logic bugs.
  repo:
   type: string
   required: true
```
```
pipeline:
 stages:
 - name: autofix-pr
  steps:
  - agent:
    name: autofix
    template: pr-autofix
    on-failure:
     strategy: always-run
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Agents let you bring powerful AI automation directly into your pipelines - without losing control, security, or governance. Using your own models \(OpenAI, Anthropic, Gemini\) or Harness AI, agents analyze, fix, refactor, and optimize code and configs within the same guardrails you already trust for CI/CD. Each agent is a reusable template governed by RBAC, OPA policies, audit logs, and GitX versioning.

Stat

Details

**13\+ Agents Available**

Pre-built catalog spanning code quality, security, and productivity

**BYOM**

OpenAI, Anthropic, Gemini, MCP

**Governed**

RBAC, OPA, Audit Logs

**Multi-SCM**

GitHub, GitLab, Bitbucket, Harness Code