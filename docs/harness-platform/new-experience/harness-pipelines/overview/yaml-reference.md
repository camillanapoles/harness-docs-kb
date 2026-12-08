---
title: "Harness Native Syntax"
path: /harness-platform/new-experience/harness-pipelines/overview/yaml-reference.md
depth: 4
in_degree: 7
out_degree: 12
images_b64: 0
---
# Harness Native Syntax
pipeline:
stages:
  - name: build
steps:
    - run: npm ci
    - run: npm test
  - name: deploy
steps:
    - run: ./deploy.sh
```
gha-syntax.yaml

```
# GitHub Actions Syntax (also works)
name: CI Pipeline
on:
push:
branches:
   - main
jobs:
build:
runs-on: linux
steps:
   - run: npm ci
   - run: npm test
deploy:
needs: build
runs-on: linux
steps:
   - run: ./deploy.sh
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This page is a reference for the YAML keys supported in Harness v1 pipelines. A pipeline is declared with the `pipeline:` root key, and all pipeline configuration is nested under it. Keys are grouped by scope: pipeline root, stage, step, and execution controls. Each section shows the key, its type, whether it is required, and an example.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- The complete YAML structure for the pipeline root, stages, and steps
- How to configure clone, inputs, notifications, and execution controls in YAML
- The keys for strategies, failure handling, conditional execution, and timeout
- YAML syntax for run steps, group steps, and parallel step groups
- How to write basic pipelines, event triggers, and pipeline concurrency
- How to use the GitHub Actions compatible syntax
* * *

## Pipeline rootDirect link to heading(pipeline-root)

The root key is always `pipeline:`.

```
pipeline:
id: my_pipeline
name: My Pipeline
description: Optional description
clone:
enabled: false
inputs:
env:
type: string
default: production
desc: Target environment
required: false
delegate: my-delegate
timeout: 2h
allow-stage-executions: true
fixed-inputs-on-rerun: false
notifications:
  - on:
    - pipeline:
      - failed
uses: slack
with:
url: https://hooks.slack.com/services/your-webhook
stages: []
```scala
Key

`id`

Yes

Unique identifier for the pipeline. Used in expressions.

`name`

Display name shown in the UI.

`description`

No

Free-text description.

`clone`

object

Controls source repository cloning. Go to for details.

`inputs`

map

Typed runtime parameters. Go to for details.

`delegate`

string or list

Delegate name or tag list for routing execution.

`timeout`

duration

Maximum pipeline run time. Default: `24h`.

`allow-stage-executions`

boolean

When `true`, allows selective stage execution at runtime.

`fixed-inputs-on-rerun`

When `true`, locks inputs to original values on rerun.

`notifications`

list

Notification rules for pipeline events. Go to for details.

`stages`

The ordered list of stages.
* * *

### Additional pipeline propertiesDirect link to heading(additional-pipeline-properties)

These properties are also available at the pipeline level. All are optional.

Property

`env`

`Record<string, string>`

Global environment variables available to all stages and steps.

`repo`

`Repository`

Override the default repository. Contains `name` and `connector` fields.

`environment`

`string | EnvironmentRef`

Target environment for deployment pipelines. Supports sequential multi-environment deployments.

`service`

`string | string[] | ServiceRef`

Target service\(s\) for deployment pipelines. Supports sequential multi-service deployments.

`if`

Expression that must evaluate to `true` for the pipeline to execute. Uses `${{ }}` syntax.

`on`

`TriggerConfig`

Event triggers: `push`, `pull_request`, `tag`, `schedule`, `workflow_dispatch`, and more.

`barriers`

`string[]`

Named barriers for synchronizing parallel stages.

`status`

`StatusConfig`

Status check configuration with `name`, `level`, and `matrix` handling.

`concurrency`

`string | ConcurrencyConfig`

Controls concurrent pipeline runs. Supports group keys and `cancel-in-progress`.

`jobs`

`Record<string, Stage>`

