---
title: "jira-approval"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md
depth: 6
in_degree: 7
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to add a Jira approval step to a pipeline
- How to configure the Jira connector, issue key, and polling interval
- How to define approval and reject criteria using field conditions or a JEXL expression
- The complete YAML reference for `jiraApproval`
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Jira connector:** You need a Jira connector configured in Harness. Go to [Add a Jira connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) to create one.
* * *

## Add the stepDirect link to heading(add-the-step)

In Pipeline Studio, select **\+** to add a step inside a stage, then search for **approval** in the step library. Select **Jira Approval**.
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

**Jira Connector**

The Jira connector that authenticates to your Jira instance.

**Issue Key**

The Jira issue key to poll \(for example, `PROJ-1234`\). Supports runtime inputs and expressions.

**Approve Criteria**

Conditions that must be met for the pipeline to proceed. Go to for details.

### Optional configurationDirect link to heading(optional-configuration)

The following fields are optional.

YAML key

Default

**Retry Interval**

`retry`

`1m`

How often Harness polls the Jira issue for a status change.

**Reject Criteria**

`reject`

None

Conditions that cause the pipeline to fail immediately. Go to for details.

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

Each condition has three fields: **Name** \(the Jira field name\), **Operator**, and **Value**.

In YAML, conditions use the field name as the key and the operator as a nested key:

Set `match-any-condition: true` for OR logic. Omit it or set it to `false` for AND logic.

### JEXL expressionDirect link to heading(jexl-expression)

Select **JEXL Expression** as the condition type and enter an expression that evaluates to `true` or `false`. You can reference Jira issue fields using expressions.
* * *

## YAML referenceDirect link to heading(yaml-reference)

The following table lists all supported keys for the `jiraApproval` step.

Key

Required

Type

`connector`

Yes

string

Identifier of the Jira connector. Use `account.`, `org.`, or no prefix for the matching scope.

`issue`

Jira issue key \(for example, `PROJ-1234`\).

`approve`

object

Criteria that advance the pipeline.

`approve.match-any-condition`

No

boolean

`true` for OR logic; `false` or absent for AND logic.

`approve.conditions`

list

List of field conditions. Each entry: `field-name: { operator: value }`.

duration

Polling interval. Default: `1m`.

Criteria that fail the pipeline. Same structure as `approve`.

Log verbosity: `info`, `warn`, `error`, `debug`, `trace`. Default: `info`.

Supported operators: `eq`, `not_eq`, `in`, `not_in`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [ServiceNow approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md) for ticket-based approvals.
- Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review all step types.
- Go to [Add a Jira connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) to set up the required connector.
- Go to [On failure](../../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to handle step-level failures.

| [Previous Approvals](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals.md) | [Next ServiceNow approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md) |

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
approve:
 match-any-condition: true
 conditions:
  - status:
    eq: "Done"
  - priority:
    eq: "High"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Jira approval** step pauses a pipeline and polls a Jira issue at a configurable interval. When the issue fields match your approval criteria, the pipeline resumes. If they match your reject criteria, the pipeline fails. If polling continues past the step timeout without a match, the step expires.