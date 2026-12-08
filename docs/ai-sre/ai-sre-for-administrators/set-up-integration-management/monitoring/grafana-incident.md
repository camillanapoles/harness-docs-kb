---
title: "grafana-incident"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana-incident.md
depth: 4
in_degree: 1
out_degree: 6
images_b64: 0
---
### How AI SRE supports Grafana IncidentDirect link to heading(how-ai-sre-supports-grafana-incident)

Grafana Incident POSTs incident events to an AI SRE webhook URL. AI SRE maps the payload with a webhook template, reading the incident title, ID, and severity, and creates a new incident or updates an existing one.

### Set up Grafana IncidentDirect link to heading(set-up-grafana-incident)

Use these resources to configure Grafana Incident and connect it to AI SRE:
- Go to the [Grafana Incident webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/grafana-incident.md) to review the field mappings AI SRE applies to Grafana Incident payloads.
- Go to [Create a Webhook](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/create-webhook.md) to create the webhook URL and connect it to AI SRE.

### Next stepsDirect link to heading(next-steps)
- Go to the [Grafana integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md) to ingest Grafana alerts.
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous Grafana](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md) | [Next Harness SLO](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/harness-slo.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Grafana Incident is Grafana's incident response platform. Harness AI SRE ingests Grafana Incident events through a webhook to create and enrich incidents. This integration is distinct from the [Grafana integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md), which ingests Grafana alerts.