GitHub Actions compatible stage definitions \(alternative to `stages`\).

`permissions`

GitHub token permissions \(`read-all`, `write-all`, or granular per-resource\).

Go to for the full structure of these properties.
* * *

## CloneDirect link to heading(clone)

Controls whether and how Harness clones a source repository before running steps. The repo is cloned into `/harness` inside the runner.

To skip cloning entirely \(common for pipelines that do not need source code\):

`enabled`

`true`

Set to `false` to skip cloning.

none

Harness Code repository name to clone.

`depth`

integer

full

Commit depth. `1` for a shallow clone \(faster\); omit for full history.
* * *

## InputsDirect link to heading(inputs)

Pipeline inputs are typed parameters collected at runtime.

Reference inputs in steps and conditions using `${{ inputs.<name> }}` \(CEL\) or `<+inputs.<name>>` \(JEXL in `if` conditions\).

Field

`type`

`string`, `number`, `boolean`, `secret`, `environment`, or `duration`

`default`

value

Value used when none is provided at runtime.

`desc`

Label shown in the run form.

`required`

Whether a value must be supplied before running.

In `if` conditions \(JEXL context\), wrap input references in single quotes to avoid identifier errors: `"'<+inputs.env>' == 'production'"`.
* * *

## NotificationsDirect link to heading(notifications)

Notification events

Event

YAML value

Pipeline starts

`pipeline: start`

Pipeline succeeds

`pipeline: success`

Pipeline fails

`pipeline: failed`

Pipeline ends \(any\)

`pipeline: end`

Stage starts

`stage: start`

Stage succeeds

`stage: success`

Stage fails

`stage: failed`

Step fails

`step: failed`

Trigger fails

`trigger: failed`

Notification channels

Channel

`uses` value

Required `with` fields

`email`

`recipients: [user@example.com]`

`slack`

`url: <webhook-url>`

`pager-duty`

`key: <integration-key>`

Microsoft Teams

`ms-teams`

`url: <incoming-webhook-url>`

`webhook`
* * *

## StagesDirect link to heading(stages)

Each entry in `pipeline.stages` is a stage.

Display name.

Unique identifier within the pipeline. Used in expressions.

Maximum stage run time. Default: `24h`. Status on expiry: `Expired`.

`on-failure`

Failure rules. Go to for details.

JEXL condition. Stage is skipped when it evaluates to `false`. Go to for details.

`strategy`

Looping strategy. Go to for details.

`steps`

Yes \(for plain stages\)

The steps to run inside the stage.

`group`

n/a

Not valid at the stage level. Groups exist at the step level.

`parallel`

Parallel stage group. Go to for details.

`chain`

Chained pipeline. Go to for details.

### Parallel stage groupDirect link to heading(parallel-stage-group)

Runs multiple child stages simultaneously.

### Chained pipelineDirect link to heading(chained-pipeline)

Runs another pipeline as a stage.

`chain.uses`

Child pipeline reference: `org/project/pipeline_id`.

`chain.with.inputs`

Input values to pass to the child pipeline.

`chain.with.outputs`

Output mappings to read from the child pipeline.
* * *

## StepsDirect link to heading(steps)

Each entry in `stage.steps` is a step. Steps run sequentially by default.

Unique identifier within the stage.

Maximum step run time. Default: `2h`. Status on expiry: `Expired`.

JEXL condition. Step is skipped when it evaluates to `false`.

`run`

Run step. Executes a shell script. Go to for details.

Group step. Runs child steps sequentially. Go to for details.

Parallel step group. Runs child steps simultaneously. Go to for details.

### Run stepDirect link to heading(run-step)

`run.script`

Shell commands to execute. Multi-line supported with `|`.

`run.shell`

Shell to use: `sh`, `bash`, `powershell`, `pwsh`, `python`. Default: `sh`.

### Group stepDirect link to heading(group-step)

Runs child steps sequentially inside a named container.

`group.steps`

Steps to run sequentially inside the group.

