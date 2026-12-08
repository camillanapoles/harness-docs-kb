---
title: "grafana-incident"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/grafana-incident.md
depth: 6
in_degree: 5
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Grafana Incident provides:
- **Incident management:** Dedicated incident response platform
- **On-call scheduling:** Manage on-call rotations
- **Escalation policies:** Define escalation chains
- **Incident timeline:** Track incident resolution progress
- **Post-incident review:** Document and learn from incidents
* * *

### Set up Grafana Incident integrationDirect link to heading(set-up-grafana-incident-integration)

To connect Grafana Incident to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Grafana Incident** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Grafana Incident settings, configure an outgoing webhook pointing to the copied URL.
7. Configure payload mapping to match Grafana Incident fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Grafana Incident alerts.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Grafana Incident alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous Grafana Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/grafana.md) | [Next Harness SLO Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/harness-slo.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Grafana Incident integration to receive incident management alerts in Harness AI SRE.