---
title: "sentry"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/sentry.md
depth: 4
in_degree: 3
out_degree: 7
images_b64: 0
---
### How AI SRE supports SentryDirect link to heading(how-ai-sre-supports-sentry)

Sentry POSTs issue alert notifications to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up SentryDirect link to heading(set-up-sentry)

Use this resource to connect Sentry to AI SRE:
- Go to the [Sentry webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/sentry.md) to review the field mappings AI SRE applies to Sentry payloads and connect the webhook to AI SRE.

### Related integrationsDirect link to heading(related-integrations)

Explore other monitoring integrations that ingest alerts into AI SRE:
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [New Relic integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/new-relic.md) to ingest New Relic alert conditions.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

### Next stepsDirect link to heading(next-steps)
- Go to the [incidents documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-incident-management/incidents.md) to work with incidents created from Sentry alerts.

| [Previous Prometheus](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/prometheus.md) | [Next Splunk](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/splunk.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Sentry is an application error tracking and performance monitoring platform. Harness AI SRE ingests Sentry issue alerts through a webhook to create and enrich incidents.