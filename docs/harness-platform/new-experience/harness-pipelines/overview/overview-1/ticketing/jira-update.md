---
title: "jira-update"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-update.md
depth: 6
in_degree: 4
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a stage
- How to
- How to using fixed values or runtime inputs
- How to
- How to when you run the pipeline
- The complete for `jiraUpdate`
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Jira connector**: You need a Jira connector configured in Harness. Go to [Add a Jira connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) to create one.
- **Jira permissions**: The account behind the connector must be able to edit the issue. To set a status or transition, it must also be able to move the issue through the Jira workflow.
* * *

## Add the stepDirect link to heading(add-the-step)

Perform the following steps to add the Jira Update Issue step to a stage:
1. In Pipeline Studio, select **Add \+** in the stage card to open the **Add step** panel.
2. In **Find steps**, enter **Jira**.
3. Select **Jira Update Issue**.

The step panel opens. **Template version** is set to **Always use the stable version**.
* * *

## YAMLDirect link to heading(yaml)

The following example shows a Jira Update Issue step in a stage. Replace `account.my-jira-connector` and `PROJ-1234` with your own values. Set `status` and `transition` only if you want to move the issue to another state.

Each entry under `fields` maps a Jira field name to its value, for example, `Description: Updated from Harness`.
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

The key of the issue to update, for example, `PROJ-1234`. Supports runtime inputs.

### Optional configurationDirect link to heading(optional-configuration)

The following fields are optional.

YAML key

Default

**Id**

Generated from the name

Unique identifier of the step.

**Configure fields**

`fields`

None

Jira fields to change on the issue. Go to for details.

**Transition Status**

`status`

Status to move the issue to, for example, `In Progress` or `Done`. Go to for details.

**Transition Name**

`transition`

Name of the workflow transition to run. Go to for details.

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

**Policy enforcement**

Evaluate the step against your governance policies.

Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) for details on these settings.
* * *

## Configure fieldsDirect link to heading(configure-fields)

Select **Configure fields** to choose the Jira fields to change. The list of fields comes from the project and issue type, so it depends on the issue key.

You can set the value of each field in one of two ways:

Value type

Behavior

**Fixed value**

Harness uses the same value on every run.

**Runtime input**

Harness asks for the value when you run the pipeline.

### Parent issue and issue typeDirect link to heading(parent-issue-and-issue-type)

To change the parent of an issue, add the **Parent** field and enter the parent issue key, for example, `PROJ-123`. To change the issue type, add the **Issue Type** field and select the new type.

### Edit a saved stepDirect link to heading(edit-a-saved-step)

When you reopen a saved step, the form loads the saved connector, issue key, status, transition, and field values.
* * *

## Status and transitionDirect link to heading(status-and-transition)

You can move the issue through its Jira workflow in two ways:
- **Transition Status**: Enter the status to move the issue to, for example, `In Progress` or `Done`. Harness finds the transition that leads to that status.
- **Transition Name**: Enter the name of the workflow transition to run, for example, `Ready for Test`.

Both fields stay disabled until you select the Jira connector. You can set each one as a fixed value or a runtime input.

**Transition requires a Jira workflow**

If the issue is not part of a Jira workflow, or the workflow has no matching transition from the current status, the step fails.
* * *

## Runtime inputsDirect link to heading(runtime-inputs)

You can set any field as a runtime input, including **Issue Key**, **Transition Status**, **Transition Name**, and the fields that Harness loads from Jira. When you run the pipeline, the run form lists each runtime input and validates it before the pipeline starts.

Consider the following behavior:
- **Dynamic fields**: Fields that load their options from Jira can be the only runtime inputs on the step. Harness loads the options when you run the pipeline.
- **Dependent fields**: Fields whose options depend on another field can be runtime inputs. Harness loads the options after you provide the value that they depend on.
- **Status and transition**: When you set **Transition Status** and **Transition Name** as runtime inputs, Harness loads the available statuses and transitions for the issue.
- **Multiple stages**: Runtime inputs are isolated per step. The values, options, and dependencies of a Jira Update Issue step in one stage are not shared with the same step in another stage.
* * *

## View the updated issueDirect link to heading(view-the-updated-issue)

After the pipeline runs, select the **Jira Update Issue** step in the execution view, and then select the **Output** tab. The tab lists the fields of the updated issue, including the issue URL. Open the URL in a browser to view the issue in Jira.
* * *

## LimitationsDirect link to heading(limitations)

The step has the following limitations.
- Harness supports Jira fields of type `User`, `Option`, `Array`, `Any`, `Number`, `Date`, and `String`.
- Harness does not support Jira fields that manage issue links or attachments.
- The step updates standard Jira issue fields. It does not update the **Deployment** or **Build** fields on the **Development** tab of the issue.
- To set a field that the step does not support, use an HTTP step that calls the Jira API.
* * *

## YAML referenceDirect link to heading(yaml-reference)

The following table lists all supported keys for the `jiraUpdate` step.

Key

Required

Type

`connector`

Yes

string

Identifier of the Jira connector. Use `account.`, `org.`, or no prefix for the matching scope.

`issue`

Key of the Jira issue to update, for example, `PROJ-1234`.

No

list

Jira fields to change. Each entry maps a Jira field name to its value, for example, `- Description: Updated from Harness`.

Status to move the issue to.

Name of the workflow transition to run.

Log verbosity: `info`, `warn`, `error`, `debug`, `trace`. Default: `info`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Jira create step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-create.md) to create the issue that this step updates.
- Go to [Jira approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md) to gate a pipeline on a Jira issue.
- Go to [Add a Jira connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) to set up the required connector.
- Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review all step types.

| [Previous Jira create step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-create.md) | [Next ServiceNow create step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-create.md) |

Last updated 4 days ago

Was this helpful?
```
pipeline:
 id: jira_update_pipeline
 name: Jira Update Pipeline
 description: Updates a Jira issue.
 stages:
  - name: my-stage
   id: my_stage
   steps:
    - name: Jira Update Issue
     id: jira_update_issue
     deploy:
      # Template that updates the issue
      uses: jiraUpdate
      with:
       # Required. Jira connector, with its scope prefix
       connector: account.my-jira-connector
       # Required. Key of the issue to update
       issue: PROJ-1234
       # Optional. Jira fields to change on the issue
       fields:
        - Description: Updated from Harness
       # Optional. Status to move the issue to
       status: In Progress
       # Optional. Workflow transition to run
       transition: Start Progress
       # Optional. One of info, warn, error, debug, trace. Default is info
       log_level: info
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Jira Update Issue** step updates an existing Jira issue from a pipeline. You identify the issue by its key, and then change its fields, move it to a new status, or run a workflow transition.