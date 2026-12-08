---
title: "capacity-based-stage-queuing"
path: /harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/capacity-based-stage-queuing.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 1
---
### Configure MAX\STAGESDirect link to heading(configure-maxstages)

To limit concurrent stage executions, set the `MAX_STAGES` environment variable in your delegate's `config.env` file. The value must be a positive integer.

```
ACCOUNT_ID="<ACCOUNT_ID>"
TOKEN="<DELEGATE_TOKEN>"
TAGS="macos-arm64,local"
URL="https://app.harness.io"
NAME="DelegateTest"
MAX_STAGES=1
```
This configuration allows the delegate to execute only one Local \(Docker\) Infra stage at a time. Any additional stage requests are queued until the running stage completes.

If `MAX_STAGES` is not set, the number of concurrent stage executions is unbounded.

For full installation and configuration details, go to .

#### Queued stage visibilityDirect link to heading(queued-stage-visibility)

When no eligible delegate has free capacity, the stage's **Initialize** step displays a log message indicating the stage is queued.

![][img-1]

Queued stage log in the Initialize step

**KNOWN LIMITATION**

A queued stage currently appears as **Running** in the pipeline execution view even though it is waiting for delegate capacity at the Initialize task level. A distinct **Queued** status will be available in a future release.

### Use casesDirect link to heading(use-cases)

Local \(Docker\) Infra stages run directly on the delegate's host machine. Steps inside these stages can be container-based or containerless. Capacity limits are especially useful in two scenarios.

#### Prevent resource exhaustionDirect link to heading(prevent-resource-exhaustion)

Without capacity limits, a delegate accepts any number of concurrent stages. If many stages land on the same delegate simultaneously, the host machine can run out of CPU, memory, or disk I/O, causing slowness and instability across all running pipelines. Setting `MAX_STAGES` to an appropriate value keeps resource consumption predictable.

#### Avoid tool concurrency conflictsDirect link to heading(avoid-tool-concurrency-conflicts)

Some build tools rely on global system-level configurations or file locks that prevent parallel use. For example, Bazel supports only a single build per workspace by default. Running two stages that both invoke Bazel in the same workspace causes one of them to fail.

Setting `MAX_STAGES=1` serializes stage execution on that delegate, eliminating conflicts between concurrent stages.

All Harness-native steps run in isolated working directories and do not interfere with one another when executing concurrently. Concurrency conflicts arise only when custom or third-party tools used in a **Run** step share global state or workspace locks.

### How stages are distributedDirect link to heading(how-stages-are-distributed)

When a stage execution starts, Harness assigns it to an eligible delegate based on available capacity. All Initialize tasks are submitted with **NORMAL** priority by default.

#### Free capacity calculationDirect link to heading(free-capacity-calculation)

Free capacity for a delegate is calculated as:

#### Assignment rulesDirect link to heading(assignment-rules)

Harness assigns a queued stage to a delegate based on the following rules:
- **Capacity available \(Free Capacity > 0\):** The stage is assigned to the eligible delegate with the highest free capacity. This distributes work evenly across delegates.
- **No capacity available \(Free Capacity = 0\):** The stage is queued and assigned to the first eligible delegate that finishes an in-progress stage.

#### Queue orderingDirect link to heading(queue-ordering)

When multiple stages are queued, they are assigned to delegates in the following order:
1. **Priority:** Stages with **HIGH** priority are assigned before stages with **NORMAL** priority, which are assigned before stages with **LOW** priority.
2. **Age:** Among stages of equal priority, older stages are assigned first \(FIFO\).
* * *

### Manage queue priorityDirect link to heading(manage-queue-priority)

Queue management APIs are behind the feature flag `PL_STAGE_QUEUE_API`. Contact [Harness Support](mailto:support@harness.io) to enable this feature for your account.

Harness provides APIs to view queued stages and adjust their execution priority. These APIs help you respond to urgent situations where a critical deployment or hotfix needs to bypass the normal queue order.

#### When to use queue prioritizationDirect link to heading(when-to-use-queue-prioritization)

Queue prioritization is useful when you have limited delegate capacity and need to expedite specific stages ahead of others already waiting in the queue. Common scenarios include:
- A hotfix deployment needs to run immediately while multiple PR builds are queued
- A critical release pipeline must take precedence over routine CI jobs
- An urgent customer issue requires immediate testing or deployment

Without queue management, all stages execute strictly in order based on their original submission time. With queue management enabled, authorized users can promote urgent work to the front of the queue.

#### View queued and running stagesDirect link to heading(view-queued-and-running-stages)

The List Queued Stages API shows all stages currently queued or executing across your delegates. This visibility helps you understand what work is pending and identify which stages might benefit from priority adjustment.

