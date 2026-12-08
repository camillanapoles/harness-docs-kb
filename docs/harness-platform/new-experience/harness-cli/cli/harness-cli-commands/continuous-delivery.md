---
title: "continuous-delivery"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md
depth: 5
in_degree: 9
out_degree: 6
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- List, create, update, and delete pipeline definitions as YAML.
- Execute a pipeline with runtime inputs, input sets, or YAML files.
- Abort and retry executions, and review retry history.
- Track execution status and retrieve step-level logs.
- Create, update, and delete triggers, input sets, templates, and template versions.
- Approve or reject a waiting approval instance.
- Work with freeze windows and the global freeze status.
- Create and manage services, environments, infrastructure definitions, and service overrides.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** For setup steps, see [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md).
- **Project scope configured:** Pipelines and Continuous Delivery resources require `--org` and `--project`. Set them in your profile with `harness auth setscope` or pass them on each command.
* * *

## PipelinesDirect link to heading(pipelines)

A pipeline is a YAML-defined sequence of stages and steps that orchestrates your CI/CD workflow. The CLI manages pipelines as YAML files, so you can round-trip definitions between the API and your local file system for version control and code review.

### List pipelinesDirect link to heading(list-pipelines)

### Get a pipelineDirect link to heading(get-a-pipeline)

Returns the full YAML definition. Use `--format json` to convert the definition to JSON, and `--raw` to return the full API envelope.

For a lightweight overview without the full YAML body:

### Create a pipelineDirect link to heading(create-a-pipeline)

The CLI reads the identifier and metadata from the YAML body:

To create a Git-backed pipeline instead of an inline one, pass the Git connector, repository, and file path:

### Update a pipelineDirect link to heading(update-a-pipeline)

Fetch the YAML, edit locally, and push it back:

### Delete a pipelineDirect link to heading(delete-a-pipeline)

### Work with v1-schema pipelinesDirect link to heading(work-with-v1-schema-pipelines)

The `pipeline_v1` noun provides read-only access to v1-schema pipelines for legacy API compatibility.
* * *

## Execute a pipelineDirect link to heading(execute-a-pipeline)

Running a pipeline starts the defined stages, streams progress to your terminal, and exits with the pipeline's terminal status \(0 for success, 1 for failure\).

### Run directlyDirect link to heading(run-directly)

Pass individual runtime values with `--input key=value`, which is repeatable. Add `--follow` to stream progress until the execution reaches a terminal status.

### Run with an input setDirect link to heading(run-with-an-input-set)

Input sets are pre-saved collections of runtime values that let you repeat a known configuration without manual input. The `pipeline:input_set` variant uses the input set list endpoint, so Harness merges the input sets server-side.

### Run with a YAML inputs fileDirect link to heading(run-with-a-yaml-inputs-file)

For fully scripted CI runs, pass all runtime inputs in a file:

### Run with dynamic validationDirect link to heading(run-with-dynamic-validation)

The `pipeline:dynamic` variant validates the pipeline YAML through the validators endpoint before it runs.

### Check required inputs before runningDirect link to heading(check-required-inputs-before-running)

Inspect the runtime input template to see every `<+input>` placeholder that the pipeline expects:
* * *

## Abort and retry executionsDirect link to heading(abort-and-retry-executions)

Use interrupts to stop a running execution, and retry to re-run a failed one. Both accept the execution identifier on its own or as `<pipeline_id>/<execution_id>`.

### Abort an executionDirect link to heading(abort-an-execution)

Interrupt a running execution. Use `--interrupt-type` to select the interrupt behavior.

### Retry a failed executionDirect link to heading(retry-a-failed-execution)

Retry a failed execution using the `<pipeline_id>/<execution_id>` format. Use `--retry-stages` to name the stages to retry, or `--only-failed-stages` to retry just the stages that failed.

### Review retry historyDirect link to heading(review-retry-history)

Show the retry history and the stages that remain retryable for an execution.
* * *

## Track executionsDirect link to heading(track-executions)

After starting a pipeline, use execution resources to monitor progress, inspect individual steps, and retrieve logs.

### List recent executionsDirect link to heading(list-recent-executions)

Filter the list by status, branch, or module. The pipeline identifier is optional and scopes the list to a single pipeline.

### Get execution detailsDirect link to heading(get-execution-details)

Add `--no-graph` to skip the stage and step graph in the response.

### List steps in an executionDirect link to heading(list-steps-in-an-execution)

