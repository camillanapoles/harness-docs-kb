---
title: "bigpanda"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/bigpanda.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

BigPanda provides:
- **Alert aggregation:** Consolidate alerts from multiple sources
- **Incident correlation:** Automatically group related alerts
- **Noise reduction:** Filter and deduplicate alerts
- **Root cause analysis:** Identify underlying issues
- **Event enrichment:** Add context to alerts
* * *

### Set up BigPanda integrationDirect link to heading(set-up-bigpanda-integration)

To connect BigPanda to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **BigPanda** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your BigPanda account, configure an outbound webhook integration pointing to the copied URL.
7. Configure payload mapping to match BigPanda alert fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming BigPanda alerts.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route BigPanda alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous AlertSite Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/alertsite.md) | [Next Datadog Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/datadog.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure BigPanda integration to receive alert aggregation and correlation in Harness AI SRE.