The `group` key supports all step-level advanced settings: `timeout`, `on-failure`, `strategy`, `if`.

### Parallel step groupDirect link to heading(parallel-step-group)

Runs child steps simultaneously.

`parallel.steps`

Steps to run simultaneously.

The `parallel` key supports all step-level advanced settings: `timeout`, `on-failure`, `strategy`, `if`.

### Jira approval stepDirect link to heading(jira-approval-step)

Pauses the pipeline and polls a Jira issue until the approval criteria are met, the reject criteria are met, or the step times out. Go to [Jira approval step](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md) for the full guide.

Jira approval step YAML and keys

`connector`

Identifier of the Jira connector. Use `account.`, `org.`, or no prefix for the matching scope.

`issue`

Jira issue key \(for example, `PROJ-1234`\).

`approve`

Criteria that advance the pipeline.

`approve.match-any-condition`

`true` for OR logic; `false` or absent for AND logic.

`approve.conditions`

Field conditions. Each entry: `field-name: { operator: value }`.

`retry`

Polling interval. Default: `1m`.

`reject`

Criteria that fail the pipeline. Same structure as `approve`.

`log_level`

Log verbosity: `info`, `warn`, `error`. Default: `info`.

Supported operators: `eq`, `not_eq`, `in`, `not_in`.

### ServiceNow approval stepDirect link to heading(servicenow-approval-step)

Pauses the pipeline and polls a ServiceNow ticket until the approval criteria are met, the reject criteria are met, or the step times out. Go to [ServiceNow approval step](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md) for the full guide.

ServiceNow approval step YAML and keys

Identifier of the ServiceNow connector. Use `account.`, `org.`, or no prefix for the matching scope.

`ticket_type`

ServiceNow table or ticket type to poll.

`ticket_number`

Specific ticket number to poll.

`change_window_start`

ISO 8601 datetime or expression. Approval only accepted on or after this time.

`change_window_end`

ISO 8601 datetime or expression. Approval rejected after this time.
* * *

## Execution controlsDirect link to heading(execution-controls)

### StrategyDirect link to heading(strategy)

Applies to stages and steps. Runs the stage or step multiple times.

**For loop:** runs a fixed number of times in parallel.

Expression

Resolves to

`${{ strategy.iteration }}`

Current iteration index \(0-based\)

`${{ strategy.iterations }}`

Total number of iterations

**While loop:** runs sequentially up to a maximum number of iterations.

**Matrix:** fans out across all combinations of the defined axes.

`${{ matrix.<axis> }}`

Value of the axis for this instance

Instance index \(0-based\)

Stage naming for matrix:
- Single axis: `<id>_0`, `<id>_1`, …
- Multiple axes: `<id>_0_0`, `<id>_0_1`, …
- With `node-name`: `<id>_<node-name-value>` \(hyphens converted to underscores\)
* * *

### On failureDirect link to heading(on-failure)

Controls what Harness does when a stage or step fails. Always a **list**.

Error types

`all`

Matches any failure

Step or stage exceeded its timeout

`authentication`

Authentication failure

`authorization`

Authorization failure

`connectivity`

Network or connectivity failure

`unknown`

Unclassified error

`verification`

Verification step failure

`approval-rejection`

An approval step was rejected

`delegate-provisioning`

Delegate could not be provisioned

`delegate-restart`

Delegate restarted during execution

`input-timeout`

Manual intervention wait timed out

`policy-evaluation`

OPA policy evaluation failed

`user-mark-fail`

User manually marked the step as failed

Actions

`fail`

Mark as failed and stop the pipeline \(default\)

`abort`

Abort the entire pipeline

`ignore`

Continue execution; pipeline shows `IgnoreFailed` status

`success`

Treat the failure as success

Retry with backoff. See the retry examples.

`manual-intervention`

Pause for user action. See the retry examples.

`stage-rollback`

Roll back the current stage

`pipeline-rollback`

Roll back the entire pipeline

