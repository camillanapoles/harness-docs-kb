---
title: "using-jira-and-service-now-approval-steps-in-cd-stages"
path: /continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-jira-and-service-now-approval-steps-in-cd-stages.md
depth: 5
in_degree: 3
out_degree: 9
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to in a Jira Approval stage or a Continuous Delivery stage
- How to from a Jira Create or Jira Update step
- How to with conditions or a JEXL expression
- How to in an Approval stage
- How to after the step approves or rejects
* * *

## Before you beginDirect link to heading(before-you-begin)

Create the connector for the ticketing system the approval step reads:
- **Jira connector**: Go to [Connect to Jira](../../../../../harness-platform/use-harness-platform/connectors/ticketing-systems/connect-to-jira.md) to create the connector. Go to [Create Jira issues in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/create-jira-issues-in-cd-stages.md) and [Update Jira issues in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/update-jira-issues-in-cd-stages.md) when the approval evaluates an issue those steps create.
- **ServiceNow connector**: Go to [Connect to ServiceNow](../../../../../harness-platform/use-harness-platform/connectors/ticketing-systems/connect-to-service-now.md) to create the connector.
* * *

## Jira approval stages and stepsDirect link to heading(adding-jira-approval-stages-and-steps)

You can use Jira issues to approve or reject a Pipeline or stage at any point in its execution.

During deployment, a Jira issue's fields are evaluated according to criteria you define and its approval/rejection determines if the Pipeline or stage may proceed.

The **Jira Approval** step can be added in a Jira Approval stage or in a Continuous Delivery stage. The Jira Approval step prevents the stage execution from proceeding without an approval.

For example, in a [Kubernetes Blue Green Deployment](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-executions/create-a-kubernetes-blue-green-deployment.md), you might want to add an approval step between the Stage Deployment step, where the new app version is deployed to the staging environment, and the Swap Primary with Stage step, where production traffic is routed to the pods for the new version.

To create or update Jira issues, go to [Create Jira issues in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/create-jira-issues-in-cd-stages.md) and [Update Jira issues in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/update-jira-issues-in-cd-stages.md).

#### Visual summaryDirect link to heading(visual-summary)

The following video shows you how to use the Jira Create, Jira Update, and Jira Approval steps:

Use the Jira Create, Jira Update, and Jira Approval steps

#### LimitationsDirect link to heading(limitations)

The Jira Approval step reads a limited set of Jira field types:
- Harness supports only Jira fields of type `Option`, `Array`, `Any`, `Number`, `Date`, and `String`. Harness does not integrate with Jira fields that manage users, issue links, or attachments. This means that Jira fields like Assignee and Sprint are not accessible in the Harness Jira integration.
- Array-type fields \(such as **Labels**\) cannot be used in the **Conditions** section of approval criteria. Only string and option-type fields are supported for key-value criteria. To evaluate array-type fields, use JEXL expressions in the **JEXL Expression** field instead. For example, to check if a label exists, use `<+issue.Labels>.indexOf('your-label') >= 0`.

#### Jira approval stages and stepsDirect link to heading(review-jira-approval-stages-vs-steps)

You can use Jira Approvals in two ways:
- **Jira Approval step**: You can add a Jira Approval step to any Continuous Delivery or Approval stage.
- **Jira Approval stage**: The Jira Approval stage includes Jira Create, Jira Approval, and Jira Update steps:



Jira Approval stage with Jira Create, Jira Approval, and Jira Update steps

You do not need to use the Jira Create and Jira Update steps with the Jira Approval step, but they are included in the Jira Approval stage because the stage is meant to create a Jira issue, approve or reject based on its settings, and then update the Jira issue in one stage.

You can also use the Jira Create, Jira Approval, and Jira Update steps within a non-Approval stage.

The Jira Create and Jira Update steps are described in other topics. This topic describes the Jira Approval step only.

See:
- [Create Jira Issues in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/create-jira-issues-in-cd-stages.md)
- [Update Jira Issues in CD Stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/update-jira-issues-in-cd-stages.md)

#### Add a Jira Approval stepDirect link to heading(step-1-add-a-jira-approval-step)

In a CD or Approval stage, click **Add Step**, and then click **Jira Approval**.

When you add a Jira Approval stage, Harness automatically adds Jira Create, Jira Approval, and Jira Update steps. This topic covers only the Jira Approval step.

In **Name**, enter a name that describes the step.

In **Timeout**, enter how long you want Harness to try to complete the step before failing \(and initiating the stage or step [Failure Strategy](../../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)\).

You can use `w` for week, `d` for day, `h` for hour, `m` for minutes, `s` for seconds, and `ms` for milliseconds. For example, `1d` is one day.

