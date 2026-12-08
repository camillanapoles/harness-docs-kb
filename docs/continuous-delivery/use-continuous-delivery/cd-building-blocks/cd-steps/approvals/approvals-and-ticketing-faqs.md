---
title: "Deny a pipeline if an Approval step is missing approver inputs"
path: /continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/approvals-and-ticketing-faqs.md
depth: 5
in_degree: 1
out_degree: 7
images_b64: 0
---
# Deny a pipeline if an Approval step is missing approver inputs
deny[msg] {
stage := input.pipeline.stages[_].stage
step := stage.spec.execution.steps[_].step
step.type == "HarnessApproval"
count(step.spec.approverInputs) == 0
msg := sprintf("Approval step '%s' in stage '%s' is missing approver inputs", [step.name, stage.name])
}
```
```
<https://github.com/harness/guestbook/blob/main/.harness/inputover.yaml | Version>
```
```
<+<+stage.variables.groups>.split(",")>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic answers common questions about Harness approval steps, Jira, and ServiceNow in Continuous Delivery pipelines. Go to [Approvals](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals.md) to browse the approval topics.
* * *

## Jira integrationDirect link to heading(jira-integration)

How can Harness check that Jira sub-tickets are closed before the approval process runs?

Call the Jira issue endpoint. In the response, check whether the `subtask` field is populated for the main issue. Take the subtask issue keys from that response and loop over them to read each sub-ticket status. You can then tell whether the sub-tickets are closed before the Harness approval continues.

Can you use an existing Jira instance for deployment processes and approvals without creating a duplicate ticket?

Yes. Use the Approval and Update steps, and omit the Create step. Set the Jira issue key as a runtime input so you can enter the issue key when the process starts.

How do you trigger a pipeline that creates a Jira issue from a Python script on AWS Lambda and pass the Jira issue description?