**Endpoint:**

**Required parameters:**
- `accountIdentifier` - Your Harness account ID
- `x-api-key` - Your API key for authentication

**Optional filters:**

You can scope the queue view to specific organizational boundaries or filter by delegate or status.

Parameter

Description

Example

`orgIdentifier`

Show only stages from this organization

`default`

`projectIdentifier`

Show only stages from this project \(requires `orgIdentifier`\)

`mobile_team`

`status`

Filter by `QUEUED`, `RUNNING`, or `ALL`

`QUEUED`

`delegateName`

Show only stages for this delegate

`mac-runner-01`

`sort`

Order by `priority_time` \(default\) or `time`

`priority_time`

**Example request:**

**Example response:**

Queue listing API response showing queued and running stages

**Key response fields:**

Field

`pipelineExecutionId`

Unique execution ID that links to the pipeline execution in Harness UI

`stageIdentifier`

Stage identifier from your pipeline YAML

`priority`

Current priority: `HIGH`, `NORMAL`, or `LOW`

`queuePosition`

Position in queue \(1 = next to execute\). Null for running stages

`eligibleDelegates`

Delegates that can run this stage \(shown for queued stages\)

`executingDelegate`

Delegate currently running this stage \(shown for running stages\)

`queuedDuration`

How long the stage has been waiting

The default sort order \(`priority_time`\) shows stages exactly as they will be picked up - highest priority first, then oldest within each priority level.

#### Change stage priorityDirect link to heading(change-stage-priority)

The Update Stage Priority API lets you change the priority of queued stages. Increasing a stage's priority moves it ahead of other queued stages with lower priority.

Only stages in `QUEUED` status can be reprioritized. Running stages cannot be interrupted or reprioritized.

**Request body:**

You identify stages using the pipeline execution ID and stage identifier returned by the List API.

Update priority API request payload

**Request fields:**

Required

`accountIdentifier`

Yes

Your Harness account ID

`stages`

Array of stages to update \(maximum 10 per request\)

`stages[].pipelineExecutionId`

Pipeline execution ID from the List API

`stages[].stageIdentifier`

Stage identifier from the List API

New priority: `HIGH`, `NORMAL`, or `LOW`

Priority update confirmation response

The response confirms which stages were successfully updated and shows their new position in the queue.

**Common errors:**

Error

Cause

Solution

`Stage is currently RUNNING and cannot be reprioritized`

The stage already started executing

Wait for stage to complete or abort the execution

`No queued stage found for the given execution and stage identifier`

Stage not found or already completed

Verify the execution ID and stage identifier from the List API

`Invalid priority. Must be one of: HIGH, NORMAL, LOW`

Invalid priority value in request

Use only `HIGH`, `NORMAL`, or `LOW`

`User does not have permission to modify queue priority`

Missing queue management permission

Contact your account administrator to grant the Queue Admin role

#### Priority levelsDirect link to heading(priority-levels)

Harness supports three priority levels that determine queue order:

Behavior

Typical Use

**HIGH**

Executes ahead of NORMAL and LOW stages

Hotfixes, production incidents, critical releases

**NORMAL**

Default priority for all stages

Regular CI builds, PR validation, scheduled pipelines

**LOW**

Executes after NORMAL and HIGH stages

Non-urgent batch jobs, cleanup tasks, nightly builds

When a delegate finishes a stage and has free capacity, it picks the next queued stage using this order:
1. All HIGH priority stages \(oldest first\)
2. All NORMAL priority stages \(oldest first\)
3. All LOW priority stages \(oldest first\)

Changing a stage's priority does not interrupt already-running stages. The new priority takes effect only when determining which queued stage executes next.

#### Access controlDirect link to heading(access-control)

Queue management operations require specific permissions controlled through Harness RBAC.

**Permissions:**

Permission

Grants Access To

Default Roles

`queue_view`

List Queued Stages API

All users with pipeline execution access

`queue_manage`

Update Stage Priority API

Custom Queue Admin role only

To grant queue management permissions, create a custom role in Harness with the `queue_manage` permission and assign it to users who need the ability to reprioritize queued stages.

Go to [Manage access control](../../../../harness-ai/use-harness-platform/platform-access-control.md) for instructions on creating custom roles and assigning permissions via Resource Groups.

#### Scope and filteringDirect link to heading(scope-and-filtering)

The List API respects organizational boundaries based on the parameters you provide:
- **Account scope** \(`accountIdentifier` only\): Returns all queued and running stages across every organization and project in your account
- **Organization scope** \(`accountIdentifier` \+ `orgIdentifier`\): Returns stages from all projects within the specified organization
- **Project scope** \(`accountIdentifier` \+ `orgIdentifier` \+ `projectIdentifier`\): Returns stages from the specified project only

