---
title: "datadog"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/datadog.md
depth: 6
in_degree: 5
out_degree: 4
images_b64: 0
---
### OverviewDirect link to heading(overview)

Datadog provides:
- **Alert ingestion:** Automated alert forwarding from monitors
- **Metric correlation:** Link alerts to related metrics
- **Service mapping:** Automatic service discovery
- **Environment detection:** Production vs staging classification
- **APM integration:** Application performance monitoring
* * *

### Use this templateDirect link to heading(use-this-template)

#### In Harness AI SREDirect link to heading(in-harness-ai-sre)

Create the webhook integration in Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Datadog** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.

The template automatically configures field mapping to match Datadog alert fields to Harness alert properties.

#### In DatadogDirect link to heading(in-datadog)

Configure Datadog monitors to send webhooks to your Harness webhook URL. Go to the [Datadog webhook setup guide](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/datadog.md) to complete the step-by-step instructions.
* * *

### Example alert payloadDirect link to heading(example-alert-payload)
* * *

### Configure Datadog to send webhooksDirect link to heading(configure-datadog-to-send-webhooks)

After creating a webhook from this template in Harness, configure Datadog to send alerts to your webhook URL.

Go to the [Datadog webhook setup guide](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/datadog.md) to complete detailed step-by-step instructions, including:
- Create webhook integrations in Datadog
- Configure monitor notifications
- Customize payload fields
- Test the integration
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route Datadog alerts to the right destinations.
- [Use CEL in webhooks](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md): Add custom filtering logic.
- [Webhook templates overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other templates.

| [Previous BigPanda Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/bigpanda.md) | [Next Dynatrace Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/dynatrace.md) |

Last updated 7 days ago

Was this helpful?
```
{
 "body": "Monitor Alert: System CPU > 95%",
 "last_updated": "1614728748000",
 "event_type": "monitor_alert",
 "title": "High CPU Usage",
 "date": "1614728748",
 "org": {
  "id": "abc123",
  "name": "MyOrg"
 },
 "id": "event-123",
 "alert_id": "12345",
 "alert_metric": "system.cpu.user",
 "alert_priority": "P1",
 "alert_transition": "Triggered",
 "alert_status": "Alert",
 "alert_title": "High CPU Usage",
 "alert_type": "metric_alert",
 "host_name": "web-server-01",
 "priority": "normal",
 "tags": ["env:production", "service:web"],
 "alert_scope": ["host:web-server-01"]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Datadog integration to receive monitoring and APM alerts in Harness AI SRE.