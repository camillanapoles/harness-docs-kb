---
title: "tools-reference"
path: /harness-platform/use-harness-ai/connect-with-ai/index/tools-reference.md
depth: 4
in_degree: 5
out_degree: 4
images_b64: 0
---
### Available toolsDirect link to heading(available-tools)

Tool

Description

`harness_describe`

Discover available resource types, operations, and fields. No API call, because it returns local registry metadata.

`harness_schema`

Fetch JSON Schema definitions for creating and updating resources. Supports deep drilling via the `path` parameter

`harness_list`

List resources of a given type with filtering, search, and pagination

`harness_get`

Get a single resource by its identifier

`harness_create`

Create a new resource. Prompts for user confirmation via elicitation

`harness_update`

Update an existing resource. Prompts for user confirmation via elicitation

`harness_delete`

Delete a resource. Prompts for user confirmation via elicitation

`harness_execute`

Execute an action on a resource \(run or retry a pipeline, toggle a flag, sync an app\). Prompts for user confirmation via elicitation

`harness_search`

Search across multiple resource types in parallel with a single query

`harness_diagnose`

Diagnose pipeline, connector, delegate, and GitOps application resources with structured failure analysis

`harness_status`

Get a real-time project health dashboard with recent executions, failure rates, and deep links

Each tool routes to a `resource_type`. Go to [Resource types](../../../../harness-platform/use-harness-ai/connect-with-ai/index/resource-types.md) to review the 142 supported resource types and the operations each one accepts.
* * *

### Tool examplesDirect link to heading(tool-examples)

**Discover available resources**:

**List pipelines in a project**:

**Get a specific service**:

**Run a pipeline**:

**Toggle a feature flag**:

**Search across all resource types**:

**Diagnose a failed execution**:

**Diagnose from a Harness URL**:

**Get project health status**:
* * *

### Pipeline run workflowDirect link to heading(pipeline-run-workflow)

You can reduce execution-time input errors with the following:
1. **Discover required runtime inputs**:
`harness_get(resource_type="runtime_input_template", resource_id="<pipeline_id>")`
The returned template shows `<+input>` placeholders that need values.
2. **Choose input strategy**:
  - **Simple variables**: Pass flat key-value `inputs` \(for example, `{"branch":"main","env":"prod"}`\).
  - **Complex inputs**: Use `input_set_ids` for CI codebase or build blocks and nested template inputs.
  - **CI codebase shorthand keys**:
Shorthand key
Expanded structure
`branch`
`build.type=branch`, `build.spec.branch=<value>`
`tag`
`build.type=tag`, `build.spec.tag=<value>`
`pr_number`
`build.type=PR`, `build.spec.number=<value>`
`commit_sha`
`build.type=commitSha`, `build.spec.commitSha=<value>`
3. **Execute the run**:
`harness_execute(resource_type="pipeline", action="run", resource_id="<pipeline_id>", ...)`

If required fields are unresolved, the tool returns a pre-flight error with expected keys and suggested input sets.
* * *

### GitOps AppProject import workflowDirect link to heading(gitops-appproject-import-workflow)

Use the following sequence to map and import an Argo CD AppProject into Harness and auto-create its services, environments, and cluster links:
1. **Discover unmapped AppProjects on an agent**:
`harness_list(resource_type="gitops_argo_project", agent_id="<agent_id>")`
The response lists every AppProject the agent can see, mapped or not.
2. **Map an AppProject to a Harness org and project**:
`harness_create(resource_type="gitops_app_project_mapping", agent_id="<agent_id>", argo_project_name="<argo_project>", org_id="<org_id>", project_id="<project_id>")`
3. **Enable auto-create for services, environments, and cluster links** \(optional, if not set at creation\):
`harness_update(resource_type="gitops_app_project_mapping", resource_id="<agent_id>/<argo_project>", auto_create_service_env=true)`
4. **Run the import**:
`harness_execute(resource_type="gitops_app_project_mapping", action="import", resource_id="<agent_id>/<argo_project>")`
The response includes an `importRequestId` and, when auto-create is enabled, a planned count of services, environments, and cluster links to create.
5. **Poll the auto-create log until the plan completes**:
`harness_list(resource_type="gitops_autocreate_log", import_request_id="<import_request_id>")`
Poll roughly every 10 seconds. Stop once the number of logged rows reaches the planned count from step 4, or after about two minutes, whichever comes first. There is no MCP-level wait tool for this, so an agent orchestrates the poll loop itself.
* * *

