---
title: "opsgenie"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/opsgenie.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Opsgenie provides:
- **Alert management:** Centralized alert routing and escalation
- **On-call scheduling:** Automatic responder assignment
- **Incident tracking:** Full incident lifecycle management
- **Team collaboration:** Coordinated incident response
- **Integration hub:** Connect multiple monitoring tools
* * *

### Set up Opsgenie integrationDirect link to heading(set-up-opsgenie-integration)

Complete the following steps to connect Opsgenie to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Opsgenie** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Opsgenie account, configure an outgoing webhook integration pointing to the copied URL.
7. Configure payload mapping to match Opsgenie alert fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Opsgenie alerts.
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route Opsgenie alerts to the right destinations.
- [Ingest alerts overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other integrations.

| [Previous New Relic Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/new-relic.md) | [Next PagerDuty Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/pagerduty.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Opsgenie integration to receive incident management alerts in Harness AI SRE.