Users only see stages from projects they have access to based on their RBAC configuration. Stages from inaccessible projects are filtered out automatically.

### Next stepsDirect link to heading(next-steps)

Continue with one of the following topics:
- [**Install Harness Delegate**](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/install-a-delegate/install-delegate-macos.md)**:** Set up Delegate 3.x and configure `MAX_STAGES`.
- [**Delegate overview**](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/delegate-overview.md)**:** Learn about the transactional execution model and architecture.
- [**Feature parity**](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md)**:** Compare supported features between the new and legacy delegates.

| [Previous Run Initialization Scripts Before Delegate Startup](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/configure-init-script.md) | [Next Configure Custom Certificates and mTLS](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/custom-certs-and-mtls.md) |

Last updated 1 month ago

Was this helpful?
```
Free Capacity = MAX_STAGES − (number of stages currently executing)
```
```
GET /v2/stages/queue
```
```bash
curl -X GET \

 'https://app.harness.io/gateway/pipeline/api/v2/stages/queue?accountIdentifier=YOUR_ACCOUNT_ID&status=QUEUED' \

 -H 'x-api-key: YOUR_API_KEY'
```
```perl
{
 "status": "SUCCESS",
 "data": {
  "stages": [
   {
    "pipelineIdentifier": "build_ios_app",
    "pipelineName": "Build iOS App",
    "pipelineExecutionId": "exec_abc123def456",
    "stageIdentifier": "build_stage",
    "stageName": "Build Stage",
    "status": "QUEUED",
    "priority": "HIGH",
    "queuePosition": 1,
    "orgIdentifier": "default",
    "projectIdentifier": "mobile_team",
    "triggeredBy": {
     "name": "Jane Smith",
     "email": "jane.smith@example.com"
    },
    "triggerType": "MANUAL",
    "eligibleDelegates": [
     {
      "name": "mac-runner-01",
      "hostName": "mac-mini-01.local"
     }
    ],
    "executingDelegate": null,
    "createdAt": 1709567890000,
    "queuedDuration": "2m 34s"
   },
   {
    "pipelineIdentifier": "pr_validation",
    "pipelineName": "PR Validation",
    "pipelineExecutionId": "exec_def789ghi012",
    "stageIdentifier": "test_stage",
    "stageName": "Test Stage",
    "status": "RUNNING",
    "priority": "NORMAL",
    "queuePosition": null,
    "orgIdentifier": "default",
    "projectIdentifier": "mobile_team",
    "executingDelegate": {
     "name": "mac-runner-01",
     "hostName": "mac-mini-01.local"
    },
    "createdAt": 1709567800000,
    "queuedDuration": null
   }
  ],
  "totalQueued": 1,
  "totalRunning": 1,
  "pageIndex": 0,
  "pageSize": 50,
  "totalItems": 2
 }
}
```
```
PUT /v2/stages/queue/priority
```
```
{
 "accountIdentifier": "YOUR_ACCOUNT_ID",
 "stages": [
  {
   "pipelineExecutionId": "exec_def789ghi012",
   "stageIdentifier": "test_stage"
  }
 ],
 "priority": "HIGH"
}
```
```bash
curl -X PUT \

 'https://app.harness.io/gateway/pipeline/api/v2/stages/queue/priority' \

 -H 'Content-Type: application/json' \

 -d '{
  "accountIdentifier": "YOUR_ACCOUNT_ID",
  "stages": [
   {
    "pipelineExecutionId": "exec_def789ghi012",
    "stageIdentifier": "test_stage"
   }
  ],
  "priority": "HIGH"
 }'
```
```
{
 "status": "SUCCESS",
 "data": {
  "updated": [
   {
    "pipelineExecutionId": "exec_def789ghi012",
    "stageIdentifier": "test_stage",
    "previousPriority": "NORMAL",
    "newPriority": "HIGH",
    "newQueuePosition": 1
   }
  ],
  "failed": []
 }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**CLOSED BETA**

Delegate 3.x is currently in closed beta and available only to select users. The product team determines access based on current supported use cases. Go to [Feature Parity](../../../../harness-ai/use-harness-platform/delegates/delegate-3x-closed-beta/feature-parity.md) for the latest details.

Capacity-based stage queuing lets you limit the number of concurrent Local \(Docker\) Infra stages a Delegate 3.x instance can run at once. When every eligible delegate is at capacity, new stage requests are queued server-side and dispatched automatically as capacity frees up. This prevents resource exhaustion on the delegate host and ensures predictable pipeline performance.

**SCOPE**

Capacity-based stage queuing applies only to **Local \(Docker\) Infra** stages running on Delegate 3.x. Everything on this page assumes that context unless stated otherwise.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
