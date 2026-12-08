---
title: "lacework"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/lacework.md
depth: 4
in_degree: 1
out_degree: 6
images_b64: 0
---
### How AI SRE supports LaceworkDirect link to heading(how-ai-sre-supports-lacework)

Lacework POSTs security alert notifications to an AI SRE webhook URL. AI SRE maps the payload with a webhook template and creates a new incident or updates an existing one based on the alert.

### Set up LaceworkDirect link to heading(set-up-lacework)

Use this resource to configure Lacework and connect it to AI SRE:
- Go to the [Lacework webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/lacework.md) to review the field mappings AI SRE applies to Lacework payloads and connect the webhook to AI SRE.

### Next stepsDirect link to heading(next-steps)
- Go to the [Datadog integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/datadog.md) to ingest Datadog monitor alerts.
- Go to the [AWS CloudWatch integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/aws-cloudwatch.md) to ingest CloudWatch alarms.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

| [Previous Harness SLO](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/harness-slo.md) | [Next New Relic](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/monitoring/new-relic.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Lacework is a cloud security and compliance platform. Harness AI SRE ingests Lacework security alerts through a webhook to create and enrich incidents.