Retry with backoffRetry then manual intervention

`timeout-action` valid values: `fail`, `ignore`, `abort`, `success`, `stage-rollback`, `pipeline-rollback`.

When `manual-intervention` is triggered, Harness pauses execution and displays a popup with options: **Mark as Success**, **Ignore**, **Retry**, **Abort**, **Rollback Stage**.
* * *

### Conditional executionDirect link to heading(conditional-execution)

The `if` key takes a JEXL expression that is evaluated at runtime. The stage or step runs only when the expression evaluates to `true`.

**Base conditions**

When it runs

`<+OnPipelineSuccess>`

All prior stages succeeded

`<+OnPipelineFailure>`

One or more prior stages failed

`<+Always>`

Always runs regardless of prior stage status

**Combined expressions**

**Input variable comparison** \(quotes required\)

Always wrap `<+inputs.varName>` in single quotes inside the expression. Without them, the resolved value is treated as a JEXL identifier \(undefined variable\) rather than a string literal, causing an expression evaluation error.
* * *

### TimeoutDirect link to heading(timeout)

Sets the maximum run time for a stage or step. Accepts duration strings.

Format

Example

Equivalent

Seconds

`90s`

1 min 30 sec

Minutes

`30m`

30 minutes

Hours

`2h`

2 hours

Days

`1d`

24 hours

Combined

`1h 30m`

1 hour 30 minutes
- Stage default: `24h`. Step default: `2h`.
- When a stage or step times out it is marked as **Expired**.
- Handle timeouts specifically with `errors: [timeout]` in `on-failure`.
* * *

### ConcurrencyDirect link to heading(concurrency)

Limits how many instances of a strategy run simultaneously within a single execution. Applies at the stage level alongside a `strategy`.

`max-parallel: 0` means unlimited \(all instances start at once\). `max-parallel: 1` forces serial execution.
* * *

## Pipeline schemaDirect link to heading(pipeline-schema)

The `Pipeline` interface defines the complete structure of a v1 pipeline. All fields are optional except `stages`, which must contain at least one stage.

Pipeline interface \(TypeScript\)
* * *

## Basic examplesDirect link to heading(basic-examples)

The v1 specification supports multiple syntax forms, from minimal one-liners to fully expanded configurations.

Minimal pipeline

The simplest valid pipeline contains a single stage with one step.

Pipeline with multiple stagesGlobal environment variables

Environment variables declared at the pipeline level are injected into all stages and steps.

Input variables

Declare typed inputs that can be supplied when triggering the pipeline manually or via API.

Pipeline with a condition

Use the `if` property with an expression to conditionally execute the entire pipeline.

Repository override

Override the default repository when the pipeline YAML is stored separately from the application source.
* * *

## Event triggersDirect link to heading(event-triggers)

The `on` property defines when a pipeline should automatically trigger. Harness New Experience supports `push`, `pull_request`, `tag`, `schedule`, `workflow_dispatch`, and more.

Push trigger with filtersPull request triggerMultiple triggersTag trigger

**Cron syntax**

Cron triggers use standard 5-field cron syntax \(minute, hour, day-of-month, month, day-of-week\). All scheduled pipelines run in the UTC time zone by default.
* * *

## Pipeline concurrencyDirect link to heading(pipeline-concurrency)

Concurrency control prevents multiple runs of the same pipeline from executing simultaneously. This is critical for deployment pipelines where overlapping runs could cause conflicts.

Basic concurrency \(string shorthand\)Concurrency with cancel-in-progress

Use expressions to create dynamic concurrency groups and automatically cancel in-flight runs.

**Cancel in progress**

When `cancel-in-progress: true` is set, any in-flight pipeline run in the same concurrency group will be canceled when a new run starts. Use this carefully with deployment pipelines to avoid leaving infrastructure in a partial state.
* * *

## GitHub Actions compatibilityDirect link to heading(github-actions-compatibility)

