---
title: "expressions"
path: /harness-platform/new-experience/harness-pipelines/overview/expressions.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How the v1 expression syntax differs from the Classic syntax
- The expressions available for pipelines, stages, steps, services, environments, artifacts, triggers, and more

## Key syntax changesDirect link to heading(key-syntax-changes)

Aspect

Harness Classic Experience

Harness New Experience

Expression wrapper

`${{ expression }}`

Naming convention

camelCase

snake\_case

**Migration tip**

When migrating pipelines from the Classic Experience to the New Experience, use find-and-replace to update the expression wrapper from `<+...>` to `${{ ... }}`, then update individual property names from camelCase to snake\_case. The Harness pipeline converter can handle most of these transformations automatically.

## Pipeline expressionsDirect link to heading(pipeline-expressions)

Description

`<+pipeline.identifier>`

`${{ pipeline.id }}`

`${{ pipeline.name }}`

`${{ pipeline.tags }}`

Execution ID

`${{ pipeline.execution_id }}`

Sequence ID

`<+pipeline.sequenceId>`

`${{ pipeline.seq_id }}`

Resumed Execution ID

`<+pipeline.resumedExecutionId>`

`${{ pipeline.resume_execution_id }}`

Execution Mode

`${{ pipeline.execution_mode }}`

Start Time \(ms\)

`<+pipeline.startTs>`

`${{ pipeline.started_at }}`

Selected Stages

`${{ pipeline.selected_stages }}`

Delegate Selectors

`${{ pipeline.delegate_selectors }}`

Store Type

`${{ pipeline.store_type }}`

Repository

`${{ pipeline.repo }}`

Branch

`${{ pipeline.branch }}`

Org Identifier

`<pipeline.orgIdentifier>`

`${{ pipeline.org_id }}`

Triggered By Name

`${{ pipeline.triggered_by.name }}`

Triggered By Email

`${{ pipeline.triggered_by.email }}`

Step Status \(cross-stage\)

`<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.status>`

`${{ pipeline.stages.stage_id.execution.step.status }}`
* * *

## Stage expressionsDirect link to heading(stage-expressions)

`<+stage.identifier>`

`${{ stage.id }}`

`${{ stage.name }}`

`${{ stage.description }}`

`${{ stage.tags }}`

`${{ stage.execution.id }}`

Stage Start Time

`<+stage.startTs>`

`${{ stage.started_at }}`

Output Hosts

`${{ stage.output.hosts }}`

Execution URL

`${{ stage.execution_url }}`

`${{ stage.delegate_selectors }}`
* * *

## Step expressionsDirect link to heading(step-expressions)

`<+step.identifier>`

`${{ step.id }}`

`${{ step.name }}`

`${{ step.execution.id }}`

Step Start Time

`<+step.startTs>`

`${{ step.started_at }}`

`${{ step.execution_url }}`
* * *

## Step group expressionsDirect link to heading(step-group-expressions)

`<+stepGroup.identifier>`

`${{ step_group.id }}`

`${{ step_group.name }}`

`<+stepGroup.variables>`

`${{ group.steps.variables.var_name }}`
* * *

## Service expressionsDirect link to heading(service-expressions)

`<+service.identifier>`

`${{ service.id }}`

`${{ service.name }}`

`${{ service.description }}`

`${{ service.type }}`

`${{ service.tags }}`

`${{ service.git_branch }}`

Service Variables

`<+serviceVariables.VARIABLE_NAME>`

`${{ service.variables.<var_name> }}`

Service Variable Overrides

`<+serviceVariableOverrides.VARIABLE_NAME>`

`${{ service.variables_override.<var_name> }}`
* * *

## Environment expressionsDirect link to heading(environment-expressions)

Environment Identifier

`<+env.identifier>`

`${{ environment.id }}`

`<+env.name>`

`${{ environment.name }}`

`<+env.description>`

`${{ environment.description }}`

`<+env.type>`

`${{ environment.type }}`
* * *

## Infrastructure expressionsDirect link to heading(infrastructure-expressions)

Infrastructure Identifier

`<+infra.infraIdentifier>`

`${{ infrastructure.id }}`

`<+infra.name>`

`${{ infrastructure.name }}`

Connector Ref

`<+infra.connectorRef>`

`${{ infrastructure.connector_ref }}`

Namespace

`<+infra.namespace>`