Each execution breaks down into individual steps with their own status and duration. The expanded list includes loop and matrix iterations.

### Retrieve execution logsDirect link to heading(retrieve-execution-logs)

List the log keys for an execution, then fetch the logs for a key. Passing an execution identifier to `get execution_log` returns every log stream for that execution. Use `--follow` to stream logs live, `--ui` to launch the interactive log viewer, and `--save` to write the log to a file.
* * *

## TriggersDirect link to heading(triggers)

Triggers start pipeline executions automatically in response to events such as git pushes, cron schedules, or webhook payloads. Trigger identifiers are scoped to a pipeline, so they use the `<pipeline_id>/<trigger_id>` format on get, update, and delete.

### List and get triggersDirect link to heading(list-and-get-triggers)

### Create a triggerDirect link to heading(create-a-trigger)

Create a trigger from a YAML body. The file carries the full trigger definition.

### Update a triggerDirect link to heading(update-a-trigger)

### Delete a triggerDirect link to heading(delete-a-trigger)

The CLI prompts for confirmation. Pass `-y` to skip the prompt in scripts.
* * *

## Input setsDirect link to heading(input-sets)

Input sets store pre-defined runtime values for a pipeline. They let you re-run a pipeline with a consistent set of inputs without providing them manually each time. Input set identifiers use the `<pipeline_id>/<input_set_id>` format on get, update, and delete.

### List and get input setsDirect link to heading(list-and-get-input-sets)

### Create an input setDirect link to heading(create-an-input-set)

Create an input set from a YAML body.

### Update an input setDirect link to heading(update-an-input-set)

### Delete an input setDirect link to heading(delete-an-input-set)

The CLI prompts for confirmation. Pass `-y` to skip the prompt.
* * *

## TemplatesDirect link to heading(templates)

Templates are reusable building blocks \(stages, steps, or entire pipelines\) that you reference across multiple pipeline definitions. They promote consistency and reduce duplication across your Continuous Delivery workflows.

### List and get templatesDirect link to heading(list-and-get-templates)

A `get template` call returns the stable version of the template.

### Create a templateDirect link to heading(create-a-template)

Create a template from a YAML body.
* * *

## Template versionsDirect link to heading(template-versions)

Each template carries one or more versions, and exactly one of them is marked stable. Version identifiers use the `<template_id>/<version>` format.

### List and get versionsDirect link to heading(list-and-get-versions)

### Update a versionDirect link to heading(update-a-version)

### Set the stable versionDirect link to heading(set-the-stable-version)

Mark a specific version as the stable version that `get template` returns and that pipelines resolve by default.

### Delete a versionDirect link to heading(delete-a-version)
* * *

## Freeze windowsDirect link to heading(freeze-windows)

Freeze windows block pipeline executions during specified time periods, typically around production releases, holidays, or planned maintenance. They protect environments from accidental deployments during sensitive windows.
* * *

## Approval instancesDirect link to heading(approval-instances)

When a pipeline includes an approval stage, execution pauses until the approval is granted. Use the CLI to view approval instances for an execution and to record a decision without opening the Harness UI.

### List and get approval instancesDirect link to heading(list-and-get-approval-instances)

Pass the execution identifier as a positional argument when listing.

### Approve an approval instanceDirect link to heading(approve-an-approval-instance)

Approve a waiting Harness approval instance. Use `--comment` to record a reason, and `--approver-input key=value`, which is repeatable, to supply approver inputs.

### Reject an approval instanceDirect link to heading(reject-an-approval-instance)
* * *

## ServicesDirect link to heading(services)

A service represents what you deploy: the artifact, the manifest, and any configuration that defines your application. Services are the "what" in a Continuous Delivery workflow and stay consistent across environments.

Create a service:

Update a service:

Delete a service:
* * *

## EnvironmentsDirect link to heading(environments)

An environment represents where you deploy: production, staging, QA, or any target that receives a service. Environments hold environment-specific configuration like variables, manifests, and overrides.

Create an environment:

The `type` field accepts `Production` or `PreProduction`. To create the environment from a YAML body instead, pass `-f <environment_file>.yaml`.

Update an environment:

Delete an environment:
* * *

## Infrastructure definitionsDirect link to heading(infrastructure-definitions)

An infrastructure definition describes the target compute where a service is deployed within an environment. It specifies the cluster, namespace, region, or other infrastructure details that Harness needs to execute the deployment.

Create an infrastructure definition:

Update an infrastructure definition:

