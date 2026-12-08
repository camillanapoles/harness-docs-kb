---
title: "splunk"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/splunk.md
depth: 4
in_degree: 1
out_degree: 7
images_b64: 0
---
### How AI SRE supports SplunkDirect link to heading(how-ai-sre-supports-splunk)

Splunk POSTs alert actions to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up SplunkDirect link to heading(set-up-splunk)

Use this resource to connect Splunk to AI SRE:
- Go to the [Splunk integration guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/splunk.md) to configure the webhook alert action in Splunk and connect it to AI SRE.

### Related integrationsDirect link to heading(related-integrations)

Explore other monitoring integrations that ingest alerts into AI SRE:
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [Dynatrace integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/dynatrace.md) to ingest Dynatrace problem notifications.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

### Next stepsDirect link to heading(next-steps)
- Go to the [incidents documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-incident-management/incidents.md) to work with incidents created from Splunk alerts.

| [Previous Sentry](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/sentry.md) | [Next CI/CD and Change Sources](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Splunk is a platform for searching, monitoring, and analyzing machine data. Harness AI SRE ingests Splunk alerts through a webhook to create and enrich incidents.