`${{ infrastructure.namespace }}`

Release Name

`<+infra.releaseName>`

`${{ infrastructure.release_name }}`
* * *

## Artifact expressionsDirect link to heading(artifact-expressions)

Primary Artifact Tag

`<+artifacts.primary.tag>`

`${{ artifact.tag }}`

Primary Artifact Image

`<+artifacts.primary.image>`

`${{ artifact.image }}`

Primary Artifact Image Path

`<+artifacts.primary.imagePath>`

`${{ artifact.image_path }}`

`<+artifacts.primary.digest>`

`${{ artifact.digest }}`

`<+artifacts.primary.type>`

`${{ artifact.type }}`

`<+artifacts.primary.connectorRef>`

`${{ artifact.connector_ref }}`

`<+artifacts.primary.metadata>`

`${{ artifact.metadata }}`

Artifact Label

`<+artifacts.primary.label.get("key")>`

`${{ artifact.label.key }}`

Artifact SHA

`<+artifacts.primary.metadata.SHA>`

`${{ artifacts.SHA }}`

Artifact SHAV2

`<+artifacts.primary.metadata.SHAV2>`

`${{ artifacts.SHAV2 }}`

Image Pull Secret

`<+artifacts.primary.imagePullSecret>`

`${{ artifacts.image_pull_secret }}`

Docker Config JSON Secret

`<+artifacts.primary.dockerConfigJsonSecret>`

`${{ artifacts.docker_config_json_secret }}`

`<+rollbackArtifact.metadata.image>`

`${{ rollback.artifact.image }}`
* * *

## Sidecar expressionsDirect link to heading(sidecar-expressions)

Sidecar Tag

`<+artifacts.sidecars.sidecarId.tag>`

`${{ sidecars.sidecarId.tag }}`

Sidecar Image

`<+artifacts.sidecars.sidecarId.image>`

`${{ sidecars.sidecarId.image }}`

Sidecar Image Path

`<+artifacts.sidecars.sidecarId.imagePath>`

`${{ sidecars.sidecarId.image_path }}`

Sidecar Connector Ref

`<+artifacts.sidecars.SIDECAR_ID.connectorRef>`

`${{ sidecar.<sidecar_name>.connector_id }}`

Sidecar Type

`<+artifacts.sidecars.SIDECAR_ID.type>`

`${{ sidecar.<sidecar_name>.type }}`
* * *

## Manifest expressionsDirect link to heading(manifest-expressions)

Manifest Identifier

`<+manifests.MANIFEST_ID.identifier>`

`${{ manifests.MANIFEST_ID.id }}`

Manifest Type

`${{ manifests.MANIFEST_ID.type }}`

Manifest Store

`${{ manifests.MANIFEST_ID.store }}`

Manifest Commit ID

`${{ manifests.MANIFEST_ID.commit_id }}`

Manifest Branch

`${{ manifests.MANIFEST_ID.branch }}`

Helm Chart Name

`<+manifests.MANIFEST_ID.helm.name>`

`${{ manifest.name }}`

Helm Chart Description

`<+manifests.MANIFEST_ID.helm.description>`

`${{ manifest.description }}`

Helm Chart Version

`<+manifests.MANIFEST_ID.helm.version>`

`${{ manifest.version }}`

Helm API Version

`<+manifests.MANIFEST_ID.helm.apiVersion>`

`${{ manifest.api_version }}`

Helm App Version

`<+manifests.MANIFEST_ID.helm.appVersion>`

`${{ manifest.app_version }}`

Helm Kube Version

`<+manifests.MANIFEST_ID.helm.kubeVersion>`

`${{ manifest.kube_version }}`

Helm Chart URL

`<+manifests.MANIFEST_ID.helm.metadata.url>`

`${{ manifest.chart_url }}`

Helm Base Path

`<+manifests.MANIFEST_ID.helm.metadata.basePath>`

`${{ manifest.base_path }}`

Helm Bucket Name

`<+manifests.MANIFEST_ID.helm.metadata.bucketName>`

`${{ manifest.bucket_name }}`
* * *

## Config file expressionsDirect link to heading(config-file-expressions)

Config File Content \(as string\)

`<+configFiles.getAsString("CONFIG_ID")>`

`${{ files.CONFIG_ID.content }}`

Config File Content \(base64\)

`<+configFiles.getAsBase64("CONFIG_ID")>`