Execute the pipeline with the [execute pipeline with input set list API](https://apidocs.harness.io/tag/Pipeline-Execute#operation/postPipelineExecuteWithInputSetList).

In that pipeline, add a Jira Update step and set the issue details there. Go to [Update Jira issues in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems/update-jira-issues-in-cd-stages.md) to configure the Update step.

How do you provide the Jira project as an expression on the Jira approval step?

You cannot. On the Jira approval step, the Jira project field supports a fixed value or a runtime input. Expressions are not supported.

Can you transition a Jira issue to any status with the Update step?

No. Jira allows only the transitions defined in the project workflow. A status can move only to the statuses that workflow allows.

How do you add a comment with a Jira step?

Use `Comment` as the key. Use `\\` to add line breaks.

Does the Jira connector work with Jira Cloud without a delegate?

No. You need a delegate to set up the Jira connector. A platform-based Jira connector is not planned.

What Jira date fields does Harness support?

Harness supports the Baseline End Date and Start Date Time fields.

What is the issue link field in Jira used for?

The issue link field supports parent links. The Jira Create step can then create an issue with an existing issue as its parent.

Can you update Jira issues in Harness?

Yes. You can update Jira issues, and you can add Jira approval stages and steps.
* * *

## ServiceNow integrationDirect link to heading(servicenow-integration)

Why might creating a ServiceNow ticket from a template fail?

Check both of the following:
- The Harness app is installed in the ServiceNow instance used by this connector.
- The integrated user has the `x_harne_harness_ap.integration_user_role` role.

Go to for the ServiceNow user role.
* * *

## Harness approval stepsDirect link to heading(harness-approval-steps)

How can you limit approval to specific people?

Create a user group and select that user group on the approval stage. Only members of that group can approve the execution. Go to to choose the group.

Why does the Harness Approval API return "No approval found for execution"?

The API returns approval details only when an approval step is pending. If no execution is waiting for approval, **No approval found for execution** is the expected message.

If two services use the same pipeline template, does approving one execution reject the other?

No. The pipelines run independently. You supply different services at runtime, including when the services are in the same project or in different projects.

How do you keep the manual approval step message format in the email body?

Emails are rendered as HTML. Add HTML tags to the approval step message. Those tags are rendered in the email body.

What events can trigger notifications in Harness pipelines?

Notifications can be triggered for pipeline start, pipeline success, pipeline failure, specific workflow steps, and manual approvals. You choose which of these events send a notification.

If Auto-Reject previous deployments paused in this step on approval is set, and two services use the same pipeline template, does approving one reject the other?

No. If `service1` and `service2` in the same project use the same pipeline template and both are waiting at the approval step, the executions run independently. The template is given different services at runtime.

How can you show more detail in an approval step for the approver?

Select **Include stage execution details in approval**. Approvers then see the execution history for this pipeline, which they can use when they approve or reject.

Can you use a custom approval step that runs a script, calls Jira, and fails when the issue count is greater than 0?

No. This is not available for Jira yet. It applies only to Harness approvals.

What is the time limit for a pipeline execution?

A single pipeline run can last 35 days on a paid plan, and 4 hours on a free plan with a verified account.

These limits apply for three reasons:
- Concurrent and queued executions are limited. A pipeline that runs or waits for days or weeks uses capacity that other projects in the account need, and it delays the queue.
- A pipeline that runs for a long time is usually waiting on an approval, a test result, or a deployment that took longer than expected. A shorter timeout shows that the workflow did not finish, instead of waiting with no end.
- Long-running pipelines reduce the availability of Harness resources.

Go to [Deployment logs and limitations](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-logs-and-limitations.md) for deployment limits. Go to [Pipeline settings](../../../../../harness-platform/use-harness-platform/pipelines/pipeline-settings.md) for account pipeline limits.

Can you use environment or infrastructure variables as the skip condition for an approval stage?

No, not when approval is its own stage. That stage can use account, organization, project, or pipeline variables only.

Yes, when the approval is a step inside a Deploy stage. That step can also use environment and infrastructure variables.

When one pipeline deploys multiple services, how do you use one service and its artifact from the previous stage in an approval stage that should run only once?

Use the expressions for that service output variables from the previous stage. Use the same expression in the next service artifact.

How do you add line breaks when an approval step description uses an expression?

Use the expression `\\` or `\u000a`.

If an approval step times out, can the deployment continue?

Yes. Use a failure strategy to move the pipeline forward when the approval step times out. On the approval step, open **Advanced**, then **Failure Strategy**, and select **Mark as Success**. The step succeeds and the pipeline continues to the next step.

Does Harness roll back automatically when a production deployment fails, or do you start the rollback manually?

You can roll back manually, automatically, or with a hybrid of the two. The hybrid starts the rollback automatically and waits for approval before it proceeds.

Post-deployment rollback is the manual option. Use it when a deployment met the technical success criteria and you still want to roll it back.

Rollback as a failure strategy is the automatic option. If execution fails after a deployment to the environment, the failure strategy starts the rollback. The rollback can be a custom flow or a flow Harness generates.

How do you mark the pipeline successful when an approval is rejected?

Perform the following steps to mark the pipeline successful when an approval is rejected:
1. Open the **Advanced** tab of the pipeline.
2. Open **Failure Strategy**.
3. In **On Failure of type**, select **Approval Rejection**.
4. Select **Perform Action**.
5. Select **Mark as Success**.

Can a manual approval stage require approver inputs?

Approver inputs are optional by default. You can enforce a policy that stops the pipeline when the approver input is missing. Apply this policy on the pipeline On Run or On Save event:

Does Harness provide pause and resume for a pipeline?

Yes. Pause and resume is controlled by the feature flag `PIE_DEPRECATE_PAUSE_INTERRUPT_NG`. Harness does not plan to remove the feature. Because of its complexity, use Harness Approval steps instead. Go to [Using manual Harness approval steps in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md) for the approval step.

Will the approval API support service account keys?

Not yet. Authentication supports user API keys only. Service account authentication is in development as a feature request.

Can you insert a Markdown hyperlink in the approval message?

In Slack, separate the link and the text with `|`. Put the link and the text inside `<>`.

Replace the URL and the version with your values:

Do approval emails in a child pipeline link to the parent pipeline execution?

No. The approval message links to the child pipeline, not the parent pipeline.

Which pipeline statuses count as concurrent active pipeline executions?

Concurrent active pipeline executions include active and in-progress executions. That includes executions paused by a Wait step or an approval step. There are plans to exclude pipelines that are waiting for approval.

Can you see who marks a Wait step as success or failure?

Use a Harness approval step in addition to the Wait step for this case. You can also set a failure strategy if the step times out. Go to [Using manual Harness approval steps in CD stages](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-harness-approval-steps-in-cd-stages.md) for the approval step.

How do you pass one user group, or several user groups, into an approval stage?

Set **User Groups** on the approval stage to `combined`. You can then pass a list of user groups. Harness expects a list, so a plain string does not work. Pass this expression:

The `groups` variable can be one group or a list of groups. Both of these values work:
- `groupA,groupB,groupC`
- `group1`

| [Previous Using Jira and ServiceNow approval steps in CD pipelines](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/approvals/using-jira-and-service-now-approval-steps-in-cd-stages.md) | [Next Ticketing systems](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/ticketing-systems.md) |

Last updated 4 days ago

Was this helpful?
```
package pipeline