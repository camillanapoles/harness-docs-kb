---
title: "harness-manage-iacm-workspace"
path: /harness-solutions-factory/use-hsf/plugins/harness-manage-iacm-workspace.md
depth: 3
in_degree: 2
out_degree: 1
images_b64: 0
---
### Important notesDirect link to heading(important-notes)
- The plugin requires Python 3.11\+ and Docker with `buildx` support at runtime.
- The `remove` operation is **destructive and irreversible**. Use it only after confirming the correct workspace identifier.
- Secret variables \(`PLUGIN_RESOURCE_VARS_SECRETS`, `PLUGIN_RESOURCE_VARS_ENVS_SECRETS`\) are passed as Harness secret references and are never logged or exposed in plain text.

### Plugin imageDirect link to heading(plugin-image)

```
harnesssolutionfactory/harness-manage-iacm-workspace:latest
```
### Operation modesDirect link to heading(operation-modes)

Set the `PLUGIN_SWITCH` variable to control what the plugin does.

Mode

Alias

Description

`main`

`register`

Create or update an IACM workspace with variables and configuration

`view`

N/A

Query and retrieve workspace details; supports filtering by tags and attributes

`remove`

⚠️ Delete a workspace by identifier \(destructive\)

`refactor`

Bulk-update workspace tags and source classification

### Use in Harness pipelinesDirect link to heading(use-in-harness-pipelines)

Add the plugin as a **Plugin** step in your stage. The examples below cover each operation mode.

Go to to review how Harness Plugin Steps require the scripts to support environment variables with a prefix of `PLUGIN_`. However, when referring to these variables in the Harness pipeline plugin step, you must remove the prefix. For example, `PLUGIN_HARNESS_URI` becomes `HARNESS_URI`. This accounts for the appearance of a discrepancy between the actual environment variables and the settings on the plugin step.

#### Create or update a workspaceDirect link to heading(create-or-update-a-workspace)

#### Create a workspace from a templateDirect link to heading(create-a-workspace-from-a-template)

#### Query workspaces by tagsDirect link to heading(query-workspaces-by-tags)

#### Filter workspaces by attributeDirect link to heading(filter-workspaces-by-attribute)

#### Find workspaces tagged for decommissionDirect link to heading(find-workspaces-tagged-for-decommission)

#### Delete a workspaceDirect link to heading(delete-a-workspace)

This is a destructive, irreversible operation. Double-check `PLUGIN_RESOURCE_NAME` before running.

### Settings referenceDirect link to heading(settings-reference)

#### Connection and authenticationDirect link to heading(connection-and-authentication)

Setting

Type

Required

Default

`PLUGIN_HARNESS_ENDPOINT`

String

Yes

Base URL of the Harness platform. Example: `https://app.harness.io`

`PLUGIN_HARNESS_ACCOUNT_ID`

Your Harness account identifier. Example: `uZuUmmrnT4qQRx5XF0ZtkQ`

`PLUGIN_HARNESS_PORTAL_RESOURCES`

API path to the workspace resources endpoint. Example: `iacm/api/orgs/my-org/projects/my-project/workspaces`

`PLUGIN_HARNESS_PLATFORM_KEY`

`org.hsf_platform_api_key`

Platform API key identifier used for authentication.

`PLUGIN_API_KEY`

API key for authenticating requests. Example: `pat.xxxxx.xxxxx`

#### Operation controlDirect link to heading(operation-control)

`PLUGIN_SWITCH`

No

Operation mode. One of: `main`, `view`, `remove`, `refactor`.

`PLUGIN_DEBUG`

Boolean

`false`

Set to `true` to enable verbose debug logging.

#### Workspace configurationDirect link to heading(workspace-configuration)

`PLUGIN_RESOURCE_NAME`

Workspace identifier. Example: `my-workspace`

`PLUGIN_RESOURCE_OWNER`

Team or individual that owns the workspace. Example: `platform-team`

`PLUGIN_WORKSPACE_ORG`

`Harness_Platform_Management`

Organization identifier within Harness.

