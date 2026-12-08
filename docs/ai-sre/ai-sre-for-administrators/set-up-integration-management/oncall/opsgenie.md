---
title: "opsgenie"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/opsgenie.md
depth: 4
in_degree: 1
out_degree: 8
images_b64: 0
---
## FAQsDirect link to heading(faqs)

Does this page describe OpsGenie outside AI SRE?

This page documents OpsGenie inside AI SRE: on-call schedule sync, webhook alert ingestion, and runbook actions such as create alert, add responder, and close alert. It does not describe OpsGenie support in other Harness modules.

| [Previous On-Call and Escalation](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall.md) | [Next PagerDuty](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/pagerduty.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

OpsGenie is an on-call and alerting platform. Harness AI SRE syncs OpsGenie on-call schedules, ingests OpsGenie alerts through a webhook, and runs OpsGenie actions from runbooks.

### How AI SRE supports OpsGenieDirect link to heading(how-ai-sre-supports-opsgenie)

AI SRE integrates with OpsGenie in the following ways:
- **On-call schedule sync:** AI SRE reads OpsGenie schedules and rotations to identify the current on-call responder for an incident.
- **Alert webhook:** OpsGenie POSTs alerts to an AI SRE webhook URL, and AI SRE maps the payload to create or update an incident.
- **Runbook actions:** AI SRE runs OpsGenie actions from runbooks, including create alert, add responder, and close alert.

### Set up OpsGenieDirect link to heading(set-up-opsgenie)

Use these resources to connect OpsGenie to AI SRE:
- Go to the [OpsGenie on-call integration](../../../../ai-sre/ai-sre-for-administrators/set-up-on-call-management/integrations/opsgenie.md) to sync OpsGenie schedules with AI SRE.
- Go to the [OpsGenie alert webhook guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/opsgenie.md) to configure the webhook in OpsGenie and connect it to AI SRE.
- Go to the [OpsGenie runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/incident-management/opsgenie.md) to run OpsGenie actions from runbooks.

### Related integrationsDirect link to heading(related-integrations)

Explore other on-call integrations that work with AI SRE:
- Go to the [PagerDuty integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/pagerduty.md) to sync PagerDuty schedules and run incident actions.
- Go to the [xMatters integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/xmatters.md) to sync xMatters on-call schedules.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

### Next stepsDirect link to heading(next-steps)
- Go to the [on-call documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-on-call-management/oncall.md) to manage schedules and alert rules.