Harness New Experience supports GitHub Actions-style `jobs:` syntax as an alternative to `stages:`. This makes it easier to migrate existing GitHub Actions workflows to Harness. Key GHA features supported include `runs-on:` for runner selection, `needs:` for job dependencies, and `uses:` for referencing GitHub Actions directly.

GHA-compatible pipelinePermissions \(GHA feature\)

Configure GitHub token permissions at the pipeline level. Supports shorthand \(`read-all`, `write-all`\) or granular per-resource permissions.

The following example shows the same pipeline in both syntaxes.

**Native Harness Syntax**

**GitHub Actions Syntax**

**Migration path**

If you are migrating from GitHub Actions, you can use the `jobs:` syntax directly in Harness New Experience with minimal changes. GitHub Actions workflows use root-level keys like `name:`, `on:`, and `jobs:` without a `pipeline:` wrapper.

Most GitHub Actions are supported natively via the `uses:` keyword.
* * *

## Duration format referenceDirect link to heading(duration-format-reference)

All `timeout` and `interval` fields accept the following formats:

`30s`

`15m`
* * *

## TroubleshootingDirect link to heading(troubleshooting)
- **An**`if`**condition fails with an identifier error.** Wrap any `<+inputs.varName>` reference in single quotes, for example `"'<+inputs.env>' == 'production'"`. Without quotes, the resolved value is treated as a JEXL identifier instead of a string literal.
- **A matrix or loop strategy generates unexpected stage or step names.** Check the naming pattern for the strategy type: a single-axis matrix produces `<id>_0`, `<id>_1`, and so on, while a multi-axis matrix produces `<id>_0_0`, `<id>_0_1`, and so on.
- **A stage or step is marked**`Expired`**instead of failing with a custom action.** Add an explicit `errors: [timeout]` entry under `on-failure` to handle timeouts separately from other failure types.
- **A notification does not fire.** Confirm the `on` event matches one of the supported `pipeline`, `stage`, `step`, or `trigger` events, and that the required `with` fields for the channel, such as `recipients` for email or `url` for Slack, are set.

## Next stepsDirect link to heading(next-steps)
<details>
<summary>Menu</summary>

