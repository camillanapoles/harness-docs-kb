---
title: "datadog"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md
depth: 4
in_degree: 11
out_degree: 7
images_b64: 0
---
### How AI SRE supports DatadogDirect link to heading(how-ai-sre-supports-datadog)

Datadog POSTs monitor alerts to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up DatadogDirect link to heading(set-up-datadog)

Use these resources to configure Datadog and connect it to AI SRE:
- Go to the [Datadog integration guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/datadog.md) to configure the webhook in Datadog and connect it to AI SRE.
- Go to the [Datadog webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/datadog.md) to review the field mappings AI SRE applies to Datadog payloads.

### Next stepsDirect link to heading(next-steps)
- Go to the [New Relic integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/new-relic.md) to ingest New Relic alert conditions.
- Go to the [Grafana integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md) to ingest Grafana alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous BigPanda](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/bigpanda.md) | [Next Dynatrace](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/dynatrace.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Datadog is a monitoring and observability platform. Harness AI SRE ingests Datadog monitor alerts through a webhook to create and enrich incidents.