### Pipeline storage modesDirect link to heading(pipeline-storage-modes)

Harness MCP Server supports three storage modes that determine where a pipeline's YAML lives.

Mode

When to use

**Inline**

Pipeline YAML stored in Harness

Default. Simplest setup, no Git required

**Remote \(External Git\)**

Pipeline YAML in GitHub, GitLab, Bitbucket, or similar

Teams using Git-backed pipeline-as-code with an external provider

**Remote \(Harness Code\)**

Pipeline YAML in a Harness Code repository

Teams using the built-in Harness Git hosting

For remote pipelines, pass `store_type`, `connector_ref` \(or `is_harness_code_repo`\), `repo_name`, `branch`, `file_path`, and `commit_msg` in the `params` object when you call `harness_create` or `harness_update`.
* * *

### MCP resourcesDirect link to heading(mcp-resources)

In addition to tools, the server exposes MCP **resources**, which are read-only documents addressable by URI. These are a protocol primitive and are distinct from the Harness [resource types](../../../../harness-platform/use-harness-ai/connect-with-ai/index/resource-types.md) that tools operate on.

Resource URI

MIME Type

`pipeline:///{pipelineId}`

Pipeline YAML definition

`application/x-yaml`

`pipeline:///{orgId}/{projectId}/{pipelineId}`

Pipeline YAML \(with explicit scope\)

`executions:///recent`

Last 10 pipeline execution summaries

`application/json`

`schema:///pipeline`

Harness pipeline JSON Schema

`application/schema+json`

`schema:///template`

Harness template JSON Schema

`schema:///trigger`

Harness trigger JSON Schema
* * *

### Next stepsDirect link to heading(next-steps)
- [Resource types](../../../../harness-platform/use-harness-ai/connect-with-ai/index/resource-types.md): Review every resource type and its supported operations.
- [Prompt templates](../../../../harness-platform/use-harness-ai/connect-with-ai/index/prompt-templates.md): Start from a pre-built workflow instead of raw tool calls.
- [Approvals and safety](../../../../harness-platform/use-harness-ai/connect-with-ai/index/approvals-and-safety.md): Understand how write tools request confirmation.

| [Previous Environment Variables](../../../../harness-platform/use-harness-ai/connect-with-ai/index/environment-variables.md) | [Next Prompt Templates](../../../../harness-platform/use-harness-ai/connect-with-ai/index/prompt-templates.md) |

Last updated 1 month ago

Was this helpful?
```
{ "resource_type": "pipeline" }
```
```
{ "resource_type": "pipeline", "search_term": "deploy", "size": 10 }
```
```
{ "resource_type": "service", "resource_id": "my-service-id" }
```
```
{
 "resource_type": "pipeline",
 "action": "run",
 "resource_id": "my-pipeline",
 "inputs": { "tag": "v1.2.3" }
}
```
```
{
 "resource_type": "feature_flag",
 "action": "toggle",
 "resource_id": "new_checkout_flow",
 "enable": true,
 "environment": "production"
}
```
```
{ "query": "payment-service" }
```
```
{ "execution_id": "abc123XYZ" }
```
```
{ "url": "https://app.harness.io/ng/account/.../pipelines/myPipeline/executions/abc123XYZ/pipeline" }
```
```
{ "org_id": "default", "project_id": "my-project", "limit": 5 }
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The server exposes 11 MCP tools. Most accept `org_id` and `project_id` as optional overrides. If omitted, they fall back to `HARNESS_ORG` and `HARNESS_PROJECT` \(or the deprecated `HARNESS_DEFAULT_ORG_ID` and `HARNESS_DEFAULT_PROJECT_ID`\). Most tools also accept a `url` parameter, so you can paste a Harness UI URL and the server auto-extracts identifiers.