Jira communication can take a few minutes. Do not use a brief timeout.

The maximum is 3w 3d 20h 30m. In **Jira Connector**, create or select the [Jira Connector](../../../../../docs/platform/connectors/ticketing-systems/connect-to-jira/index.md) to use.

In **Project**, select the Jira project that contains the issue you want to evaluate.

In **Issue Key**, enter the Jira issue key of the issue you want to evaluate.

In **Retry Interval**, set how long the step should wait to fetch details again for calculating Approval or Rejection criteria.

#### Pass Jira issue keys with expressionsDirect link to heading(passing-jira-issue-keys-using-expressions)

In **Issue Key**, you can use an expression to reference the issue key from another Jira Create or Jira Update step.

Example pipeline

The following example shows a Jira Create step \(with the Id `Jira_Create`\) and two subsequent Jira Update steps, JiraUpdate\_1 and JiraUpdate\_2.

JiraUpdate\_1 references the issue key from the Jira Create step using the expression `<+pipeline.stages.Jira_Stage.spec.execution.steps.Jira_Create.issue.key>`.

JiraUpdate\_2 references the issue key from JiraUpdate\_1 using the expression `<+execution.steps.JiraUpdate_1.spec.issueKey>`, but it could also use the expression `<+pipeline.stages.Jira_Stage.spec.execution.steps.Jira_Create.issue.key>`.

The following video demonstrates how to pass an issue key:

Pass a Jira issue key between steps

The expression follows the format `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.issue.key>`.

**Important**

The Jira Create or Jira Update step you want to reference must be **before** the Jira Update step that references it in the pipeline and stage.

There are two ways to get the information for the expression:
- **Use the standard expression**: In the Jira Update step **Issue Key**, select **Expression**, and then paste the expression `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.issue.key>` with the correct `STAGE_ID` and `STEP_ID` values for the Jira Create step that creates the issue key.

Expression option selected for the Issue Key field
When the Jira **Create** step is open in Pipeline Studio, copy the `STAGE_ID` and `STEP_ID` values from the browser URL: `stageId=STAGE_ID&sectionId=EXECUTION&stepId=steps.0.step.STEP_ID`.
For example, `stageId=Jira_Stage&sectionId=EXECUTION&stepId=steps.0.step.Jira_Create`.
- **Copy the expression from an executed step**: Select a successful execution, and click the Jira Create step in the execution.
 - Click the **Output** tab, locate the **Key** setting, and click the copy button.

Output tab showing the issue key to copy
Now you have the expression that references the issue key from this step.
Go back to the Jira Update step. Select **Edit Pipeline**.
In **Issue Key**, select **Expression**.

Expression pasted into the Issue Key field
In **Issue Key**, paste in the expression you copied from the previous Jira Create/Update step.

With either method, the Jira Update step will use the issue created by the Jira Create step.

A Jira Create step creates a new, independent Jira issue every time it runs. If you use the same issue ID in Jira Approval, each run approves a new issue.

#### Set approval criteriaDirect link to heading(step-2-set-approval-criteria)

The **Approval Criteria** in the step determines if the Pipeline or stage is approved or rejected.



Approval criteria with conditions and a JEXL expression

In **Conditions**, use the Jira field, operator, and value to define approval criteria. Four supported operators are `=`, `!=`, `in`, and `not in`. For example:
- The condition for the `Status` field to be in `Approved`, `Done`, or `Published` can be specified as:

- The condition for the `Status` field to not be in either `Blocked`, `Invalid`, or `To Do` can be specified as:

- The condition for the `Status` field to be in `Approved`, `Done`, or `Published` without `Issue Type` can be specified as:


Multiple conditions with the same Jira field are not allowed. Such use cases can be solved using `in`, `not in` operators, or **JEXL Expression**.