`${{ files.CONFIG_ID.base64 }}`
* * *

## Secret expressionsDirect link to heading(secret-expressions)

Secret by Identifier

`<+secrets.getValue("secretId")>`

`${{ secrets.secretId }}`
* * *

## Trigger expressionsDirect link to heading(trigger-expressions)

`${{ trigger.type }}`

`<+trigger.sourceType>`

`${{ trigger.source }}`

`${{ trigger.event }}`

`${{ trigger.payload }}`

PR Number

`<+trigger.prNumber>`

`${{ trigger.pull_request.id }}`

PR Title

`<+trigger.prTitle>`

`${{ trigger.pull_request.title }}`

Source Branch

`<+trigger.sourceBranch>`

`${{ trigger.pull_request.source_branch }}`

Target Branch

`<+trigger.targetBranch>`

`${{ trigger.pull_request.target_branch }}`

Git User

`<+trigger.gitUser>`

`${{ trigger.git.author_name }}`

Commit SHA

`${{ trigger.commit.sha }}`

Artifact Build

`${{ trigger.artifact.build }}`

Artifact Source Connector

`<+trigger.artifact.source.connectorRef>`

`${{ trigger.artifact.source.connector.id }}`

Artifact Source Image Path

`${{ trigger.artifact.source.image_path }}`
* * *

## Codebase expressionsDirect link to heading(codebase-expressions)

`${{ codebase.branch }}`

Tag

`${{ codebase.tag }}`

Build Type

`${{ codebase.build.type }}`

`<+codebase.commitSha>`

`${{ codebase.sha }}`

Short Commit SHA

`<+codebase.shortCommitSha>`

`${{ codebase.short_sha }}`

Commit Message

`${{ codebase.commit_message }}`

Commit Ref

`${{ codebase.commit_ref }}`

Repo URL

`${{ codebase.repo_url }}`

`${{ codebase.source_branch }}`

`${{ codebase.target_branch }}`

`<+codebase.prNumber>`

`${{ codebase.pull_request.id }}`

`<+codebase.prTitle>`

`${{ codebase.pull_request.title }}`

PR Body

`${{ codebase.pull_request_body }}`

PR Link

`${{ codebase.pull_request_link }}`

State

`${{ codebase.state }}`

`<+codebase.gitUser>`

`${{ codebase.author_name }}`

Git User Email

`<+codebase.gitUserEmail>`

`${{ codebase.author_email }}`

Git User Avatar

`<+codebase.gitUserAvatar>`

`${{ codebase.author_avatar }}`

Git User ID

`${{ codebase.git_user_id }}`

Base Commit SHA

`<+codebase.baseCommitSha>`

`${{ codebase.base_sha }}`

Merge Commit SHA

`${{ codebase.merge_sha }}`
* * *

## Variable expressionsDirect link to heading(variable-expressions)

Pipeline Variable

`<+pipeline.variables.VAR>`

`${{ inputs.VAR }}`

Stage Variable

`<+stage.variables.VAR>`

`${{ stage.inputs.VAR }}`

Step Output

`<+pipeline.stages.STAGE.spec.execution.steps.STEP.output.VAR>`

`${{ steps.STEP.outputs.VAR }}`

Stage Output

`<+pipeline.stages.STAGE.output.VAR>`

`${{ stages.STAGE.outputs.VAR }}`

Account Variable

`<+variable.account.VARIABLE_NAME>`

`${{ variable.account.var_name }}`

Org Variable

`<+variable.org.VARIABLE_NAME>`

`${{ variable.org.var_name }}`

Project Variable

`<+variable.VARIABLE_NAME>`

`${{ variable.var_name }}`

## Next stepsDirect link to heading(next-steps)
- Go to [Inputs and variables](../../../../harness-platform/new-experience/harness-pipelines/overview/overview/inputs-and-outputs/inputs.md) to define inputs and outputs.
- Go to [Pipeline YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/yaml-reference.md) to review the pipeline schema.
- Go to [Stage YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/overview/stages.md) to use expressions in stage conditions.

| [Previous Pipeline YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/yaml-reference.md) | [Next Authentication](../../../../harness-platform/new-experience/harness-platform-resources/authentication.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide provides a comprehensive mapping of built-in expressions between Harness Classic Experience and Harness New Experience \(Unified Pipeline\). Use this reference when migrating your pipelines to the new expression syntax.