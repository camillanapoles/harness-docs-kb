---
title: "alertsite"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/alertsite.md
depth: 4
in_degree: 1
out_degree: 6
images_b64: 0
---
### How AI SRE supports AlertSiteDirect link to heading(how-ai-sre-supports-alertsite)

AlertSite POSTs monitoring alerts to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up AlertSiteDirect link to heading(set-up-alertsite)

Use this resource to configure AlertSite and connect it to AI SRE:
- Go to the [AlertSite webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/alertsite.md) to review the field mappings AI SRE applies to AlertSite payloads and connect the webhook to AI SRE.

### Next stepsDirect link to heading(next-steps)
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Sentry integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/sentry.md) to ingest Sentry issue alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous Monitoring and Observability](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring.md) | [Next AWS CloudWatch](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/aws-cloudwatch.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

AlertSite is a synthetic and API monitoring platform. Harness AI SRE ingests AlertSite monitoring alerts through a webhook to create and enrich incidents.