In **JEXL Expression**, you can use [JEXL expressions](https://commons.apache.org/proper/commons-jexl/reference/syntax.md). You can use a JEXL expression if the field is set to **Fixed value**, **Runtime input**, or **Expression**.

**Using JEXL expressions for array-type fields**

Array-type fields like **Labels** cannot be evaluated using the **Conditions** section. Instead, use JEXL expressions to check these fields.

For example, to approve when a specific label exists on the Jira issue:

This expression returns `true` if the Labels array contains "your-label".

**Additional examples**:
- Check if Labels contains "fed":
- Check if Labels contains "approved" OR "verified":
- Check if Labels contains "high-priority" AND Status is "Done":

#### Set rejection criteriaDirect link to heading(option-set-rejection-criteria)

In **Optional Configuration**, in **Rejection Criteria**, you can define criteria for rejecting the approval.

#### Advanced settingsDirect link to heading(option-advanced-settings)
- [Step Skip Condition Settings](../../../../../docs/platform/pipelines/step-skip-condition-settings.md)
- [Step Failure Strategy Settings](../../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)

#### Apply and testDirect link to heading(step-3-apply-and-test)

Click **Apply Changes**. The Jira Update step is added to the stage.

Run the Pipeline.

When the Jira Approval step is reached, you can see its approval and rejection criteria:



Jira Approval step showing approval and rejection criteria during execution

You can also click the **JIRA Ticket Pending Approval** link to open the ticket.

The step can take a few minutes to receive information from Jira.

#### Issue expressionsDirect link to heading(review-issue-expressions)

You can use `<+issue>` to refer to the value in the **Issue Key** setting.

For example, `<+issue.Status> == "Done"` in the Approval Criteria **JEXL Expression** checks whether the status of the issue in **Issue Key** is **Done**:



JEXL expression checking that issue status is Done

`Status` is an issue field. You can use any issue field.

**Referencing JIRA fields with spaces or special characters**

When referencing JIRA custom fields that contain spaces or special characters in their names, you must enclose the field name in **single quotes** \(`'`\) within the Harness expression. Without quotes, the expression evaluation will fail.

**Examples**:

**Fields with spaces, correct syntax**:

**Fields without spaces, no quotes needed**:

**Complex expression combining both**:

This expression checks if:
- The "Risk Level" custom field equals "High" AND the Labels field contains "crm-approved", OR
- The "Risk Level" custom field equals "Low"

**Incorrect syntax \(the expression fails\)**:
- Use single quotes \(`'`\) around field names that contain spaces or special characters
- Standard field names without spaces \(like `Status`, `Priority`, `Labels`\) do not require quotes
- For better readability, use the custom field name with quotes rather than the `customfield_XXXX` identifier

#### Refresh status during executionDirect link to heading(manual-refresh-during-execution)

You can do a **manual status refresh** in the Pipeline Studio Execution view.

When the step is waiting for a response from Jira, you can use the **Refresh** button to immediately fetch the **latest status of the approval ticket** instead of waiting for the polling interval.

Use the refresh option when:
- The approval condition in Jira was updated after the step began execution.
- You need quicker response handling for fast-track approvals such as incident mitigations or emergency changes.

To use the refresh button:
- Execute a pipeline with a Jira Approval step.
- In the Pipeline Studio Execution view, locate the approval step.
- If the step is in a waiting state, click the Refresh button.
- The step re-evaluates the condition and proceeds if the criteria are met.

#### NotesDirect link to heading(notes)
- To add comments in you can use **Comment** key. Use `\\` for line breaks.



Comment key used to add a comment on the Jira issue
- For more information about approval log limitations, go to [Deployment logs and limitations](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-logs-and-limitations.md).
* * *

## ServiceNow approval steps and stagesDirect link to heading(adding-servicenow-approval-steps-and-stages)

You can use ServiceNow tickets to approve or reject a Pipeline or stage at any point in its execution.

During deployment, a ServiceNow ticket's fields are evaluated according to the criteria you define, and its approval/rejection determines if the Pipeline or stage may proceed.

Approvals can be added as stages or in-between stage steps to prevent stage execution from proceeding without approval.

#### ServiceNow approval stages and stepsDirect link to heading(review-servicenow-approval-stages-vs-steps)

You can use ServiceNow Approvals in two ways:
- **ServiceNow Approval step**: You can add a ServiceNow Approval step to any pipeline or Approval stage.
- **ServiceNow Approval stage**: The ServiceNow Approval stage.

ServiceNow Approval stage

#### UTC timezone onlyDirect link to heading(utc-timezone-only)

The ServiceNow API only allows date time and time values in the UTC timezone. Consequently, input for any datetime/time fields in Harness ServiceNow steps must be provided in UTC format irrespective of time zone settings in your ServiceNow account.

The timezone settings govern the display value of the settings not their actual value.

The display values in the Harness UI depend on ServiceNow timezone settings.

#### Add an approval stepDirect link to heading(step-add-an-approval-step)

In your Pipeline, click **Add Stage**.



Add Stage in the pipeline

Click **Approval**. The Stage settings appear.



Approval selected as the stage type

In **Name**, enter a name for your Stage and select **ServiceNow** as approval type. Click **Setup Stage**. The pipeline appears.

In the pipeline, click **ServiceNow Approval.** The **ServiceNow Approval** settings appear.



ServiceNow Approval step settings

ServiceNow communication can take a few minutes. Do not use a brief timeout.

The maximum is 3w 3d 20h 30m. In **ServiceNow** **Connector,** create or select the [ServiceNow Connector](../../../../../docs/platform/connectors/ticketing-systems/connect-to-service-now/index.md) you want to use.

Select the ServiceNow **Ticket Type**. Use the same type as the ticket you created in the Workflow.

Enter the ServiceNow **Ticket Number**.

#### Set ServiceNow approval criteriaDirect link to heading(set-servicenow-approval-criteria)

The **Approval Criteria** in the step determines if the Pipeline or stage is approved or rejected. Define the approval criteria using the ServiceNow status items.



ServiceNow approval criteria

Whether the Pipeline/stage stops executing depends on the stage or step [Failure Strategy](../../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md). You can specify criteria using **Conditions** and/or **JEXL Expression**. If you use them in combination, they both must evaluate to `True` for the step to be successful.

In **Conditions**, you can use the ServiceNow ticket related fields to define approval criteria. Four supported operators are `=`, `!=`, `in`, and `not in`. For example,
- The condition for the `State` field to be in `Resolved`, `Closed`, or `Cancelled` can be specified as:

- The condition for the `State` field to not be in either `New`, `In Progress`, or `On Hold` can be specified as:

- The condition for the `State` field to be in `Resolved`, `Closed`, or `Cancelled` without fixed `Ticket Type` can be specified as:


In **JEXL Expression**, you can use [JEXL expressions](https://commons.apache.org/proper/commons-jexl/reference/syntax.md). You can use a JEXL expression if the field is set to **Fixed value** or **Expression**.

#### Set ServiceNow rejection criteriaDirect link to heading(set-servicenow-rejection-criteria)

In **Optional Configuration**, in **Rejection Criteria**, you can define criteria for rejecting the approval. Define the rejected criteria using the ServiceNow status items.

If you add rejection criteria, it is used in addition to the settings in **Approval Criteria**.

#### Approval change windowDirect link to heading(option-approval-change-window)

In **Approval Change Window**, use **Window Start** and **Window End** values to specify the window in which Harness will proceed with the deployment. Once this step is approved, Harness proceeds with deployment if the current time is within this window. The values that appear depend on the type selected in **Ticket Type**.



Approval change window start and end

The start and end times use the time zone set in the ServiceNow account selected in the ServiceNow Connector.

#### ServiceNow advanced settingsDirect link to heading(servicenow-advanced-settings)

In **Advanced**, you can use the following options:
- [Delegate Selector](../../../../../docs/platform/delegates/manage-delegates/select-delegates-with-selectors/index.md)
- [Step Skip Condition Settings](../../../../../docs/platform/pipelines/step-skip-condition-settings.md)
- [Step Failure Strategy Settings](../../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)

#### Apply and test the ServiceNow approvalDirect link to heading(apply-and-test-the-servicenow-approval)

Click **Apply Changes**. The ServiceNow approval step is added to the stage.

When the ServiceNow Approval step is reached, you can see its approval and rejection criteria:



ServiceNow Approval step showing approval and rejection criteria during execution

#### ServiceNow ticket expressionsDirect link to heading(servicenow-ticket-expressions)

You can use `<+ticket>` to refer to the value in the **JEXL Expression** setting.

For example, `<+ticket.state.displayValue> == "New"` in the Approval Criteria, **JEXL Expression** checks to see if the status of the ticket is **New.**



JEXL expression checking that the ticket state is New

`state` is a ticket field. You can use any ticket field.

#### Refresh ServiceNow status during executionDirect link to heading(refresh-servicenow-status-during-execution)

When the step is waiting for a response from ServiceNow, you can use the **Refresh** button to immediately fetch the **latest status of the approval ticket** instead of waiting for the polling interval.
- The approval condition in ServiceNow was updated after the step began execution.
- You need quicker response handling for fast-track approvals such as incident mitigations or emergency changes.
- Execute a pipeline with a ServiceNow Approval step.
- In the Pipeline Studio Execution view, locate the approval step.
- If the step is in a waiting state, click the Refresh button.
- The step re-evaluates the condition and proceeds if the criteria are met.

#### OutputDirect link to heading(output)

Regardless of whether the step is approved or rejected, the **ServiceNow approval step** provides outputs that reference the details of the step, such as:
- `ticketType`
- `ticketNumber`
- `Approval Criteria`
- `Rejection Criteria`
- `Conditions`
- `hasApprovalCriteriaMet`
- `hasRejectionCriteriaMet`

These outputs can be used as **output variables** and referenced in subsequent steps or stages.

Here are a few expression examples that can be used to fetch the output values:
- **ticketType**: `<+pipeline.stages.stage.spec.execution.steps.ServiceNowApproval_1.output.ticketType>`
- **ticketNumber**: `<+pipeline.stages.stage.spec.execution.steps.ServiceNowApproval_1.output.ticketNumber>`
- **approvalCriteria**: `<+pipeline.stages.stage.spec.execution.steps.ServiceNowApproval_1.output.approvalCriteria.type>`
- **rejectionCriteria**: `<+pipeline.stages.stage.spec.execution.steps.ServiceNowApproval_1.output.rejectionCriteria.type>`



ServiceNow approval step output variables in the execution logs

#### LogsDirect link to heading(logs)

You can also view detailed logs that describe why the validation **failed** or **succeeded** in the **ServiceNow approval step**.

Here are examples of logs for different scenarios:
- **Log example for an approved step**:
The logs show the approval criteria on which the step was approved and the evaluating condition.

- **Log example for a rejected step**:
The logs show the rejection criteria on which the step was rejected and the evaluating condition.

- **Log example for using JEXL expression in approval criteria**:
The logs show the JEXL expression on which the step is approved or rejected and how the condition is evaluated.


#### Custom table supportDirect link to heading(custom-table-support)

For details, go to **Custom table support** in .

#### ServiceNow notesDirect link to heading(servicenow-notes)
* * *

## Next stepsDirect link to heading(see-also)
- [Using manual Harness approval stages](../../../../../harness-platform/use-harness-platform/approvals/adding-harness-approval-stages.md): Approve or reject a pipeline with a Harness user group.
- [Using manual Harness approval steps in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md): Add a Harness Approval step in a Continuous Delivery stage.

| [Previous Using manual Harness approval steps in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md) | [Next Approvals and Ticketing FAQs](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/approvals-and-ticketing-faqs.md) |

Last updated 4 days ago

Was this helpful?
```
pipeline:
 name: Jira
 identifier: Jira
 projectIdentifier: CD_Docs
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: Jira Stage
    identifier: Jira_Stage
    description: ""
    type: Approval
    spec:
     execution:
      steps:
       - step:
         name: Jira Create
         identifier: Jira_Create
         type: JiraCreate
         timeout: 5m
         spec:
          connectorRef: Jira
          projectKey: TJI
          issueType: Bug
          fields:
           - name: Summary
            value: test for doc
       - step:
         type: JiraUpdate
         name: JiraUpdate_1
         identifier: JiraUpdate_1
         spec:
          connectorRef: Jira
          issueKey: <+pipeline.stages.Jira_Stage.spec.execution.steps.Jira_Create.issue.key>
          transitionTo:
           transitionName: ""
           status: In Progress
          fields: []
         timeout: 10m
       - step:
         type: JiraUpdate
         name: JiraUpdate_2
         identifier: JiraUpdate_2
         spec:
          connectorRef: Jira
          issueKey: <+execution.steps.JiraUpdate_1.spec.issueKey>
          transitionTo:
           transitionName: ""
           status: Will Not Fix
          fields: []
         timeout: 10m
    tags: {}
```
```
<+issue.Labels>.indexOf('your-label') >= 0
```
```
<+issue.Labels>.indexOf('fed') >= 0
```
```
<+issue.Labels>.indexOf('approved') >= 0 || <+issue.Labels>.indexOf('verified') >= 0
```
```
<+issue.Labels>.indexOf('high-priority') >= 0 && <+issue.Status> == "Done"
```
```
<+issue.'Risk Level'> == "High"
<+issue.'1-line Update'> == "test"
<+issue.'Remaining Estimate'> == "2h"
```
```
<+issue.Priority> == "P1"
<+issue.Status> == "Done"
<+issue.Description> == "new description"
```
```
((<+issue.'Risk Level'> == "High") && (<+issue.Labels>.indexOf('crm-approved') >= 0)) || (<+issue.'Risk Level'> == "Low")
```
```
<+issue.Risk Level> == "High" // FAILS - no quotes around field name with space
<+issue.customfield_1234> == "High" // May work for custom field IDs, but use field names with quotes for better readability
```
```
<+issue.Priority> == "P1" && <+issue."1-line Update"> == "test" && <+issue."Remaining Estimate"> == "2h" && <+issue.Description> == "new description"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Add an approval stage, or an approval step in a stage, and use a Jira issue or a ServiceNow ticket as the criteria to approve or reject.

Go to [Ticketing systems](../../../../../docs/platform/connectors/ticketing-systems/index.md) to connect Jira or ServiceNow.