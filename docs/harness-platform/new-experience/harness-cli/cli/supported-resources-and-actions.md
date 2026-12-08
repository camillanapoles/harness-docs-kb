---
title: "supported-resources-and-actions"
path: /harness-platform/new-experience/harness-cli/cli/supported-resources-and-actions.md
depth: 4
in_degree: 7
out_degree: 14
images_b64: 0
---
## What you will learnDirect link to heading(what-you-will-learn)

By the end of this page, you will know:
- Which resources are available in each CLI module.
- Which actions each resource supports \(`list`, `get`, `create`, `update`, `delete`, `execute`, `push`, and `pull`\).
- Which resources support multi-level scoping through the `--level` flag.
- How to interpret the create and update behavior types shown in the matrix.

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) for setup steps.
- **Interactive alternative:** Run `harness list noun --matrix` in your terminal to view the same information directly from your installed CLI version.

### Matrix legendDirect link to heading(matrix-legend)

Symbol

Meaning

`✓`

Action is supported

`—`

Action is not supported

`L`

Supports the `--level` flag for multi-scope resources \(account, organization, or project\)

`S`

Set-fields: Creates a resource using `--set key=value` or positional arguments

`GTP`

Get-then-put: Updates a resource by fetching the current state, applying `--set` or `--del` changes, and saving the result

`Y`

YAML-native: Manages a resource through YAML files using `--file` or `-f`

All `list` actions support pagination flags \(`--limit`, `--offset`, `--all`, and `--count`\) by default.

### PlatformDirect link to heading(platform)

The Platform module manages the Harness account hierarchy, role-based access control, connectors, secrets, delegates, and related administrative resources. These foundational resources are used throughout the Harness platform.

Go to [Platform commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md) for examples and detailed usage information.

Resource

list

get

create

update

delete

execute

`account`

—

✓

—

—

—

—

`organization`

✓

✓

✓

—

`project`

✓

✓

—

`user`

✓

—

—

—

—

`user_group`

✓

—

—

—

—

`service_account`

✓

—

—

—

—

`role`

✓

—

—

—

—

`role_assignment`

✓

—

—

—

—

`resource_group`

✓

—

—

—

—

`permission`

✓

✓

—

—

—

—

`connector`

✓

✓

✓

`delegate`

✓

—

—

—

—

`delegate_token`

✓

—

✓

—

✓

—

`secret`

✓

✓

—

`setting`

✓

—

—

—

—

`entity_usage`

✓

—

—

—

—

—

### Continuous DeliveryDirect link to heading(continuous-delivery)

The Continuous Delivery module manages pipelines, executions, triggers, templates, freeze windows, services, environments, infrastructure definitions, and service overrides.

Go to [Continuous Delivery commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md) for examples and detailed usage information.

`pipeline`

✓

✓

✓

`pipeline:dynamic`

—

—

—

—

—

✓

`pipeline:input_set`

—

—

—

—

—

✓

`pipeline:summary`

—

✓

—

—

—

—

`pipeline_v1`

✓

✓

—

—

—

—

`execution`

✓

✓

—

—

—

—

`execution_step`

✓

—

—

—

—

—

`execution_log`

✓

✓

—

—

—

—

`execution:abort`

—

—

—

—

—

✓

`execution:retry`

—

—

—

—

—

✓

`execution:retry_history`

—

✓

—

—

—

—

`trigger`

✓

✓

✓

—

`input_set`

✓

✓

✓

—

`runtime_input_template`

—

✓

—

—

—

—

`approval_instance`

✓

✓

—

—

—

—

`approval_instance:approve`

—

—

—

—

—

✓

`approval_instance:reject`

—

—

—

—

—

✓

`template`

✓

✓

—

—

—

`template_version`

✓

✓

—

✓

—

`template_version:set-stable`

—

—

—

✓

—

—

`freeze_window`

✓

—

—

—

—

`global_freeze`

—

✓

—

—

—

—

`service`

✓

✓

✓

—

`environment`

✓

✓

✓

—

`infrastructure`

✓

✓

✓

—

`service_override`

✓

✓

✓

—

### Artifact RegistryDirect link to heading(artifact-registry)

The Artifact Registry module manages registries, artifacts, artifact versions, and metadata. It also provides specialized `push`, `pull`, and `execute` operations.

Go to [Artifact Registry commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/artifact-registry.md) for examples and detailed usage information.

push

pull

`registry`

✓

✓

—

✓

✓

—

—

`registry:firewall_scan`

—

—

—

—

—

✓

—

—

`registry:migrate`

—

—

—

—

—

✓

—

—

`registry_metadata`

—

✓

—

—

—

—

—

`artifact`

✓

✓

—

—

✓

✓

Multiple

✓

`artifact:bulk`

—

—

—

—

✓

—

—

—

`artifact_metadata`

—

✓

—

—

—

—

—

`artifact_version`

✓

✓

—

—

✓

✓

—

—

`artifact_version:copy`

—

—

—

—

—

✓

—

—

`artifact_version:firewall_scan`

—