`PLUGIN_WORKSPACE_PROJECT`

`Solutions_Factory`

Project identifier within the organization.

`PLUGIN_WORKSPACE_TAGS`

String \(JSON\)

`{}`

Key-value tags applied to the workspace. Used for filtering in `view` and `refactor` modes. Example: `{"source":"official","type":"infrastructure"}`

`PLUGIN_WORKSPACE_TEMPLATE_IDENTIFIER`

`skipped`

Workspace template ID. Required when provisioning from a template. Example: `base-infrastructure`

`PLUGIN_WORKSPACE_TEMPLATE_VERSION`

Version of the workspace template to use. Example: `1.0`

#### Git repository settingsDirect link to heading(git-repository-settings)

`PLUGIN_GIT_REPOSITORY_BRANCH`

Git branch to use for the workspace.

`PLUGIN_GIT_REPOSITORY_CONNECTOR`

`org.Harness_Template_Library_Repo`

Harness connector identifier for the Git repository.

`PLUGIN_GIT_REPOSITORY_NAME`

Full URL of the Git repository. Example: `https://git.harness.io/account/org/repo.git`

`PLUGIN_GIT_REPOSITORY_PATH`

Subdirectory path within the repository. Example: `workspaces/my-workspace`

#### IaC configurationDirect link to heading(iac-configuration)

`PLUGIN_IAC_PROVISIONER_TYPE`

`opentofu`

IaC provisioner to use. Accepted values: `opentofu`, `terraform`.

`PLUGIN_IAC_PROVISIONER_VERSION`

`1.8.0`

Version of the provisioner. Example: `1.10.0`

`PLUGIN_IAC_PROVIDER_CONNECTOR`

`""`

Harness connector for the IaC provider. Example: `org.hsf_solutions_factory_connector`

#### Variable managementDirect link to heading(variable-management)

`PLUGIN_RESOURCE_VARS`

`{}`

Terraform input variables passed to the workspace. Example: `{"key":"value","env":"prod"}`

`PLUGIN_RESOURCE_VARS_SECRETS`

`{}`

Terraform variables sourced from Harness secrets. Example: `{"api_key":"secret_value"}`

`PLUGIN_RESOURCE_VARS_FILES`

String \(JSON Array\)

`[]`

List of variable files to include. Example: `["terraform.tfvars","prod.tfvars"]`

`PLUGIN_RESOURCE_VARS_ENVS`

`{}`

Environment variables passed to the provisioner. Example: `{"LOG_LEVEL":"info"}`

`PLUGIN_RESOURCE_VARS_ENVS_SECRETS`

`{}`

Environment variables sourced from Harness secrets. Example: `{"API_SECRET":"secret"}`

`PLUGIN_OVERRIDES`

`{}`

Environment-specific variable overrides. Example: `{"prod":{"key":"terraform_key"}}`

`PLUGIN_SHOULD_OVERWRITE_VARIABLES`

When `true`, replaces all existing variables. When `false`, merges with existing values.

#### Advanced settingsDirect link to heading(advanced-settings)

`PLUGIN_INCLUDE_HARNESS_ENVS`

When `true`, injects standard Harness environment variables into the workspace.

`PLUGIN_IS_EPHEMERAL`

When `true`, marks the workspace as ephemeral \(short-lived, for temporary environments\).

#### Filtering and query options \(view mode\)Direct link to heading(filtering-and-query-options-view-mode)

`PLUGIN_FILTER_KEY`

Workspace attribute to filter by. Example: `identifier`, `repository_connector`

`PLUGIN_FILTER_VALUE`

Value to match against the filter key. Example: `my-workspace`

`PLUGIN_RETURN_KEY`

Workspace attribute to return in query results. Example: `identifier`

`PLUGIN_IGNORE_HSF_SYSTEM`

When `true`, excludes internal HSF system workspaces from results.
* * *

### Local developmentDirect link to heading(local-development)

#### Docker examplesDirect link to heading(docker-examples)

The plugin can be run directly with Docker for local testing.

**Create or update a workspace:**

**Query workspaces by tags:**

