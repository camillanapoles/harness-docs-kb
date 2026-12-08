---
title: "connect-to-a-ticketing-system"
path: /harness-ai/use-harness-platform/connectors/ticketing-systems/connect-to-a-ticketing-system.md
depth: 4
in_degree: 4
out_degree: 8
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)
- You can create a ticketing system connector at the Project, Organization, or Account scope.
- You need permission to create and edit connectors. For details, go to [Configure RBAC](../../../../harness-ai/use-harness-platform/platform-access-control/configure-rbac.md).
- If Harness connects to your ticketing system through a Harness Delegate, install and register a delegate before you configure the connector. For details, go to [Delegate overview](../../../../harness-ai/use-harness-platform/delegates/delegate/delegate-concepts/delegate-overview.md).
* * *

## Ticketing system connectorsDirect link to heading(ticketing-system-connectors)

Harness supports the following ticketing system connectors.
- [Jira connector](../../../../harness-ai/use-harness-platform/connectors/ticketing-systems/connect-to-jira.md): Connect Harness to Jira to create and update Jira issues, and to use Jira issues in Approval steps.
- [JSM connector](../../../../harness-ai/use-harness-platform/connectors/ticketing-systems/connect-to-jsm.md): Connect Harness to Jira Service Management \(JSM\) to create and update JSM tickets, and to use JSM tickets in Approval steps.
- [ServiceNow connector](../../../../harness-ai/use-harness-platform/connectors/ticketing-systems/connect-to-service-now.md): Connect Harness to ServiceNow to create and update ServiceNow tickets, and to use ServiceNow tickets in Approval steps.
* * *

## How Harness uses ticketing system connectorsDirect link to heading(how-harness-uses-ticketing-system-connectors)

Pipelines use a ticketing system connector in two ways:
- **CD steps**: A Jira Create, Jira Update, JSM Create, JSM Update, ServiceNow Create, or ServiceNow Update step uses the connector to open or modify a ticket as part of a stage, so the ticket reflects what the pipeline is doing.
- **Approval steps**: A Jira Approval, JSM Approval, or ServiceNow Approval step uses the connector to poll an existing ticket and hold the stage until the ticket reaches an approved status, so a pipeline cannot proceed without sign-off tracked in your ticketing system.
* * *

## Next stepsDirect link to heading(next-steps)
- [Create Jira issues in CD stages](../../../../docs/continuous-delivery/x-platform-cd-features/cd-steps/ticketing-systems/create-jira-issues-in-cd-stages/index.md): Create Jira issues from a Continuous Delivery stage.
- [Adding Jira Approval Stages and Steps](../../../../harness-ai/use-harness-platform/approvals/adding-jira-approval-stages.md): Use Jira issues to gate pipeline approvals.
- [ServiceNow Approval Stages and Steps](../../../../harness-ai/use-harness-platform/approvals/service-now-approvals.md): Use ServiceNow tickets to gate pipeline approvals.

| [Previous Ticketing systems](../../../../harness-ai/use-harness-platform/connectors/ticketing-systems.md) | [Next Add a Jira connector](../../../../harness-ai/use-harness-platform/connectors/ticketing-systems/connect-to-jira.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness ticketing system connectors integrate your issue-tracking tools with Harness. A connector provides the connection information and credentials Harness needs to create, update, and track issues from your pipelines, and to gate approvals on the status of those issues.

Use a ticketing system connector when you want a pipeline to open an issue for a deployment, update an existing issue with deployment status, or wait for an issue to reach a specific state before a stage proceeds.