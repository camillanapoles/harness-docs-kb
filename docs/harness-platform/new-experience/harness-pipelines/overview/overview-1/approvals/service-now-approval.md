---
title: "service-now-approval"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md
depth: 6
in_degree: 8
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to add a ServiceNow approval step to a pipeline
- How to configure the ServiceNow connector, ticket type, ticket number, and polling interval
- How to define approval and reject criteria using field conditions or a JEXL expression
- How to restrict approvals to a change window
- The complete YAML reference for `serviceNowApproval`
* * *

## Before you beginDirect link to heading(before-you-begin)
- **ServiceNow connector:** You need a ServiceNow connector configured in Harness. Go to [Add a ServiceNow connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) to create one.
* * *

## Add the stepDirect link to heading(add-the-step)

In Pipeline Studio, select **\+** to add a step inside a stage, then search for **approval** in the step library. Select **ServiceNow Approval**.
* * *

## YAMLDirect link to heading(yaml)
* * *

## Configure the stepDirect link to heading(configure-the-step)

### Required fieldsDirect link to heading(required-fields)

The following fields are required to configure the step.

Field

Description

**Name**

Display name for the step in the execution view.

**ServiceNow Connector**

The ServiceNow connector that authenticates to your ServiceNow instance.

**Ticket Type**

The ServiceNow table or ticket type to poll \(for example, `change_request`, `incident`, or a custom type\).

**Ticket Number**

The specific ticket number to poll \(for example, `CHG0000001`\). Supports runtime inputs and expressions.

**Approve Criteria**

Conditions that must be met for the pipeline to proceed. Go to for details.

### Optional configurationDirect link to heading(optional-configuration)

The following fields are optional.

YAML key

Default

**Retry Interval**

`retry`

`1m`

How often Harness polls the ticket for a status change.

**Reject Criteria**

`reject`

None

Conditions that cause the pipeline to fail immediately. Go to for details.

**Change Window Start**

Earliest time the approval is valid. Accepts an ISO 8601 datetime or expression.

**Change Window End**

Latest time the approval is valid. After this time the step fails even if criteria are met.

**Log Level**

`info`

Verbosity of step logs. Accepted values: `info`, `warn`, `error`, `debug`, `trace`.

### Advanced settingsDirect link to heading(advanced-settings)

The step supports the same advanced settings as any other step.

Setting

**Timeout duration**

Maximum time the step is allowed to run before Harness terminates it.

**On failure**

What Harness does when the step fails.

**Strategy**

Loop the step using a matrix, for, or while strategy.

**Conditional execution**

Skip the step based on a JEXL condition.

Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) for details on these settings.
* * *

## Approval and reject criteriaDirect link to heading(approval-and-reject-criteria)

`approve` is required; `reject` is optional. Both fields accept the same criteria format.

### ConditionsDirect link to heading(conditions)

Select **\+ Add criteria** and select **Conditions** as the condition type. Then choose your match mode and define each condition.

**Match mode**

Value

Behavior

**Any condition**

Pipeline advances when at least one condition matches \(OR logic\).

**All conditions**

Pipeline advances only when every condition matches \(AND logic\).

Each condition has three fields: **Name** \(the ServiceNow field name\), **Operator**, and **Value**.

In YAML:

Set `match-any-condition: true` for OR logic. Omit it or set it to `false` for AND logic.

### JEXL expressionDirect link to heading(jexl-expression)

Select **JEXL Expression** as the condition type and enter an expression that evaluates to `true` or `false`.
* * *

## Change windowDirect link to heading(change-window)

The change window fields restrict when an approval is accepted. Harness continues polling throughout, but only accepts an approval result while the current time falls within `change_window_start` and `change_window_end`. If the window closes before the approval criteria are met, the step fails.

Both fields accept expressions:
* * *

## YAML referenceDirect link to heading(yaml-reference)

The following table lists all supported keys for the `serviceNowApproval` step.

Key

Required

Type

`connector`

Yes

string

Identifier of the ServiceNow connector. Use `account.`, `org.`, or no prefix for the matching scope.

ServiceNow table or ticket type to poll.

Specific ticket number to poll.

`approve`

object

Criteria that advance the pipeline.

`approve.match-any-condition`

No

boolean

`true` for OR logic; `false` or absent for AND logic.

`approve.conditions`

list

Field conditions. Each entry: `field-name: { operator: value }`.

duration

Polling interval. Default: `1m`.

Criteria that fail the pipeline. Same structure as `approve`.

ISO 8601 datetime or expression. Approval only accepted on or after this time.

ISO 8601 datetime or expression. Approval rejected after this time.

Log verbosity: `info`, `warn`, `error`, `debug`, `trace`. Default: `info`.

Supported operators: `eq`, `not_eq`, `in`, `not_in`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Jira approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md) for issue-based approvals.
- Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review all step types.
- Go to [Add a ServiceNow connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-servicenow-connector.md) to set up the required connector.
- Go to [On failure](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to handle step-level failures.

| [Previous Jira approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md) | [Next Ticketing](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing.md) |

Last updated 4 days ago

Was this helpful?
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
approve:
 match-any-condition: false
 conditions:
  - state:
    eq: "Approved"
  - approval:
    eq: "approved"
```
```
with:
 connector: account.my-servicenow-connector
 ticket_type: change_request
 ticket_number: CHG0000001
 change_window_start: "2026-10-01T08:00:00Z"
 change_window_end: "2026-10-01T16:00:00Z"
```
```
change_window_start: ${{ inputs.window_start }}
change_window_end: ${{ inputs.window_end }}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **ServiceNow approval** step pauses a pipeline and polls a ServiceNow ticket at a configurable interval. When the ticket fields match your approval criteria, the pipeline resumes. If they match your reject criteria, the pipeline fails. If polling continues past the step timeout without a match, the step expires.