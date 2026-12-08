---
title: "new-relic"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/new-relic.md
depth: 4
in_degree: 5
out_degree: 7
images_b64: 0
---
### How AI SRE supports New RelicDirect link to heading(how-ai-sre-supports-new-relic)

New Relic POSTs alert notifications to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up New RelicDirect link to heading(set-up-new-relic)

Use these resources to configure New Relic and connect it to AI SRE:
- Go to the [New Relic integration guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/new-relic.md) to configure the webhook in New Relic and connect it to AI SRE.
- Go to the [New Relic webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/new-relic.md) to review the field mappings AI SRE applies to New Relic payloads.

### Next stepsDirect link to heading(next-steps)
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Dynatrace integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/dynatrace.md) to ingest Dynatrace problem notifications.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous Lacework](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/lacework.md) | [Next Prometheus](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/prometheus.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

New Relic is an observability platform for applications and infrastructure. Harness AI SRE ingests New Relic alert conditions through a webhook to create and enrich incidents.