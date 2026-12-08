---
title: "jira"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/itsm/jira.md
depth: 6
in_degree: 2
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Jira provides:
- **Issue tracking:** Monitor issue creation and updates
- **Project management:** Track project milestones and progress
- **Sprint events:** Receive sprint start and completion notifications
- **Status changes:** Monitor issue status transitions
- **Priority changes:** Track critical issue escalations
* * *

### Set up Jira integrationDirect link to heading(set-up-jira-integration)

To connect Jira to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Jira** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Jira project settings, configure a webhook pointing to the copied URL.
7. Configure payload mapping to match Jira issue fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Jira events.
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route Jira alerts to the right destinations.
- [Ingest alerts overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other integrations.

| [Previous ITSM and Ticketing](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/itsm.md) | [Next ServiceNow Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/itsm/servicenow.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Jira integration to receive issue tracking notifications in Harness AI SRE.