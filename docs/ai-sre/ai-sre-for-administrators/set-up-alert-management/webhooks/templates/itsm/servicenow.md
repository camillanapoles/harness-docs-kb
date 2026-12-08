---
title: "servicenow"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/itsm/servicenow.md
depth: 6
in_degree: 2
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

ServiceNow provides:
- **Incident management:** Track ServiceNow incidents
- **Change management:** Monitor change requests
- **Problem management:** Receive problem ticket notifications
- **Service catalog:** Track service requests
- **CMDB events:** Configuration item change notifications
* * *

### Set up ServiceNow integrationDirect link to heading(set-up-servicenow-integration)

To connect ServiceNow to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **ServiceNow** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your ServiceNow instance, configure a business rule or outbound REST message pointing to the copied URL.
7. Configure payload mapping to match ServiceNow incident fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming ServiceNow events.
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route ServiceNow alerts to the right destinations.
- [Ingest alerts overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other integrations.

| [Previous Jira Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/itsm/jira.md) | [Next Create a Webhook](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/create-webhook.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure ServiceNow integration to receive ITSM event notifications in Harness AI SRE.