—

—

—

—

✓

—

—

`artifact_version_metadata`

—

✓

—

—

—

—

—

`artifact:download`

—

—

—

—

—

✓

—

—

`artifact_file`

✓

—

—

—

—

—

—

—

The `push` column reads `Multiple` for `artifact` because each package format has its own qualified noun. The 18 supported formats are `artifact:generic`, `artifact:maven`, `artifact:npm`, `artifact:python`, `artifact:nuget`, `artifact:rpm`, `artifact:cargo`, `artifact:go`, `artifact:conda`, `artifact:dart`, `artifact:composer`, `artifact:ruby`, `artifact:swift`, `artifact:puppet`, `artifact:debian`, `artifact:conan`, `artifact:helm`, and `artifact:docker`.

The `execute` column on `artifact` covers the five package-manager install helpers: `artifact:npm_install`, `artifact:npm_ci`, `artifact:pip_install`, `artifact:mvn_install`, and `artifact:dotnet_restore`.

`harness configure registry` is a registry-level action that writes local package-manager client configuration. It does not map to one of the columns above.

### Infrastructure as Code ManagementDirect link to heading(infrastructure-as-code-management)

The Infrastructure as Code Management module manages Terraform and OpenTofu workspaces, Ansible hosts, inventories, and playbooks, and the module and provider registries.

Go to [Infrastructure as Code Management commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/infrastructure-as-code-management.md) for examples and detailed usage information.

`workspace`

✓

✓

✓

`host`

✓

✓

—

`inventory`

✓

✓

—

`playbook`

✓

✓

—

`registry_module`

✓

✓

—

`provider`

✓

✓

—

Workspace `create`, `update`, and `delete` commands are planned for Harness CLI v3.1.

### Code RepositoryDirect link to heading(code-repository)

The Code Repository module manages repositories, pull requests, reviewers and codeowners, AI review insights, branches, commits, tags, comments, and status checks.

Go to [Code Repository commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/code-repository.md) for examples and detailed usage information.

`repository`

✓

✓

—

`pr`

✓

✓

—

—

`pr:mine`

✓

—

—

—

—

—

`pr:review_pending`

✓

—

—

—

—

—

`pr:merge`

—

—

—

—

—

✓

`pr:close`

—

—

—

—

—

✓

`pr:review`

—

—

—

—

—

✓

`pr:insight`

—

✓

—

—

—

—

`pr:review_group`

—

✓

—

—

—

—

`pr_suggested_reviewer`

✓

—

—

—

—

—

`pr_suggested_label`

✓

—

—

—

—

—

`pr_success_criterion`

✓

—

—

—

—

—

`code_principal`

✓

—

—

—

—

—

`pr_reviewer`

✓

—

✓

—

✓

—

`pr_codeowner`

✓

—

—

—

—

—

`branch`

✓

✓

—

✓

—

`commit`

✓

✓

—

—

—

—

`pr_commit`

✓

—

—

—

—

—

`tag`

✓

—

—

✓

—

`pr_activity`

✓

—

—

—

—

—

`pr_comment`

✓

—

✓

—

`pr_check`

✓

—

—

—

—

—

`pr_check:log`

—

✓

—

—

—

—

`commit_check`

✓

—

—

—

—

—

`repo_label`

✓

—

✓

—

`pr_label`

✓

—

—

—

—

—

`repo_settings:aicr`

—

✓

—

—

`repo_settings:general`

—

✓

—

—

—

—

### GitOpsDirect link to heading(gitops)

The GitOps module manages Argo CD-backed agents, applications, destination clusters, source repositories, and ApplicationSets.

Go to [GitOps commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/gitops.md) for examples and detailed usage information.

`gitops_agent`

✓

✓

—

✓

✓

`gitops_agent:install`

—

—

—

—

—

✓

`gitops_application`

✓

✓

✓

✓

`gitops_application:sync`

—

—

—

—

—

✓

`gitops_application:refresh`

—

—

—

—

—

✓

`gitops_cluster`

✓

✓

✓

—

`gitops_repository`

✓

✓

✓

—

`gitops_application_set`

✓

✓

✓

—

### Harness Worker AgentsDirect link to heading(harness-worker-agents)

Harness Worker Agents are Harness-managed automation workers. The `agent` noun lives in the `platform` module.

Go to [Worker Agent commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/harness-worker-agents.md) for examples and detailed usage information.

`agent`

✓

✓

—

### GovernanceDirect link to heading(governance)

The Governance module manages OPA-based policies, policy sets, and policy evaluations.

Go to [Governance commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/governance.md) for examples and detailed usage information.

`policy`

✓

✓

✓

`policy_set`

✓

✓

✓

`policy_evaluation`

✓

—

—

—

—

### AuditDirect link to heading(audit)

The Audit module provides read-only access to audit events across the Harness platform.

Go to [Audit commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/audit.md) for examples and detailed usage information.

`audit_event`

✓

✓

### Resilience TestingDirect link to heading(resilience-testing)

