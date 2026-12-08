---
title: "lacework"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/lacework.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Lacework provides:
- **Cloud security:** Continuous security monitoring for cloud environments
- **Anomaly detection:** Machine learning-based threat detection
- **Compliance monitoring:** Track compliance violations
- **Vulnerability management:** Container and host vulnerability scanning
- **Behavioral analysis:** Detect unusual activity patterns
* * *

### Set up Lacework integrationDirect link to heading(set-up-lacework-integration)

To connect Lacework to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Lacework** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Lacework console, configure a webhook alert channel pointing to the copied URL.
7. Configure payload mapping to match Lacework event fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Lacework events.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Lacework alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous Harness SLO Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/harness-slo.md) | [Next New Relic Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/new-relic.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Lacework integration to receive cloud security alerts in Harness AI SRE.