**Delete a workspace:**

| [Previous Overview](../../../harness-solutions-factory/use-hsf/plugins/overview.md) | [Next IDP Resource Manager Plugin](../../../harness-solutions-factory/use-hsf/plugins/harness-idp-resource-manager.md) |

Last updated 2 months ago

Was this helpful?
```
- step:
  type: Plugin
  name: Provision IACM Workspace
  identifier: provision_workspace
  description: Create or update IACM workspace with Terraform variables and configuration
  spec:
   connectorRef: <+input>
   image: harnesssolutionfactory/harness-manage-iacm-workspace:latest
   settings:
    HARNESS_ENDPOINT: <+pipeline.variables.harness_endpoint>
    HARNESS_ACCOUNT_ID: <+account.identifier>
    API_KEY: <+secrets.getValue("harness_api_key")>
    SWITCH: main
    RESOURCE_NAME: my-workspace
    RESOURCE_OWNER: platform-team
    RESOURCE_VARS: '{"harness_platform_account":"<+account.identifier>","organization_name":"my-org"}'
    RESOURCE_VARS_SECRETS: '{"api_secret":"<+secrets.getValue(\"api_secret\")>"}'
    GIT_REPOSITORY_BRANCH: main
    GIT_REPOSITORY_CONNECTOR: org.harness_template_repo
    GIT_REPOSITORY_NAME: https://git.harness.io/account/org/repo.git
    GIT_REPOSITORY_PATH: workspaces/my-workspace
    HARNESS_PORTAL_RESOURCES: iacm/api/orgs/my-org/projects/my-project/workspaces
    HARNESS_PLATFORM_KEY: org.hsf_platform_api_key
    IAC_PROVISIONER_TYPE: opentofu
    IAC_PROVISIONER_VERSION: "1.10.0"
    WORKSPACE_ORG: my-organization
    WORKSPACE_PROJECT: my-project
    WORKSPACE_TAGS: '{"source":"official","type":"infrastructure"}'
    SHOULD_OVERWRITE_VARIABLES: "false"
    INCLUDE_HARNESS_ENVS: "false"
    DEBUG: "false"
```
```
- step:
  type: Plugin
  name: Create Workspace from Template
  identifier: create_templated_workspace
  description: Create IACM workspace from a Harness workspace template
  spec:
   connectorRef: <+input>
   image: harnesssolutionfactory/harness-manage-iacm-workspace:latest
   settings:
    HARNESS_ENDPOINT: <+pipeline.variables.harness_endpoint>
    HARNESS_ACCOUNT_ID: <+account.identifier>
    API_KEY: <+secrets.getValue("harness_api_key")>
    SWITCH: main
    RESOURCE_NAME: template-workspace
    RESOURCE_OWNER: platform-team
    WORKSPACE_ORG: my-organization
    WORKSPACE_PROJECT: my-project
    WORKSPACE_TEMPLATE_IDENTIFIER: base-infrastructure
    WORKSPACE_TEMPLATE_VERSION: "1.0"
    RESOURCE_VARS: '{"environment":"production"}'
```
```
- step:
  type: Plugin
  name: Get Workspaces by Tags
  identifier: get_workspaces_by_tags
  description: Retrieve workspace identifiers filtered by tags
  spec:
   connectorRef: <+input>
   image: harnesssolutionfactory/harness-manage-iacm-workspace:latest
   settings:
    HARNESS_ENDPOINT: <+pipeline.variables.harness_endpoint>
    HARNESS_ACCOUNT_ID: <+account.identifier>
    API_KEY: <+secrets.getValue("harness_api_key")>
    SWITCH: view
    WORKSPACE_TAGS: '{"source":"official","type":"infrastructure"}'
    RETURN_KEY: identifier
    IGNORE_HSF_SYSTEM: "true"
```
```
- step:
  type: Plugin
  name: Filter Workspaces by Attribute
  identifier: filter_workspaces
  description: Query a specific workspace by identifier
  spec:
   connectorRef: <+input>
   image: harnesssolutionfactory/harness-manage-iacm-workspace:latest
   settings:
    HARNESS_ENDPOINT: <+pipeline.variables.harness_endpoint>
    HARNESS_ACCOUNT_ID: <+account.identifier>
    API_KEY: <+secrets.getValue("harness_api_key")>
    SWITCH: view
    FILTER_KEY: identifier
    FILTER_VALUE: my-workspace
    RETURN_KEY: identifier
```
```
- step:
  type: Plugin
  name: Get Workspaces for Decommission
  identifier: get_workspaces_decomm
  description: Find all workspaces marked for decommissioning
  spec:
   connectorRef: <+input>
   image: harnesssolutionfactory/harness-manage-iacm-workspace:latest
   settings:
    HARNESS_ENDPOINT: <+pipeline.variables.harness_endpoint>
    HARNESS_ACCOUNT_ID: <+account.identifier>
    API_KEY: <+secrets.getValue("harness_api_key")>
    SWITCH: view
    WORKSPACE_TAGS: '{"decommission":"true"}'
    RETURN_KEY: identifier
```
```
- step:
  type: Plugin
  name: Remove IACM Workspace
  identifier: remove_workspace
  description: Permanently delete an IACM workspace by identifier
  spec:
   connectorRef: <+input>
   image: harnesssolutionfactory/harness-manage-iacm-workspace:latest
   settings:
    HARNESS_ENDPOINT: <+pipeline.variables.harness_endpoint>
    HARNESS_ACCOUNT_ID: <+account.identifier>
    API_KEY: <+secrets.getValue("harness_api_key")>
    SWITCH: remove
    RESOURCE_NAME: workspace-to-delete
```
```
docker run --rm \

 -e PLUGIN_HARNESS_ENDPOINT=https://app.harness.io \

 -e PLUGIN_HARNESS_ACCOUNT_ID=your_account_id \

 -e PLUGIN_API_KEY=your_api_key \

 -e PLUGIN_SWITCH=main \

 -e PLUGIN_RESOURCE_NAME=my-workspace \

 -e PLUGIN_RESOURCE_OWNER=platform-team \

 -e PLUGIN_RESOURCE_VARS='{"harness_platform_account":"your_account","organization_name":"my-org"}' \

 -e PLUGIN_GIT_REPOSITORY_BRANCH=main \

 -e PLUGIN_GIT_REPOSITORY_CONNECTOR=org.harness_template_repo \

 -e PLUGIN_GIT_REPOSITORY_NAME=https://git.harness.io/account/org/repo.git \

 -e PLUGIN_GIT_REPOSITORY_PATH=workspaces/my-workspace \

 -e PLUGIN_HARNESS_PORTAL_RESOURCES=iacm/api/orgs/my-org/projects/my-project/workspaces \

 -e PLUGIN_HARNESS_PLATFORM_KEY=org.hsf_platform_api_key \

 -e PLUGIN_IAC_PROVISIONER_TYPE=opentofu \

 -e PLUGIN_IAC_PROVISIONER_VERSION=1.10.0 \

 -e PLUGIN_WORKSPACE_ORG=Harness_Platform_Management \

 -e PLUGIN_WORKSPACE_PROJECT=Solutions_Factory \

 -e PLUGIN_WORKSPACE_TAGS='{"source":"official","type":"infrastructure"}' \

 -e PLUGIN_SHOULD_OVERWRITE_VARIABLES=false \

 -e PLUGIN_SWITCH=view \

 -e PLUGIN_RETURN_KEY=identifier \

 -e PLUGIN_IGNORE_HSF_SYSTEM=true \

 -e PLUGIN_SWITCH=remove \

 -e PLUGIN_RESOURCE_NAME=workspace-to-delete \

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Manage IACM Workspace plugin provides full lifecycle management for [Harness IACM](https://app.gitbook.com/s/fhx6XzjvtJmfv5gPWZ5m/README) workspaces. Use it in your Harness pipelines to create, update, query, or delete IACM workspaces, manage variables and secrets, and perform bulk tag refactoring, all through a single, configurable plugin step.