- Go to [Pipeline settings](../../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) to configure inputs, delegate, notifications, and more.
- Go to [Strategy](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to review looping strategy details and verified expressions.
- Go to [On failure](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to review the full failure handling reference.
- Go to [Conditional execution](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md) to review JEXL condition details.
- Go to [Timeout](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md) to review timeout behavior and status codes.
- Go to [Steps overview](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review step types and advanced settings.
- Go to [Stage YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/overview/stages.md) to review the stage keys in depth.
- Go to [Step YAML reference](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) to review the step keys in depth.
- Go to [Expression mapping](../../../../harness-platform/new-experience/harness-pipelines/overview/expressions.md) to map expressions from the earlier pipeline syntax to v1.

</details>


| [Previous Execution logs](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-2.md) | [Next Expression mapping](../../../../harness-platform/new-experience/harness-pipelines/overview/expressions.md) |

Last updated 5 days ago

Was this helpful?
```
clone:
enabled: true
repo: deployment-samples
depth: 1
```
```
clone:
enabled: false
```
```typescript
inputs:
env:
type: string
default: production
desc: Target environment
required: false
version:
type: string
required: true
```
```perl
notifications:
 - on:
   - pipeline:
     - start
     - failed
uses: email
with:
recipients:
    - user@example.com

 - on:
   - stage:
     - failed
uses: slack
with:
url: https://hooks.slack.com/services/your-webhook
```
```
stages:
 - name: build
id: build
timeout: 30m
on-failure:
   - errors:
     - all
action: fail
if: <+OnPipelineSuccess>
strategy:
matrix:
env:
     - staging
     - production
steps: []
```
```bash
stages:
 - name: parallel-group
id: parallel_group
parallel:
stages:
    - name: branch-a
id: branch_a
steps:
      - name: step-a
id: step_a
run:
script: echo "branch A"
    - name: branch-b
id: branch_b
steps:
      - name: step-b
id: step_b
run:
script: echo "branch B"
```
```
stages:
 - name: deploy
id: deploy
chain:
uses: my-org/my-project/child_pipeline
with:
inputs:
env: production
outputs:
     - name: image_tag
value: ${{ stages.run.outputs.image_tag }}
```
```bash
steps:
 - name: my-step
id: my_step
timeout: 10m
on-failure:
   - errors:
     - all
action: ignore
if: <+OnPipelineSuccess>
strategy:
for:
iterations: 3
run:
script: echo "hello"
```
```bash
- name: compile
id: compile
run:
script: |
echo "building..."
make build
shell: sh
```
```
- name: setup
id: setup
group:
steps:
   - name: install
id: install
run:
script: npm install
   - name: build
id: build
run:
script: npm run build
```
```
- name: parallel-tasks
id: parallel_tasks
parallel:
steps:
   - name: task-a
id: task_a
run:
script: ./task-a.sh
   - name: task-b
id: task_b
run:
script: ./task-b.sh
```
```
pipeline:
id: my-pipeline
name: My Pipeline
clone:
enabled: true
repo: my-repo
depth: 1
stages:
  - name: my-stage
id: my_stage
steps:
    - name: my-step
id: my_step
deploy:
uses: jiraApproval
with:
connector: account.my-jira-connector
issue: PROJ-1234
retry: 1m
approve:
match-any-condition: true
conditions:
         - status:
eq: "Done"
log_level: error
```
```
pipeline:
id: my-pipeline
name: My Pipeline
clone:
enabled: true
repo: my-repo
depth: 1
stages:
  - name: my-stage
id: my_stage
steps:
    - deploy:
uses: serviceNowApproval
with:
connector: account.my-servicenow-connector
ticket_type: change_request
ticket_number: CHG0000001
retry: 1m
log_level: error
```
```
strategy:
max-parallel: 2 # max simultaneous instances (0 = unlimited)
fail-fast: true # cancel all on first failure
for:
iterations: 3
```
```
strategy:
for:
iterations: 3
```
```
strategy:
while:
iterations: 5
```
```
strategy:
max-parallel: 2
matrix:
region:
   - us-east-1
   - eu-west-1
env:
   - staging
   - production
```
```
on-failure:
 - errors:
   - all
action: fail
```
```
on-failure:
 - errors:
   - all
action:
retry:
attempts: 3
interval: 30s
failure-action: fail
```
```
on-failure:
 - errors:
   - all
action:
retry:
attempts: 2
interval: 15m
failure-action:
manual-intervention:
timeout: 20m
timeout-action: fail
```
```
if: <+OnPipelineSuccess>
if: <+OnPipelineFailure>
if: <+Always>
```
```
if: <+OnPipelineSuccess> && false
```
```
if: "'<+inputs.env>' == 'production'"
```
```
timeout: 30m
```
```
strategy:
matrix:
region:
   - us-east-1
   - eu-west-1
   - ap-southeast-1
   - ap-northeast-1
max-parallel: 2
```
```typescript
interface Pipeline {
// Core configuration
stages: Stage[] // List of stages to execute (required)
inputs: Record<string, Input> // Typed input variables
env: Record<string, string> // Global environment variables

// Repository and cloning
repo: { // Override default repository
name: string // Repository name
connector: string // Repository connector
}
clone: boolean | { // Clone configuration
depth: number // Clone depth
disabled: boolean // Disable cloning
insecure: boolean // Skip SSL verification
lfs: boolean // Clone LFS files
strategy: "source-branch" | "merge" // Clone strategy
submodules: boolean // Clone submodules
tags: boolean // Clone tags
trace: boolean // Enable trace logging
ref: string | { // Override ref
name: string // Branch/tag name
type: "branch" | "pull-request" | "tag"
sha: string // Commit SHA
}
}

// Deployment targets
environment: string | { // Target environment
sequential: boolean // Deploy sequentially
items: Array<{
name: string
"deploy-to": "all" | string | string[]
}>
}
service: string | string[] | { // Target service(s)
sequential: boolean
items: string[]
}

// Execution controls
delegate: string | string[] // Delegate selector tags
if: string // Conditional execution (${{ ... }})
on: TriggerConfig // Event triggers
timeout: string // Max execution time (e.g., "30m")
barriers: string[] // Pipeline barriers
status: { // Status check configuration
disabled: boolean
name: string
level: "pipeline" | "stage" | "step"
matrix: "itemize" | "aggregate"
}

// Concurrency control
concurrency: string | { // Concurrency group
group: string
"cancel-in-progress": boolean
}

// GitHub Actions compatibility
jobs: Record<string, Stage> // GHA jobs (alternative to stages)
permissions: "write-all" | "read-all" | PermissionsLong
}
```
```bash
pipeline:
stages:
  - name: build
steps:
    - run: echo "Hello, Harness New Experience!"
```
```
pipeline:
timeout: 30m
env:
NODE_ENV: production
stages:
  - name: build
steps:
    - run: npm install
    - run: npm test
  - name: deploy
steps:
    - run: ./deploy.sh
```
```php
pipeline:
stages:
  - name: build
env:
REGION: us-east-1
LOG_LEVEL: debug
NODE_ENV: production
steps:
    - run: echo "Deploying to $REGION"
```
```typescript
pipeline:
stages:
  - name: deploy
steps:
    - run: |
echo "Deploying version ${{ inputs.version }}"
echo "Target: ${{ inputs.environment }}"
inputs:
version:
type: string
default: "latest"
description: "Image tag to deploy"
environment:
type: choice
enum:
    - dev
    - staging
    - production
default: dev
api-key:
type: secret
description: "API key for deployment"
replicas:
type: number
default: 3
```
```
pipeline:
stages:
  - name: deploy
if: ${{ branch }} == "main"
steps:
    - run: ./deploy.sh production
```
```
pipeline:
repo:
name: my-org/my-app
connector: github
clone:
depth: 50
lfs: true
submodules: true
stages:
  - name: build
steps:
    - run: make build
```
```
pipeline:
on:
push:
branches:
    - main
    - "release/*"
branches-ignore:
    - "release/legacy-*"
paths:
    - "src/**"
    - "packages/**"
paths-ignore:
    - "docs/**"
    - "*.md"
stages:
  - name: build
steps:
    - run: npm run build
```
```
pipeline:
on:
pull_request:
branches:
    - main
    - develop
types:
    - opened
    - synchronize
    - reopened
stages:
  - name: validate
steps:
    - run: npm run lint
    - run: npm test
```
```
pipeline:
on:
push:
branches:
    - main
pull_request:
branches:
    - main
schedule:
   - cron: "0 2 * * 1-5"
stages:
  - name: build-and-test
steps:
    - run: npm ci && npm test
```
```
pipeline:
on:
push:
tags:
    - "v*"
tags-ignore:
    - "v*-rc*"
stages:
  - name: release
steps:
    - run: ./build-release.sh
```
```
pipeline:
concurrency: deploy-production
stages:
  - name: deploy
steps:
    - run: ./deploy.sh
```
```
pipeline:
concurrency:
group: deploy-${{ branch }}
cancel-in-progress: true
stages:
  - name: deploy
steps:
    - run: ./deploy.sh
```
```perl
name: CI Pipeline
on:
push:
branches:
   - main
jobs:
build:
runs-on: linux
steps:
   - uses: actions/checkout@v4
   - run: npm ci
   - run: npm test
deploy:
needs: build
runs-on: linux
steps:
   - uses: actions/checkout@v4
   - run: ./deploy.sh
```
```
pipeline:
permissions:
contents: read
pull-requests: write
id-token: write
stages:
  - name: build
steps:
    - run: npm ci
```
harness-native.yaml

```