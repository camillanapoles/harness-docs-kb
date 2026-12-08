---
title: "terraform-provider-workspace-data-sources"
path: /infrastructure-as-code-management/platform/platform-integrations/terraform-provider-workspace-data-sources.md
depth: 3
in_degree: 1
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Which workspace data sources the Harness provider offers
- How to read a single workspace, including its tags
- How to list workspaces in a project and what the list can filter on
- How to read the outputs of a workspace
* * *

## Available data sourcesDirect link to heading(available-data-sources)

Data source

Use it to

`harness_platform_workspace`

Read the configuration and metadata of one workspace, including its tags.

`harness_platform_workspaces`

List workspaces in an organization and project.

`harness_platform_workspace_output`

Read the outputs of a workspace.

The provider requires a Harness account ID and API key. To configure the provider, go to .
* * *

## Read a workspaceDirect link to heading(read-a-workspace)

Use `harness_platform_workspace` with the workspace identifier and its organization and project:

The data source returns the workspace configuration, including `name`, `description`, `tags`, `provisioner_type`, `provisioner_version`, `provider_connector`, `repository`, `repository_connector`, `repository_branch`, `repository_path`, `environment_variable`, `terraform_variable`, `variable_sets`, and `default_pipelines`. `tags` is a set of strings. `environment_variable` and `terraform_variable` are blocks.
* * *

## List workspacesDirect link to heading(list-workspaces)

Use `harness_platform_workspaces` to list the workspaces in an organization and project. You can narrow the list with `search_term`, which matches part of the workspace name.

The data source returns `identifiers`, a list of workspace identifiers, and `workspaces`, a list of objects. Each object includes `name`, `identifier`, `description`, and `status`.

**Limitations**

`harness_platform_workspaces` does not filter by tag, and the workspaces it returns do not include tags. To read the tags of one workspace, use `harness_platform_workspace`.
* * *

## Read workspace outputsDirect link to heading(read-workspace-outputs)

Use `harness_platform_workspace_output` to read the outputs of a workspace directly, instead of configuring a `terraform_remote_state` data source against the workspace HTTP backend.

The data source returns `outputs` as a list of objects with `name`, `value`, and `sensitive`, not as a map keyed by output name. Go to the [Terraform Registry documentation](https://registry.terraform.io/providers/harness/harness/latest/docs/data-sources/platform_workspace_output) for the object structure, and use a `for` expression to build a map if you need to look an output up by name.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Reference workspace outputs](../../../infrastructure-as-code-management/platform/workspaces/reference-workspace-outputs.md) to learn other ways to consume the outputs of a workspace.
- Go to [Create a workspace](../../../infrastructure-as-code-management/platform/workspaces/create-workspace.md) to create a workspace in the Harness UI.

| [Previous Self-Managed Platform \(SMP\)](../../../infrastructure-as-code-management/platform/platform-integrations/smp.md) | [Next Delegate](../../../infrastructure-as-code-management/platform/platform-integrations/delegate.md) |

Last updated 25 days ago

Was this helpful?
```
data "harness_platform_workspace" "network" {
 identifier = "network_core"
 org_id   = "default"
 project_id = "platform"
}

output "network_repository_branch" {
 value = data.harness_platform_workspace.network.repository_branch
}

output "network_tags" {
 value = data.harness_platform_workspace.network.tags
}
```
```
data "harness_platform_workspaces" "network" {
 org_id   = "default"
 project_id = "platform"
 search_term = "network"
}
```
```
data "harness_platform_workspace_output" "network" {
 identifier = "network_core"
 org_id   = "default"
 project_id = "platform"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness Terraform provider includes data sources that read IaCM workspaces from your Terraform or OpenTofu configuration. Use them to look up workspace metadata, tags, and outputs without hard-coding values, for example when one workspace consumes the outputs of another.

Go to the [Harness provider documentation](https://registry.terraform.io/providers/harness/harness/latest/docs) on the Terraform Registry for the complete argument and attribute reference of each data source.