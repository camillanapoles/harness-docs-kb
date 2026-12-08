---
title: "iacm-mcp"
path: /infrastructure-as-code-management/platform/platform-integrations/iacm-mcp.md
depth: 3
in_degree: 4
out_degree: 9
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **IaCM resource types in MCP**: The five IaCM resource types available via the Harness MCP Server and what operations each supports.
- **Natural language prompts**: How to discover, create, and edit IaCM resources using natural language instead of writing API calls directly.
- **Required permissions**: Which IaCM RBAC permissions are needed for read and write operations.
- **Example prompts**: Sample prompts for listing, creating, and editing workspaces, variable sets, modules, and providers.
* * *

## Before you beginDirect link to heading(before-you-begin)

This guide assumes basic familiarity with IaCM workspaces and resources. If you are new to IaCM, go to [Get started with IaCM](../../../infrastructure-as-code-management/new-to-iacm/get-started.md) to learn core concepts.

### Setup prerequisitesDirect link to heading(setup-prerequisites)

Confirm the following before you connect an AI assistant to IaCM:
- **Harness AI enabled** at the account level. Go to below.
- **Harness MCP Server installed and configured** for your IDE or CLI. Go to [Harness MCP Server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md) to install and configure MCP for your IDE \(Windsurf, Cursor, VS Code, Claude Desktop, etc.\).
- **Harness API key** with access to the IaCM project and workspaces you want to work with. Go to [Add and manage API keys](../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a key with IaCM access.

### Enable Harness AIDirect link to heading(enable-harness-ai)

The Harness AI setting must be enabled at the account level before the MCP Server can connect to Harness APIs.
1. Go to **Account Settings**.
2. Under **General**, select **Default Settings**.
3. Select the **Harness AI** tile and enable the **Harness AI** setting.
4. Optional: Enable **Allow Overrides** to control Harness AI per project.

For UI navigation details, go to to understand how to access account settings.
* * *

## IaCM resource types in the Harness MCP ServerDirect link to heading(iacm-resource-types-in-the-harness-mcp-server)

IaCM exposes five resource types to the Harness MCP Server. The table below shows which operations each resource type supports.

Resource type

List

Get

Create

Update

Delete

`iacm_workspace`

x

No

`iacm_resource`

`iacm_variable_set`

`iacm_module`

`iacm_provider`

### NotesDirect link to heading(notes)

Keep the following resource-specific behavior in mind:
- `iacm_resource` is read-only. It lists Terraform or OpenTofu-managed resources and outputs for a workspace.
- `iacm_workspace` supports creation from scratch and from an existing workspace template.
- `iacm_provider` updates use the provider version API to add new versions.
- Delete is not supported for any IaCM resource type through MCP.

Go to [Resource types](../../../harness-ai/use-harness-ai/connect-with-ai/index/resource-types.md) for the full operations reference across all Harness MCP resource types.
* * *

## Required permissionsDirect link to heading(required-permissions)

All MCP operations use your Harness API key and apply your existing IaCM RBAC role assignments. No additional permissions are required beyond what you already use in the IaCM UI.

Operation

Required permission

List, Get

**View** on the resource type at the relevant scope \(account, org, or project\)

**Create/Edit** on the resource type at the relevant scope

If an operation fails with a permissions error, confirm that your API key's service account or user account holds the correct role at the correct scope. Go to [Harness RBAC documentation](../../../harness-platform/use-harness-platform/platform-access-control.md) to review role assignments.

All write operations are logged in the Harness API Activity audit trail. To view them, go to your project in Harness, select **Activity** \(or **Audit Trail**, depending on your Harness version\), and filter by API calls.
* * *

## Discover IaCM resourcesDirect link to heading(discover-iacm-resources)

The following prompts use read operations to retrieve information about existing IaCM resources. These operations require **View** permission on the relevant resource type.

### List workspacesDirect link to heading(list-workspaces)

Ask your AI assistant to list workspaces in a project or get details about a specific workspace.

#### Example promptsDirect link to heading(example-prompts)

**What the AI returns**: The AI assistant formats the response as a readable summary, typically showing workspace names, provisioner types \(Terraform/OpenTofu/Terragrunt\), versions, connectors, state backend configuration, repository, and branch.

### List resources and outputsDirect link to heading(list-resources-and-outputs)

Ask your AI assistant to fetch resources for a specific workspace. The workspace must have been provisioned at least once so that Harness has recorded its resource state.

#### Example promptsDirect link to heading(example-prompts-1)

**What the AI returns**: The AI assistant shows Terraform or OpenTofu resources managed by that workspace \(resource type, name, attributes\) and any outputs defined in the configuration. Outputs are key-value pairs such as database endpoints or S3 bucket names.

### List variable setsDirect link to heading(list-variable-sets)

Ask your AI assistant to list variable sets at account, org, or project scope.

#### Example promptsDirect link to heading(example-prompts-2)

**What the AI returns**: The AI assistant shows variable set names, scope, and the variable keys defined in each set. Secret variable values are never returned.

### List modules and providersDirect link to heading(list-modules-and-providers)

Ask your AI assistant to list modules or providers in the Harness IaCM private registries.

#### Example promptsDirect link to heading(example-prompts-3)
* * *

## Create and update IaCM resourcesDirect link to heading(create-and-update-iacm-resources)

The following prompts use write operations to create or update IaCM resources. These operations require **Create/Edit** permission on the relevant resource type.

### Create a workspaceDirect link to heading(create-a-workspace)

You can create a workspace from scratch by describing the configuration. At minimum, provide a name, provisioner type, provisioner version, and Git connector.

#### Example promptDirect link to heading(example-prompt)

**What happens**: The AI assistant constructs the workspace configuration and creates the workspace via the IaCM API. The workspace appears in the Harness IaCM UI immediately. No pipeline is triggered by the creation itself.

### Create a workspace from a templateDirect link to heading(create-a-workspace-from-a-template)

If your account has workspace templates configured, you can create workspaces from a template. You can override specific fields \(such as the Git repository or branch\) at creation time.

#### Example promptDirect link to heading(example-prompt-1)

**What happens**: The AI assistant looks up the template, applies your overrides, and creates the workspace. Fields not overridden inherit the template defaults.

### Create or update a variable setDirect link to heading(create-or-update-a-variable-set)

Variable sets group reusable variables and secrets that you can attach to multiple workspaces. You can create or update variable sets at account, org, or project scope.

#### Example promptsDirect link to heading(example-prompts-4)

**Secret variables are write-only**

Secret variable values are write-only through MCP. You can create a secret variable by specifying the secret reference path, but the value is never returned in any read or list operation.

### Publish a moduleDirect link to heading(publish-a-module)

You can add a module to the Harness IaCM private module registry by providing the module name, provider, version, and Git source.

#### Example promptDirect link to heading(example-prompt-2)

**What happens**: The AI assistant registers the module version in the module registry. It is then available for workspaces to reference as a source.

### Register or update a providerDirect link to heading(register-or-update-a-provider)

You can add a new provider or add a version to an existing provider in the Harness IaCM private provider registry.

#### Example promptDirect link to heading(example-prompt-3)

**What happens**: The AI assistant adds the version to the provider registry using the provider version API. Existing provider versions are not modified.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

MCP query to IaCM fails with authentication error

The MCP Server uses your Harness API key \(set in the MCP Server environment, for example `HARNESS_API_KEY`\). Ensure the key is valid, has not expired, and has access to the IaCM project. Go to **Account Settings** > **API Keys** to verify the key scope and regenerate if needed.

MCP query returns no workspaces or resources even though they exist in IaCM

Access follows IaCM RBAC. If your API key holds View permission on Project A but not Project B, queries return only Project A data. Confirm your role has at least Viewer permission on the project and workspaces. Go to [Harness RBAC documentation](../../../harness-platform/use-harness-platform/platform-access-control.md) to understand role assignments.

MCP write operation fails with a permissions error

Create and update operations require **Create/Edit** permission on the relevant IaCM resource type at the appropriate scope \(account, org, or project\). If your API key belongs to a service account, confirm the service account has been assigned a role that includes Create/Edit for the resource type. Go to [Harness RBAC documentation](../../../harness-platform/use-harness-platform/platform-access-control.md) to review role assignments.

Where to view IaCM MCP operation audit logs in Harness

All MCP calls to IaCM are logged in the Harness audit logs under API Activity. To view them, go to your project in Harness, select **Activity** \(or **Audit Trail**, depending on your Harness version\), and filter by API calls. The logs show the timestamp, user, endpoint called, and result.
* * *

## Related conceptsDirect link to heading(related-concepts)
- Go to [Harness MCP Server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md) to install and configure the MCP Server for your IDE, manage API keys, and explore other Harness modules exposed via MCP.
- Go to to review the full list of Harness MCP resource types and supported operations.
- Go to [IaCM workspaces](../../../infrastructure-as-code-management/platform/workspaces/workspace-overview.md) to learn how workspaces store Terraform state, connect to infrastructure providers, and manage resources.
- Go to [Variable sets](../../../infrastructure-as-code-management/platform/iacm-connectors-variables/variable-sets.md) to create and manage reusable variable sets across workspaces.
- Go to [IaCM module registry](../../../infrastructure-as-code-management/registry/module-registry/module-registry.md) to publish and manage reusable Terraform modules in the Harness private module registry.

| [Previous Platform Integrations](../../../infrastructure-as-code-management/platform/platform-integrations.md) | [Next Continuous Delivery \(CD\)](../../../infrastructure-as-code-management/platform/platform-integrations/cd-integration.md) |

Last updated 5 days ago

Was this helpful?
```
List all workspaces in project "my-project"
```
```
Show me details for workspace "prod-aws-us-east"
```
```
Get resources for workspace "prod-aws-us-east"
```
```
Show me the outputs for workspace "prod-aws-us-east"
```
```
List all variable sets in project "my-project"
```
```
Show me the account-level variable sets
```
```
List modules in the module registry
```
```
Show me available versions for module "vpc-networking"
```
```
List providers in the provider registry
```
```
Create a workspace named "prod-aws-us-east" in project "my-project" using Terraform 1.5.7,
connected to the "aws-prod" connector, with an S3 state backend in bucket "tf-state-prod"
and Git repository "my-org/infra-repo" on branch "main"
```
```
Create a workspace from the "standard-aws-vpc" template in project "my-project",
name it "staging-vpc", and override the Git repository to "my-org/staging-infra"
```
```
Create a variable set named "aws-us-east-creds" at the project level in "my-project"
with environment variable AWS_REGION set to "us-east-1"
```
```
Add a variable TF_LOG=DEBUG to the variable set "debug-flags" in project "my-project"
```
```
Publish module "vpc-networking" for provider "aws" version "1.3.0"
from repository "my-org/tf-modules" on tag "v1.3.0"
```
```
Add version "5.31.0" of the "aws" provider to the provider registry
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness **Infrastructure as Code Management \(IaCM\)** is integrated with the [Harness Model Context Protocol \(MCP\) Server](../../../harness-ai/use-harness-ai/connect-with-ai/index.md), which lets AI-powered tools \(such as Claude Desktop, Windsurf, Cursor, and VS Code\) interact with Harness APIs using natural language. IaCM exposes **five resource types** to the Harness MCP Server so you can discover, create, and update workspaces, variable sets, modules, and providers without leaving your IDE. Earlier versions of the integration supported read-only access. Now, the MCP Server also creates and updates these entities, so you can run full IaCM workflows end to end.

The MCP Server acts as a local proxy between your IDE and Harness APIs. When you ask your AI assistant a question or give it an instruction about IaCM resources, the MCP Server translates your request into a REST API call using your API key, executes the operation in Harness, and returns the result formatted by the AI assistant \(not raw JSON\). All operations respect your existing IaCM role-based access control \(RBAC\) permissions.