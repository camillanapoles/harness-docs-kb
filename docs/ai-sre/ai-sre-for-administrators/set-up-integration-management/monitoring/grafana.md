---
title: "grafana"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md
depth: 4
in_degree: 4
out_degree: 8
images_b64: 0
---
### How AI SRE supports GrafanaDirect link to heading(how-ai-sre-supports-grafana)

Grafana POSTs alert notifications to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up GrafanaDirect link to heading(set-up-grafana)

Use these resources to configure Grafana and connect it to AI SRE:
- Go to the [Grafana integration guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/grafana.md) to configure the contact point webhook in Grafana and connect it to AI SRE.
- Go to the [Grafana webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/grafana.md) to review the field mappings AI SRE applies to Grafana alerting payloads.
- Go to the [Grafana Incident webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/grafana-incident.md) to map payloads from Grafana Incident.

### Next stepsDirect link to heading(next-steps)
- Go to the [Prometheus integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/prometheus.md) to ingest Prometheus Alertmanager alerts.
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous Dynatrace](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/dynatrace.md) | [Next Grafana Incident](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana-incident.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Grafana is a visualization and alerting platform for metrics and logs. Harness AI SRE ingests Grafana alerts through a webhook to create and enrich incidents.