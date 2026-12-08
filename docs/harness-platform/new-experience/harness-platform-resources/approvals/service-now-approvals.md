---
title: "service-now-approvals"
path: /harness-platform/new-experience/harness-platform-resources/approvals/service-now-approvals.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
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

In **Timeout**, enter how long you want Harness to try to complete the step before failing \(and initiating the stage or step [Failure Strategy](../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)\).

You can use `w` for week, `d` for day, `h` for hour, `m` for minutes, `s` for seconds, and `ms` for milliseconds. For example, `1d` is one day.

ServiceNow communication can take a few minutes. Do not use a brief timeout.

The maximum is 3w 3d 20h 30m. In **ServiceNow** **Connector,** create or select the [ServiceNow Connector](../../../../docs/platform/connectors/ticketing-systems/connect-to-service-now/index.md) you want to use.

Select the ServiceNow **Ticket Type**. Use the same type as the ticket you created in the Workflow.

Enter the ServiceNow **Ticket Number**.

In **Retry Interval**, set how long the step should wait to fetch details again for calculating Approval or Rejection criteria.

#### Set ServiceNow approval criteriaDirect link to heading(set-servicenow-approval-criteria)

The **Approval Criteria** in the step determines if the Pipeline or stage is approved or rejected. Define the approval criteria using the ServiceNow status items.



ServiceNow approval criteria

Whether the Pipeline/stage stops executing depends on the stage or step [Failure Strategy](../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md). You can specify criteria using **Conditions** and/or **JEXL Expression**. If you use them in combination, they both must evaluate to `True` for the step to be successful.

In **Conditions**, you can use the ServiceNow ticket related fields to define approval criteria. Four supported operators are `=`, `!=`, `in`, and `not in`. For example,
- The condition for the `State` field to be in `Resolved`, `Closed`, or `Cancelled` can be specified as:

- The condition for the `State` field to not be in either `New`, `In Progress`, or `On Hold` can be specified as:

- The condition for the `State` field to be in `Resolved`, `Closed`, or `Cancelled` without fixed `Ticket Type` can be specified as:


**Important**

Multiple conditions with the same Jira field are not allowed. Such use cases can be solved using `in`, `not in` operators, or **JEXL Expression**.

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
- [Delegate Selector](../../../../docs/platform/delegates/manage-delegates/select-delegates-with-selectors/index.md)
- [Step Skip Condition Settings](../../../../docs/platform/pipelines/step-skip-condition-settings.md)
- [Step Failure Strategy Settings](../../../../docs/platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)

#### Apply and test the ServiceNow approvalDirect link to heading(apply-and-test-the-servicenow-approval)

Click **Apply Changes**. The ServiceNow approval step is added to the stage.

Run the Pipeline.

When the ServiceNow Approval step is reached, you can see its approval and rejection criteria:



ServiceNow Approval step showing approval and rejection criteria during execution

#### ServiceNow ticket expressionsDirect link to heading(servicenow-ticket-expressions)

You can use `<+ticket>` to refer to the value in the **JEXL Expression** setting.

For example, `<+ticket.state.displayValue> == "New"` in the Approval Criteria, **JEXL Expression** checks to see if the status of the ticket is **New.**



JEXL expression checking that the ticket state is New

`state` is a ticket field. You can use any ticket field.

#### Refresh ServiceNow status during executionDirect link to heading(refresh-servicenow-status-during-execution)

You can do a **manual status refresh** in the Pipeline Studio Execution view.

When the step is waiting for a response from ServiceNow, you can use the **Refresh** button to immediately fetch the **latest status of the approval ticket** instead of waiting for the polling interval.

Use the refresh option when:
- The approval condition in ServiceNow was updated after the step began execution.
- You need quicker response handling for fast-track approvals such as incident mitigations or emergency changes.

To use the refresh button:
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
- For more information about approval log limitations, go to [Deployment logs and limitations](../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-logs-and-limitations.md).

| [Previous Adding Jira approval stages and steps](../../../../harness-platform/new-experience/harness-platform-resources/approvals/adding-jira-approval-stages.md) | [Next Adding custom approval stages and steps](../../../../harness-platform/new-experience/harness-platform-resources/approvals/custom-approvals.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can use ServiceNow tickets to approve or reject a Pipeline or stage at any point in its execution.

During deployment, a ServiceNow ticket's fields are evaluated according to the criteria you define, and its approval/rejection determines if the Pipeline or stage may proceed.

Approvals can be added as stages or in-between stage steps to prevent stage execution from proceeding without approval.

For example, in a [Kubernetes Blue Green Deployment](../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/kubernetes/kubernetes-executions/create-a-kubernetes-blue-green-deployment.md), you might want to add an approval step between the Stage Deployment step, where the new app version is deployed to the staging environment, and the Swap Primary with Stage step, where production traffic is routed to the pods for the new version.