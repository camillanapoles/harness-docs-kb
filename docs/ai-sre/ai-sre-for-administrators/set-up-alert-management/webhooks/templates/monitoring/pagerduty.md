---
title: "pagerduty"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/pagerduty.md
depth: 6
in_degree: 4
out_degree: 4
images_b64: 0
---
### OverviewDirect link to heading(overview)

PagerDuty provides:
- **Incident management:** Two-way incident synchronization
- **PagerDuty alert routing:** Route based on service and priority
- **PagerDuty on-call schedules:** Sync schedule information
- **PagerDuty escalation policies:** Mirror escalation rules
- **Service dependencies:** Track service relationships
* * *

### Use this templateDirect link to heading(use-this-template)

#### In Harness AI SREDirect link to heading(in-harness-ai-sre)

Create the webhook integration from the PagerDuty template:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **PagerDuty** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.

The template automatically configures field mapping to match PagerDuty incident fields to Harness alert properties.

#### In PagerDutyDirect link to heading(in-pagerduty)

Configure PagerDuty to send webhooks to your Harness webhook URL. Go to the [PagerDuty webhook setup guide](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/pagerduty.md) to complete the step-by-step instructions.
* * *

### Example alert payloadDirect link to heading(example-alert-payload)
* * *

### Configure PagerDuty to send webhooksDirect link to heading(configure-pagerduty-to-send-webhooks)

After creating a webhook from this template in Harness, configure PagerDuty to send incidents to your webhook URL.

Go to the [PagerDuty webhook setup guide](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/pagerduty.md) to complete detailed step-by-step instructions, including:
- Set up V3 webhooks or webhook extensions
- Select event types to monitor
- Configure event filters
- Test the integration
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route PagerDuty alerts to the right destinations.
- [Use CEL in webhooks](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md): Add custom filtering logic.
- [Webhook templates overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other templates.

| [Previous Opsgenie Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/opsgenie.md) | [Next Prometheus AlertManager Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/prometheus.md) |

Last updated 7 days ago

Was this helpful?
```
{
 "event": {
  "id": "01BKGDFB3DZXFJ9W6JQ5QPKM9I",
  "event_type": "incident.trigger",
  "resource_type": "incident",
  "occurred_at": "2025-03-16T15:00:00.000Z",
  "agent": {
   "id": "P123456",
   "type": "service"
  }
 },
 "incident": {
  "id": "PIJ90N7",
  "incident_number": 123,
  "title": "High CPU Usage",
  "description": "CPU usage above 90% for 5 minutes",
  "created_at": "2025-03-16T15:00:00.000Z",
  "status": "triggered",
  "urgency": "high",
  "priority": {
   "id": "P1",
   "name": "P1",
   "description": "Critical - Service Down"
  }
 }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure PagerDuty integration to receive incident management alerts in Harness AI SRE.