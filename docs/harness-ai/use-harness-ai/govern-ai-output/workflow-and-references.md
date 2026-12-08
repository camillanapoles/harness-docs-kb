---
title: "workflow-and-references"
path: /harness-ai/use-harness-ai/govern-ai-output/workflow-and-references.md
depth: 3
in_degree: 4
out_degree: 5
images_b64: 0
---
### What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will be able to:
- for multi-step workflows.
- to read or author a skill.
- skills use to call the Harness platform.
- for skills, references, and examples.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you chain skills into a workflow, ensure you have the following:
- **Configured skills**: An AI coding assistant set up to load skill instructions. Go to to configure skill loading.
- **Harness MCP Server**: A configured [MCP server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md) for tool execution.
- **Skill catalog familiarity**: Knowledge of which skills cover the resources in your workflow. Go to [Skill catalog](../../../harness-ai/use-harness-ai/govern-ai-output/harness-skills.md) to review which skills cover your workflow resources.
* * *

### End-to-end workflowsDirect link to heading(end-to-end-workflows)

Most real tasks span several skills rather than one. Resources that depend on other resources must be created in the correct order, so the sequences below invoke skills in an order that satisfies those dependencies.

#### New microservice setupDirect link to heading(new-microservice-setup)

Start with the resources that nothing else depends on, then work up to the pipeline and trigger that reference them.

Use these skills in order:
1. `/create-connector`: Git, Docker registry, and Kubernetes cluster connectors.
2. `/create-secret`: Credentials for connector authentication.
3. `/create-service`: Service definition referencing connectors.
4. `/create-environment`: Target environment configuration.
5. `/create-infrastructure`: Infrastructure definition for the target cluster.
6. `/create-pipeline`: CI/CD pipeline referencing the service, environment, and infrastructure.
7. `/create-trigger`: Webhook or schedule trigger to automate the pipeline.

#### Debug a failed deploymentDirect link to heading(debug-a-failed-deployment)

Start debugging the failed execution, and then widen the investigation to the shared templates and delegates the pipeline depends on.

Typical sequence:
1. `/run-pipeline`: Identify the latest execution or reproduce the issue.
2. `/debug-pipeline`: Classify the failure and inspect the root cause.
3. `/template-usage`: Check if shared templates propagated the issue.
4. `/manage-delegates`: Investigate delegate capacity or connectivity if relevant.

#### Codebase-aware pipeline generationDirect link to heading(codebase-aware-pipeline-generation)

Some skills read your repository directly, so they infer context from your code in addition to the detail you supply in the prompt.

The `/create-pipeline` skill includes codebase analysis capabilities. It scans your project files to auto-detect:
- **Language and runtime** from source files \(`package.json` maps to Node.js, `go.mod` maps to Go\).
- **Build tools** from build configuration \(`Dockerfile`, `webpack.config.js`, `pom.xml`\).
- **Test frameworks** from test configuration \(`jest.config.*`, `pytest.ini`\).
- **Deployment targets** from manifests \(`Chart.yaml` maps to Helm, `task-definition.json` maps to ECS\).

This allows the skill to generate pipeline YAML tailored to your project without manual configuration.
* * *

### Skill anatomyDirect link to heading(skill-anatomy)

Each skill lives in `skills/<category>/<skill-name>/SKILL.md`, where `<category>` is the folder backing one plugin, such as `pipelines` or `fme`. Every skill follows a consistent structure. Knowing this structure helps you read existing skills and author your own.

The `SKILL.md` file contains:
- **Frontmatter**: Name, description, version, MCP server dependency, and license metadata.
- **Instructions**: Phase-based steps with MCP tool calls and parameters.
- **Examples**: Real invocation scenarios and worked examples.
- **Performance notes**: Validation checks, tradeoffs, and optimization guidance.
- **Troubleshooting**: Common errors and recovery steps.

Reference files in the `references/` subdirectory provide supplementary knowledge, such as schema definitions, decision trees, and template libraries, that the AI loads on demand.
* * *

### MCP toolsDirect link to heading(mcp-tools)

Skills use the [Harness MCP Server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md), which provides 11 generic tools dispatched by `resource_type`.

Tool

Purpose

`harness_list`

List resources.

`harness_get`

Get resource details.

`harness_create`

Create a resource.

`harness_update`

Update a resource.

`harness_delete`

Delete a resource.

`harness_execute`

Execute an action.

`harness_search`

Search across resources.

`harness_describe`

Get resource schema.

`harness_schema`

Fetch JSON Schema definitions.

`harness_diagnose`

Diagnose issues.

`harness_status`

Check system status.
* * *

### Project structureDirect link to heading(project-structure)

The repository groups skills, shared references, and examples into a predictable layout.
* * *

### Related articlesDirect link to heading(related-articles)

For more depth on Harness Skills, see the following topics:
- [Harness Skills repository](https://github.com/harness/harness-skills): Browse the full skill source code and contribute new skills.
- [Harness MCP Server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md): Configure the MCP server that skills use to execute actions against Harness.
- [Contributing guide](https://github.com/harness/harness-skills/blob/main/CONTRIBUTING.md): Learn the conventions for submitting a new skill to the repository.
- [Harness Skills overview](../../../harness-ai/use-harness-ai/govern-ai-output.md): Prerequisites and editor setup.

| [Previous Rules](../../../harness-ai/use-harness-ai/govern-ai-output/harness-ai-rules.md) | [Next Release Updates](../../../harness-ai/use-harness-ai/release-updates.md) |

Last updated 1 month ago

Was this helpful?
```
skills/pipelines/create-pipeline/
├── SKILL.md       # Skill definition (required)
└── references/      # Supplementary docs (optional)
  ├── native-steps.md
  ├── v0-pipeline-schema.md
  └── codebase-analysis.md
```
```
harness-skills/
├── skills/
│  ├── categories.json   # Plugin and category definitions
│  ├── pipelines/
│  │  ├── create-pipeline/
│  │  │  ├── SKILL.md
│  │  │  └── references/
│  │  └── debug-pipeline/
│  │    └── SKILL.md
│  ├── fme/
│  │  └── create-feature-flag/
│  │    └── SKILL.md
│  └── ...
├── references/       # Shared repo-level playbooks
├── templates/        # Shared repo-level output templates
├── examples/
│  ├── v0/         # v0 pipeline examples
│  ├── v1/         # v1 pipeline examples
│  ├── templates/
│  ├── triggers/
│  ├── services/
│  ├── environments/
│  ├── connectors/
│  └── ...
├── .cursor/rules/harness.mdc
├── .github/copilot-instructions.md
├── AGENTS.md
├── CLAUDE.md
└── CONTRIBUTING.md
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Skills](../../../harness-ai/use-harness-ai/govern-ai-output.md) chain together for multi-step workflows, and each skill file follows a consistent internal structure. This page covers common workflow sequences and the reference material for authoring or extending skills.