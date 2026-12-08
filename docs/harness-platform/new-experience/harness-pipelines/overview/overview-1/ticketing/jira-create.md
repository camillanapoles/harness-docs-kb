---
title: "jira-create"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-create.md
depth: 6
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a stage
- How to
- How to using fixed values or runtime inputs
- How to when you run the pipeline
- How to and which apply
- The complete for `jiraCreate`
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Jira connector**: You need a Jira connector configured in Harness. Go to [Add a Jira connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) to create one.
- **Jira permissions**: The account behind the connector must be able to create issues in the Jira project that you select.
* * *

## Add the stepDirect link to heading(add-the-step)

Perform the following steps to add the Jira Create Issue step to a stage:
1. In Pipeline Studio, select **Add \+** in the stage card to open the **Add step** panel.
2. In **Find steps**, enter **Jira**.
3. Select **Jira Create Issue**.

The step panel opens. **Template version** is set to **Always use the stable version**.
* * *

## YAMLDirect link to heading(yaml)

The following example shows a Jira Create Issue step in a stage. Replace `account.my-jira-connector`, `PROJ`, and `Story` with your own values.

Each entry under `fields` maps a Jira field name to its value, for example, `Summary: Created from Harness`.
* * *

## Configure the stepDirect link to heading(configure-the-step)

### Required fieldsDirect link to heading(required-fields)

The following fields are required to configure the step.

Field

Description

**Name**

Display name for the step in the execution view.

**Jira Connector**

The Jira connector that authenticates to your Jira instance. Select the connector first. **Jira Project** and **Issue Type** stay disabled until you do.

**Jira Project**

The Jira project in which to create the issue. The list shows the projects that the connector can access.

**Issue Type**

The type of issue to create, for example, `Bug`, `Task`, or `Story`. The list depends on the selected project.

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

Jira fields to set on the new issue. Go to for details.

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

Select **Configure fields** to choose the Jira fields to set on the issue. The list of fields comes from the selected Jira project and issue type, so it changes when you change either one. Fields that Jira requires for the issue type are added for you.

You can set the value of each field in one of two ways:

Value type

Behavior

**Fixed value**

Harness uses the same value on every run.

**Runtime input**

Harness asks for the value when you run the pipeline.

### Parent issueDirect link to heading(parent-issue)

To create a sub-task, or to link the new issue to a parent, add the **Parent** field and enter the parent issue key, for example, `PROJ-123`.

### Edit a saved stepDirect link to heading(edit-a-saved-step)

When you reopen a saved step, the form loads the saved connector, project, issue type, and field values. If you change the project or issue type, review the field list. Fields that do not exist for the new combination are removed.
* * *

## Runtime inputsDirect link to heading(runtime-inputs)

You can set any field as a runtime input, including the **Jira Project**, **Issue Type**, and the fields that Harness loads from Jira. When you run the pipeline, the run form lists each runtime input and validates it before the pipeline starts.

Consider the following behavior:
- **Dynamic fields**: Fields that load their options from Jira, such as a list of versions, can be the only runtime inputs on the step. Harness loads the options when you run the pipeline.
- **Dependent fields**: Fields whose options depend on another field, such as a component that depends on the project, can be runtime inputs. Harness loads the options after you provide the value that they depend on.
- **Multiple stages**: Runtime inputs are isolated per step. The values, options, and dependencies of a Jira Create Issue step in one stage are not shared with the same step in another stage.
* * *

## View the created issueDirect link to heading(view-the-created-issue)

After the pipeline runs, select the **Jira Create Issue** step in the execution view, and then select the **Output** tab. The tab lists the fields of the new issue, including the issue key and the issue URL. Open the URL in a browser to view the issue in Jira.
* * *

## LimitationsDirect link to heading(limitations)

The step has the following limitations.
- Harness supports Jira fields of type `User`, `Option`, `Array`, `Any`, `Number`, `Date`, and `String`.
- Harness does not support Jira fields that manage issue links or attachments.
- To set a field that the step does not support, use an HTTP step that calls the Jira API.
* * *

## YAML referenceDirect link to heading(yaml-reference)

The following table lists all supported keys for the `jiraCreate` step.

Key

Required

Type

`connector`

Yes

string

Identifier of the Jira connector. Use `account.`, `org.`, or no prefix for the matching scope.

`project`

Key of the Jira project, for example, `PROJ`.

Name of the issue type, for example, `Story`.

No

list

Jira fields to set. Each entry maps a Jira field name to its value, for example, `- Summary: Created from Harness`.

Log verbosity: `info`, `warn`, `error`, `debug`, `trace`. Default: `info`.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Jira update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-update.md) to update an issue that this step created.
- Go to [Jira approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md) to gate a pipeline on a Jira issue.
- Go to [Add a Jira connector](../../../../../../harness-platform/new-experience/harness-platform-resources/connectors/ticketing-systems/add-jira-connector.md) to set up the required connector.
- Go to [Steps overview](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review all step types.

| [Previous Ticketing](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing.md) | [Next Jira update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-update.md) |

Last updated 4 days ago

Was this helpful?
```
pipeline:
 id: jira_create_pipeline
 name: Jira Create Pipeline
 description: Creates a Jira issue.
 stages:
  - name: my-stage
   id: my_stage
   steps:
    - name: Jira Create Issue
     id: jira_create_issue
     deploy:
      # Template that creates the issue
      uses: jiraCreate
      with:
       # Required. Jira connector, with its scope prefix
       connector: account.my-jira-connector
       # Required. Key of the Jira project
       project: PROJ
       # Required. Issue type available in the project
       issue_type: Story
       # Optional. Jira fields to set on the new issue
       fields:
        - Summary: Created from Harness
       # Optional. One of info, warn, error, debug, trace. Default is info
       log_level: info
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Jira Create Issue** step creates an issue in a Jira project from a pipeline. You select the Jira connector, project, and issue type, and then set the issue fields. Each run of the step creates a new issue.