Delete an infrastructure definition:
* * *

## Service overridesDirect link to heading(service-overrides)

Service overrides let you customize service configuration for a specific environment. They override manifests, variables, or config files without modifying the base service definition, which keeps your service portable across all environments.

Create a service override:

The `type` field accepts `ENV_GLOBAL_OVERRIDE` or `ENV_SERVICE_OVERRIDE`.

Update a service override:

Delete a service override:
* * *

## Related articlesDirect link to heading(related-articles)
- Go to [CLI for Continuous Delivery](../../../../../continuous-delivery/use-harness-cli/cli-for-continuous-delivery.md) to manage services, environments, infrastructure definitions, and service overrides from within the CD module.
- Go to [Artifact Registry](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/artifact-registry.md) to push artifacts and run security scans.
- Go to [Infrastructure as Code Management](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/infrastructure-as-code-management.md) to manage Terraform and OpenTofu workspaces.
- Go to [Code Repository](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/code-repository.md) to manage repositories and pull requests.

| [Previous Platform](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md) | [Next Artifact Registry](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/artifact-registry.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness list pipeline
harness list pipeline --search "<search_term>"
harness list pipeline --all --format jsonl
harness list pipeline --columns "name,id,lastRun,status"
harness list pipeline --ui
```
```bash
harness get pipeline <pipeline_id>
harness get pipeline <pipeline_id> --format json
harness get pipeline <pipeline_id> --raw
harness get pipeline <pipeline_id> -o <output_file>.yaml
harness get pipeline <pipeline_id> --branch <branch_name>
```
```
harness get pipeline:summary <pipeline_id>
```
```bash
harness create pipeline -f <pipeline_file>.yaml
```
--connector <connector_id> \

--repo <repository_name> \

--file-path <path_in_repo>.yaml
```
```php
harness get pipeline <pipeline_id> > <pipeline_file>.yaml
$EDITOR <pipeline_file>.yaml
harness update pipeline <pipeline_id> -f <pipeline_file>.yaml
```
```
harness delete pipeline <pipeline_id>
```
```
harness list pipeline_v1
harness get pipeline_v1 <pipeline_id>
```
```bash
harness execute pipeline <pipeline_id>
harness execute pipeline <pipeline_id> --branch <branch_name>
harness execute pipeline <pipeline_id> --input <key>=<value> --input <key>=<value>
harness execute pipeline <pipeline_id> --follow
```
```bash
harness execute pipeline <pipeline_id> --input-set <input_set_id>
harness execute pipeline:input_set <pipeline_id> --input-set <input_set_id>
```
```bash
harness execute pipeline <pipeline_id> --input-file <inputs_file>.yaml
```
```
harness execute pipeline:dynamic <pipeline_id>
```
```
harness get runtime_input_template <pipeline_id>
```
```bash
harness execute execution:abort <execution_id>
harness execute execution:abort <pipeline_id>/<execution_id>
harness execute execution:abort <execution_id> --interrupt-type AbortAll|Abort|Pause|Resume|StageRollback|ExpireAll|Retry
```
```bash
harness execute execution:retry <pipeline_id>/<execution_id>
harness execute execution:retry <pipeline_id>/<execution_id> --only-failed-stages
harness execute execution:retry <pipeline_id>/<execution_id> --retry-stages <stage_id>
harness execute execution:retry <pipeline_id>/<execution_id> --input <key>=<value> --follow
harness execute execution:retry <pipeline_id>/<execution_id> --input-file <inputs_file>.yaml
```
```
harness get execution:retry_history <execution_id>
harness get execution:retry_history <pipeline_id>/<execution_id>
```
```bash
harness list execution
harness list execution <pipeline_id>
harness list execution --status <status>
harness list execution --branch <branch_name>
harness list execution --module <module>
harness list execution --limit 5 --format json
```
```bash
harness get execution <execution_id>
harness get execution <pipeline_id>/<execution_id>
harness get execution <execution_id> --no-graph
harness get execution <execution_id> --format json
```
```
harness list execution_step <execution_id>
harness list execution_step <pipeline_id>/<execution_id>
```
```bash
harness list execution_log <execution_id> --all
harness get execution_log <execution_id>
harness get execution_log <log_key>
harness get execution_log <execution_id> --follow
harness get execution_log <execution_id> --ui
harness get execution_log <execution_id> --save <output_file>.log
```
```bash
harness list trigger <pipeline_id>
harness list trigger <pipeline_id> --search "<search_term>"
harness get trigger <pipeline_id>/<trigger_id>
harness get trigger <pipeline_id>/<trigger_id> --format json
```
```bash
harness create trigger <pipeline_id> -f <trigger_file>.yaml
```
```html
harness update trigger <pipeline_id>/<trigger_id> -f <trigger_file>.yaml
harness get trigger <pipeline_id>/<trigger_id> | harness update trigger <pipeline_id>/<trigger_id> -f -
```
```html
harness delete trigger <pipeline_id>/<trigger_id>
harness delete trigger <pipeline_id>/<trigger_id> -y
```
```
harness list input_set <pipeline_id>
harness get input_set <pipeline_id>/<input_set_id>
```
```bash
harness create input_set <pipeline_id> -f <input_set_file>.yaml
```
```bash
harness update input_set <pipeline_id>/<input_set_id> -f <input_set_file>.yaml
harness update input_set <pipeline_id>/<input_set_id> -f -
```
```bash
harness delete input_set <pipeline_id>/<input_set_id>
harness delete input_set <pipeline_id>/<input_set_id> -y
```
```bash
harness list template
harness list template --all --format json
harness get template <template_id>
```
```bash
harness create template -f <template_file>.yaml
```
```
harness list template_version <template_id>
harness get template_version <template_id>/<version>
```
```bash
harness update template_version <template_id>/<version> -f <template_file>.yaml
```
```
harness update template_version:set-stable <template_id>/<version>
```
```bash
harness delete template_version <template_id>/<version>
harness delete template_version <template_id>/<version> -y
```
```bash
harness list freeze_window --level account
harness list freeze_window --level project --org <org_id> --project <project_id>
harness get freeze_window <freeze_id>
harness get global_freeze
```
```bash
harness list approval_instance <execution_id>
harness list approval_instance <execution_id> --format json
harness get approval_instance <approval_instance_id>
```
```html
harness execute approval_instance:approve <approval_instance_id>
harness execute approval_instance:approve <approval_instance_id> --comment "<comment>"
harness execute approval_instance:approve <approval_instance_id> \

--approver-input <key>=<value>
```
```html
harness execute approval_instance:reject <approval_instance_id>
harness execute approval_instance:reject <approval_instance_id> --comment "<comment>"
```
```bash
harness list service
harness list service --format json --all
harness get service <service_id>
harness get service <service_id> --format json
```
```bash
harness create service \

--set identifier=<service_id> \

--set name="<service_name>"
```
```bash
harness update service <service_id> --set description="<description>"
harness update service <service_id> --set tags.team=<team_name>
```
```
harness delete service <service_id>
```
```bash
harness list environment
harness list environment --format json --all
harness get environment <environment_id>
harness get environment <environment_id> --format json
```
```bash
harness create environment \

--set identifier=<environment_id> \

--set name="<environment_name>" \

--set type=Production
```
```bash
harness update environment <environment_id> --set description="<description>"
```
```
harness delete environment <environment_id>
```
```bash
harness list infrastructure --env <environment_id>
harness list infrastructure --env <environment_id> --format json
harness get infrastructure <infrastructure_id> --env <environment_id>
harness get infrastructure <infrastructure_id> --env <environment_id> --format json
```
```bash
harness create infrastructure \

--set identifier=<infrastructure_id> \

--set name="<infrastructure_name>" \

--set environmentRef=<environment_id> \

--set type=<infrastructure_type>
```
```bash
harness update infrastructure <infrastructure_id> --set description="<description>"
```
```
harness delete infrastructure <infrastructure_id>
```
```bash
harness list service_override --env <environment_id>
harness list service_override --env <environment_id> --format json
harness get service_override <override_id>
```
```bash
harness create service_override \

--set identifier=<override_id> \

--set serviceRef=<service_id> \

--set type=ENV_SERVICE_OVERRIDE
```
```bash
harness update service_override <override_id> \

--set description="<description>"
```
```
harness delete service_override <override_id>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to manage the Continuous Delivery module, including pipelines, executions, triggers, input sets, templates, freeze windows, services, environments, infrastructure definitions, and

Continuous Delivery in Harness orchestrates how your software moves from source code to production. The CLI gives you full access to the deployment lifecycle: define pipelines as YAML, trigger executions, stream logs, and configure the services, environments, and infrastructure that make up your delivery targets.

This page covers every Continuous Delivery resource available in the CLI, from pipeline management and execution tracking to environment configuration and service overrides.