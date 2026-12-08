---
title: "bigpanda"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/bigpanda.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
### How AI SRE supports BigPandaDirect link to heading(how-ai-sre-supports-bigpanda)

BigPanda POSTs alert notifications to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up BigPandaDirect link to heading(set-up-bigpanda)

Use this resource to configure BigPanda and connect it to AI SRE:
- Go to the [BigPanda webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/bigpanda.md) to review the field mappings AI SRE applies to BigPanda payloads and connect the webhook to AI SRE.

### Next stepsDirect link to heading(next-steps)
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Prometheus integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/prometheus.md) to ingest Prometheus Alertmanager alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous AWS CloudWatch](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/aws-cloudwatch.md) | [Next Datadog](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

BigPanda is an event correlation and alert aggregation platform. Harness AI SRE ingests BigPanda alerts through a webhook to create and enrich incidents.