---
title: "productivity-agent"
path: /harness-ai/new-experience/use-harness-ai/ai-agents/productivity-agent.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
### Feature Flag Cleanup AgentDirect link to heading(feature-flag-cleanup-agent)

The Feature Flag Cleanup agent is a Harness Managed Worker Agent that removes a stale feature flag from your codebase, keeps only the code path for the treatment you choose, and removes unused imports and variables. It commits the cleanup directly to the branch you specify. It does not create a branch or open a pull request.

To commit to Harness Code, the agent needs a Harness MCP Server connector in its `mcp_connectors` input. Go to for the inputs, prerequisites, how the agent works, and troubleshooting.

**LOOKING FOR THE COMMUNITY TEMPLATES?**

The remote pipeline and stage templates for feature flag cleanup require an Anthropic API key and do not use this agent. Go to [Automated feature flag cleanup](../../../../feature-management-experimentation/management-and-administration/automated-feature-flag-cleanup.md) to use them.
* * *

### React Upgrade AgentDirect link to heading(react-upgrade-agent)

The React Upgrade agent automates React version upgrades and code modifications using custom prompts. Despite its name, it's the most flexible agent — it accepts any free-form `prompt` input, making it suitable for framework upgrades, refactoring, dependency updates, and performance optimizations.

#### Use CasesDirect link to heading(use-cases)
- Upgrade React from version 17 to 18
- Refactor class components to functional components with hooks
- Update deprecated API usage across the codebase
- Migrate from one state management library to another
- Apply performance optimizations based on custom criteria

#### Key InputsDirect link to heading(key-inputs)

Input

Type

Description

`llmConnector`

connector

LLM connector for AI operations

`harnessKey`

secret

Harness API key

`gitConnector`

Git connector for repository access

`repo`

string

Repository name

`branch`

Target branch

`prompt`

Custom prompt describing the upgrade/modification task \(**required**\)

#### Pipeline ConfigurationDirect link to heading(pipeline-configuration)

**FLEXIBLE BRANCHING**

The React Upgrade agent uses up to 300 AI iterations and creates branches with timestamps \(e.g., `react-upgrade-code-agent-1706123456`\) to avoid conflicts when running multiple upgrades in parallel.
* * *

### Onboarding AgentDirect link to heading(onboarding-agent)

The Onboarding agent streamlines repository setup in Harness. It imports repositories from GitHub into Harness Code, analyzes the repo structure to detect technologies and build commands, and auto-generates a CI pipeline tailored to the project.

#### How It WorksDirect link to heading(how-it-works)
1. **Repository Import** — Clones the source repository from GitHub and imports it into Harness Code.
2. **Technology Detection** — Claude Sonnet analyzes the repo structure \(languages, frameworks, build tools, dependencies\).
3. **Pipeline Generation** — Claude Opus generates a complete CI pipeline based on the detected technology stack.
4. **Pipeline Creation** — The generated pipeline is created in Harness via the API.

#### Unique ArchitectureDirect link to heading(unique-architecture)

The Onboarding agent has a few notable differences from other agents: it uses **two Claude models** in sequence \(Sonnet for fast analysis, Opus for high-quality pipeline generation\), it has **no clone step** in the pipeline \(the agent container handles cloning itself\), and it runs on `linux/amd64` rather than the `arm64` platform used by most agents.

#### Key InputsDirect link to heading(key-inputs-1)

`anthropicKey`

Anthropic API key for Claude AI

Harness API key for creating repos and pipelines

`scmToken`

Optional SCM token for private repository access

`repoNamespace`

Source repository namespace/owner \(e.g., `myorg`\)

`repoName`

Source repository name

`connectorRef`

Harness connector reference for git operations \(optional\)

#### Pipeline ConfigurationDirect link to heading(pipeline-configuration-1)

**MIGRATION MADE EASY**

The Onboarding agent is ideal for teams migrating to Harness. Import existing GitHub repositories and automatically generate CI pipelines — dramatically reducing the time to get up and running.

| [Previous Security Agents](../../../../harness-ai/new-experience/use-harness-ai/ai-agents/security-agent.md) | [Next Use Cases](../../../../harness-ai/new-experience/use-harness-ai/use-cases.md) |