The Resilience Testing module manages load tests defined against your services, including JMeter, Locust, and k6 tools. A loadtest is a reusable definition; run it with `execute loadtest <id> --follow` to start a run and stream output until it finishes.

Go to [Resilience Testing commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/resilience-testing.md) for examples and detailed usage information.

`loadtest`

✓

✓

✓

✓

`loadtest:from_json`

—

—

—

—

—

`loadtest:from_template`

—

—

—

—

—

`loadtest:variables`

✓

—

—

—

—

—

`loadtest:sync`

—

—

—

—

—

✓

`loadtest_run`

✓

✓

—

—

—

`loadtest_run:stop`

—

—

—

—

—

✓

`loadtest_run:rerun`

—

—

—

—

—

✓

`loadtest_run:summary`

—

✓

—

—

—

—

`loadtest_run:metrics`

✓

—

—

—

—

—

`loadtest_run:graph`

✓

—

—

—

—

—

`loadtest_run:requests`

✓

—

—

—

—

—

`loadtest_run:endpoints`

✓

—

—

—

—

—

`loadtest_script`

—

✓

—

—

—

`loadtest_script:revisions`

✓

—

—

—

—

—

`loadtest_script:revision`

—

✓

—

—

—

—

`loadtest_template`

✓

✓

✓

—

`loadtest_template:variables`

✓

—

—

—

—

—

`loadtest_template:yaml`

—

✓

—

—

—

—

`loadtest_template_revision`

✓

✓

—

✓

—

`composite_loadtest`

✓

—

—

—

—

`loadtest_usage`

✓

✓

—

—

—

—

`loadtest_usage:report`

—

✓

—

—

—

—

### Knowledge GraphDirect link to heading(knowledge-graph)

The Knowledge Graph module provides a queryable graph of Harness entities via the Harness Query Language \(HQL\). Use `execute hql:run` to query the graph and `execute hql:explain` to inspect query plans before running them.

Go to [Knowledge Graph commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/knowledge-graph.md) for examples and detailed usage information.

`kg:type`

✓

✓

—

`kg:queryable_type`

✓

—

—

`kg:related_type`

✓

—

—

`kg:connection`

✓

—

—

`hql:run`

—

—

✓

`hql:validate`

—

—

✓

`hql:explain`

—

—

✓

`hql:grammar`

—

—

✓

### Feature Management & ExperimentationDirect link to heading(feature-management-and-experimentation)

The FME module manages feature flags, segments, metrics, and their per-environment definitions. Segments require `--segment-type`, and `--env` takes the environment ID, not the name. The `change_request` resource requires CLI v3.10.0 or later.

Go to [FME commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/fme.md) for examples and detailed usage information.

`feature_flag` \(`ff`\)

✓

✓

✓

—

`feature_flag:archive`

—

—

—

—

—

✓

`feature_flag:unarchive`

—

—

—

—

—

✓

`feature_flag:definition`

✓

✓

✓

✓

—

`feature_flag:kill`

—

—

—

—

—

✓

`feature_flag:restore`

—

—

—

—

—

✓

`feature_flag:reallocate`

—

—

—

—

—

✓

`fme_environment`

✓

✓

✓

—

`segment` \(`seg`\)

✓

✓

✓

—

`segment:definition`

✓

✓

✓

✓

—

`metric`

✓

✓

✓

—

`event_type`

✓

✓

—

—

—

—

`traffic_type`

✓

—

—

—

—

—

`rollout_status`

✓

—

—

—

—

—

`change_request`

✓

—

—

—

—

—

### TroubleshootingDirect link to heading(troubleshooting)
- **A resource shows**`—`**for an action you expect to work:** The matrix reflects what the CLI currently supports; an action marked `—` is not implemented for that resource.
- **A**`create`**or**`update`**command fails even though the matrix shows**`S`**,**`GTP`**, or**`Y`**support:** Confirm you are using the expected input method for that resource \(`--set key=value`, a get-then-put flow, or a `--file`/`-f` YAML payload\), since each resource supports only the method shown in its column.
- **A resource you expect to find is missing from this matrix:** Run `harness list noun --matrix` from your installed CLI to confirm the resource and action set available in your current CLI version, since the matrix can lag a new CLI release.

### Related articlesDirect link to heading(related-articles)

These pages provide further reference material for working with the Harness CLI:
- [Global flags and output](../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md): Review shared flags, output formats, filtering, and pagination.
- [Platform commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md): Manage accounts, RBAC, connectors, and secrets.
- [Continuous Delivery commands](../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md): Run pipeline and deployment workflows.

| [Previous Authenticate the Harness CLI](../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) | [Next Global flags and output formats](../../../../harness-platform/new-experience/harness-cli/cli/global-flags-and-output-formats.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A complete matrix of every resource the Harness CLI supports and which actions are available on each one.

This page provides a reference matrix of all resources supported by the Harness CLI and the actions available for each resource. Use it to verify whether a specific operation is supported before building scripts, integrations, or automation workflows.

For detailed examples, flags, and usage information, go to the module-specific pages linked throughout this guide.