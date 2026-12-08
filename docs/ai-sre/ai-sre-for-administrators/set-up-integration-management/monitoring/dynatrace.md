---
title: "dynatrace"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/dynatrace.md
depth: 4
in_degree: 4
out_degree: 6
images_b64: 0
---
### How AI SRE supports DynatraceDirect link to heading(how-ai-sre-supports-dynatrace)

Dynatrace POSTs problem notifications to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the problem.

### Set up DynatraceDirect link to heading(set-up-dynatrace)

Use these resources to configure Dynatrace and connect it to AI SRE:
- Go to the [Dynatrace integration guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/dynatrace.md) to configure the problem notification webhook in Dynatrace and connect it to AI SRE.
- Go to the [Dynatrace webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/dynatrace.md) to review the field mappings AI SRE applies to Dynatrace payloads.

### Next stepsDirect link to heading(next-steps)
- Go to the [New Relic integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/new-relic.md) to ingest New Relic alert conditions.
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous Datadog](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) | [Next Grafana](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Dynatrace is an observability and application performance monitoring platform. Harness AI SRE ingests Dynatrace problem notifications through a webhook to create and enrich incidents.