Last updated 1 month ago

Was this helpful?
```typescript
pipeline:
 clone:
  depth: 1
  ref:
   name: <+inputs.branch>
   type: branch
  repo: <+inputs.repo>
  connector: "<+inputs.gitConnector != null ? inputs.gitConnector.id : ''>"
 stages:
  - name: react_upgrade
   id: stage1
   steps:
    - name: coding_agent
     id: step1
     run:
      container:
       image: anewdocker25/mydockerhub:coding-agent
      with:
       detailed_logging: "true"
       max_iterations: "300"
       working_directory: /harness
       show_diff: "false"
       prompt: <+inputs.prompt>
       react_upgrade: "true"
      env:
       ANTHROPIC_API_KEY: <+inputs.llmConnector.token>
    - name: show_git_diff
     id: step2
     run:
      shell: bash
      script: |-
       git add -A
       git diff --cached
    - name: fix_env_variables
     id: step3
     run:
      shell: bash
      script: |-
       # Detect SCM provider and set credentials
       # Exports SCM_PROVIDER, TOKEN, NETRC_USERNAME, etc.
      env:
       HARNESS_API_KEY: <+inputs.harnessKey>
       SCM_TOKEN: <+inputs.gitConnector.token>
    - name: push_and_create_pr
     id: step4
     run:
      container:
       image: himanshu6956/create-pr-plugin:latest
      env:
       PLUGIN_SCM_PROVIDER: <+pipeline.stages.stage1.steps.step3.output.outputVariables.SCM_PROVIDER>
       PLUGIN_TOKEN: <+pipeline.stages.stage1.steps.step3.output.outputVariables.TOKEN>
       PLUGIN_REPO: ${{inputs.repo}}
       PLUGIN_SOURCE_BRANCH: ${{inputs.branch}}
       PLUGIN_BRANCH_SUFFIX: react-upgrade-code-agent
       PLUGIN_COMMIT_MESSAGE: "React upgrade: automated changes by Harness AI"
       PLUGIN_CREATE_PR: "true"
       PLUGIN_PR_TITLE: "React Upgrade: Automated changes by Harness AI"
   platform:
    os: linux
    arch: arm64
 inputs:
  llmConnector:
   type: connector
  harnessKey:
   type: secret
   default: harness_api_key
  gitConnector:
   type: connector
  repo:
   type: string
  branch:
   type: string
   default: main
   description: The branch to clone from and create PR against (defaults to main)
  prompt:
   type: string
   required: true
   description: The prompt/task for the coding agent to execute
```
```typescript
pipeline:
 stages:
  - name: onboarding
   steps:
    - name: onboarding_agent
     run:
      container:
       image: colinharness/onboarding-agent:1.0.49
      env:
       ANTHROPIC_API_KEY: <+inputs.anthropicKey>
       HARNESS_API_KEY: <+inputs.harnessKey>
       REPO_NAME: <+inputs.repoName>
       REPO_NAMESPACE: <+inputs.repoNamespace>
       SCM_TOKEN: <+inputs.scmToken>
       CONNECTOR_REF: <+inputs.connectorRef>
   platform:
    os: linux
    arch: amd64
 inputs:
  anthropicKey:
   type: secret
   default: account.onboarding_anthropic_api_key
   description: Anthropic API key for Claude AI
  harnessKey:
   type: secret
   default: account.onboarding_harness_token_pat
   description: Harness API key for creating pipelines
  scmToken:
   type: secret
   description: GitHub token for accessing private repositories (optional)
  repoName:
   type: string
   required: true
   description: Name of repository to clone
  repoNamespace:
   type: string
   required: true
   description: Namespace of repository to clone (e.g., GitHub username)
  connectorRef:
   type: string
   description: Harness connector reference for git operations (optional)
 name: onboarding
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Developer Productivity agents automate common engineering workflows that are tedious and time-consuming. The **Feature Flag Cleanup** agent removes stale flags from codebases, the **React Upgrade** agent handles framework upgrades with custom prompts, and the **Onboarding** agent imports repositories and auto-generates CI pipelines.