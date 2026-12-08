---
title: "prometheus"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/prometheus.md
depth: 4
in_degree: 5
out_degree: 8
images_b64: 0
---
### How AI SRE supports PrometheusDirect link to heading(how-ai-sre-supports-prometheus)

Prometheus routes firing alerts to Alertmanager, which POSTs them to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up PrometheusDirect link to heading(set-up-prometheus)

Use these resources to connect Prometheus to AI SRE:
- Go to the [Prometheus integration guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/prometheus.md) to configure the Alertmanager webhook receiver and connect it to AI SRE.
- Go to the [Prometheus webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/prometheus.md) to review the field mappings AI SRE applies to Alertmanager payloads. The in-product template is named **AlertManager**.

### Related integrationsDirect link to heading(related-integrations)

Explore other monitoring integrations that ingest alerts into AI SRE:
- Go to the [Grafana integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/grafana.md) to ingest Grafana alerts.
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

### Next stepsDirect link to heading(next-steps)
- Go to the [incidents documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-incident-management/incidents.md) to work with incidents created from Prometheus alerts.

| [Previous New Relic](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/new-relic.md) | [Next Sentry](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/sentry.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Prometheus is an open-source metrics and alerting toolkit. Harness AI SRE ingests Prometheus alerts through Alertmanager, which POSTs to a webhook to create and enrich incidents.