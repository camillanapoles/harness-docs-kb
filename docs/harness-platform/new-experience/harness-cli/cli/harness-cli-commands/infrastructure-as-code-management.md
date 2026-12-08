---
title: "infrastructure-as-code-management"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/infrastructure-as-code-management.md
depth: 5
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- List and filter workspaces across your project.
- Inspect workspace configuration, state, and execution history.
- Run a remote Terraform or OpenTofu plan from the command line.
- Browse Ansible hosts, inventories, and playbooks.
- Browse the Terraform modules and providers published to the IaCM registry.

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** For setup steps, see [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md).
- **Project scope configured:** IaCM resources are project-scoped and require `--org` and `--project`. Set them in your profile or pass them on each command.
- **Workspace exists:** Operations run against existing workspaces. Create workspaces through the Harness UI or API before you run CLI operations.

Workspace `create`, `update`, and `delete` commands are planned for Harness CLI v3.1. Until then, provision workspaces through the Harness UI or the REST API. Once a workspace exists, you can drive it fully from the CLI.

## WorkspacesDirect link to heading(workspaces)

A workspace represents a single Terraform or OpenTofu root module along with its state, variables, and connected source repository. Workspaces track the lifecycle of your infrastructure from initial creation through updates and eventual destruction. Each workspace belongs to a project and maintains its own execution history.

### List workspacesDirect link to heading(list-workspaces)

View all workspaces in your current project to see what infrastructure is managed and the current state of each workspace.

### Get workspace detailsDirect link to heading(get-workspace-details)

Retrieve the full configuration for a workspace, including its connected repository, variable sets, provider versions, and last execution status.

## Run a remote planDirect link to heading(run-a-remote-plan)

Execute a remote Terraform or OpenTofu plan on a workspace. The CLI streams execution output in real time and exits with the operation status code \(0 for success, 1 for failure\). Use a plan to validate your configuration and review proposed infrastructure changes before you commit them.

If a `.harness/workspace.yaml` file is present in the current directory, the CLI reads the workspace from that file and you can omit the identifier:

Narrow or force the plan with these flags:
- `--target`: Restricts the plan to specific resource addresses.
- `--replace`: Forces replacement of the given resource addresses.
- `--force`: Runs the plan without the interactive confirmation prompt.

## Ansible hosts, inventories, and playbooksDirect link to heading(ansible-hosts-inventories-and-playbooks)

IaCM tracks the Ansible hosts, inventories, and playbooks in your project. These resources are read-only in the CLI.

### List and get hostsDirect link to heading(list-and-get-hosts)

Filter hosts by name, by the inventory they belong to, or by their current status.

### List and get inventoriesDirect link to heading(list-and-get-inventories)

### List and get playbooksDirect link to heading(list-and-get-playbooks)

## Module and provider registriesDirect link to heading(module-and-provider-registries)

IaCM provides a private registry for the Terraform and OpenTofu modules and the Terraform providers that your teams consume. Both resources are read-only in the CLI.

### List and get registry modulesDirect link to heading(list-and-get-registry-modules)

### List and get providersDirect link to heading(list-and-get-providers)

## Common workflowsDirect link to heading(common-workflows)

### List all workspaces in JSON for scriptingDirect link to heading(list-all-workspaces-in-json-for-scripting)

Export workspace data for use in CI pipelines, reports, or automation scripts.

### Check workspace status across multiple projectsDirect link to heading(check-workspace-status-across-multiple-projects)

Combine the command with scope flags to audit workspaces in different projects.

### Plan from a checked-out repositoryDirect link to heading(plan-from-a-checked-out-repository)

Run the plan from the directory that holds your `.harness/workspace.yaml` file so that CI jobs do not need to hard-code a workspace identifier.

## Related articlesDirect link to heading(related-articles)
- [Continuous Delivery](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md): Manage pipelines and deployment resources.
- [Platform](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md): Manage account resources, connectors, and secrets.

| [Previous Artifact Registry](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/artifact-registry.md) | [Next Code Repository](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/code-repository.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness list workspace
harness list workspace --all --format json
harness list workspace --search "<search_term>"
harness list workspace --columns "name,id,status,lastRun"
```
```bash
harness get workspace <workspace_id>
harness get workspace <workspace_id> --format json
```
```
harness execute workspace <workspace_id>
```
```
harness execute workspace
```
```bash
harness execute workspace <workspace_id> --target <resource_address>
harness execute workspace <workspace_id> --replace <resource_address>
harness execute workspace <workspace_id> --force
```
```bash
harness list host
harness list host --search "<search_term>"
harness list host --inventory <inventory_id>
harness list host --status <status>
harness get host <host_id>
```
```bash
harness list inventory
harness list inventory --all --format json
harness get inventory <inventory_id>
```
```bash
harness list playbook
harness list playbook --all --format json
harness get playbook <playbook_id>
```
```bash
harness list registry_module
harness list registry_module --all --format json
harness get registry_module <module_id>
```
```bash
harness list provider
harness list provider --all --format json
harness get provider <provider_id>
```
```bash
harness list workspace --all --format jsonl | jq -r '.identifier'
```
```bash
harness list workspace --org <org_id> --project <project_id>
```
```bash
cd <repository_directory>
harness execute workspace --force
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to manage the Infrastructure as Code Management module, including Terraform and OpenTofu workspaces, Ansible hosts, inventories, playbooks, and the module and provider registries.

Infrastructure as Code Management \(IaCM\) in Harness provisions and manages cloud infrastructure through Terraform and OpenTofu. IaCM also tracks Ansible inventories and playbooks, and provides a private Terraform module and provider registry. The CLI lets you list workspaces, inspect their current status, run remote plans, and browse your Ansible and registry inventory without opening the Harness UI.

This page covers all Infrastructure as Code Management resources and actions available in the CLI.