---
title: "pagerduty"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/pagerduty.md
depth: 4
in_degree: 1
out_degree: 7
images_b64: 0
---
### How AI SRE supports PagerDutyDirect link to heading(how-ai-sre-supports-pagerduty)

AI SRE integrates with PagerDuty in the following ways:
- **On-call schedule sync:** AI SRE reads PagerDuty schedules and escalation policies to identify the current on-call responder for an incident.
- **Alert webhook:** PagerDuty POSTs alerts to an AI SRE webhook URL, and AI SRE maps the payload to create or update an incident.
- **Runbook actions:** AI SRE runs PagerDuty actions from runbooks, including create incident, add responder, and resolve incident.

### Set up PagerDutyDirect link to heading(set-up-pagerduty)

Use these resources to connect PagerDuty to AI SRE:
- Go to the [PagerDuty on-call integration](../../../../ai-sre/ai-sre-for-administrators/set-up-on-call-management/integrations/pagerduty.md) to sync PagerDuty schedules with AI SRE.
- Go to the [PagerDuty alert webhook guide](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/pagerduty.md) to configure the webhook in PagerDuty and connect it to AI SRE.
- Go to the [PagerDuty runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/incident-management/pagerduty.md) to run PagerDuty actions from runbooks.

### Related integrationsDirect link to heading(related-integrations)

Explore other on-call integrations that work with AI SRE:
- Go to the [OpsGenie integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/opsgenie.md) to sync OpsGenie schedules and run incident actions.
- Go to the [xMatters integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/xmatters.md) to sync xMatters on-call schedules.
- Go to the [Integration Management overview](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to see all supported tools.

### Next stepsDirect link to heading(next-steps)
- Go to the [on-call documentation](../../../../ai-sre/ai-sre-for-administrators/set-up-on-call-management/oncall.md) to manage schedules and alert rules.

| [Previous OpsGenie](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/opsgenie.md) | [Next xMatters](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/oncall/xmatters.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

PagerDuty is an on-call and incident response platform. Harness AI SRE syncs PagerDuty on-call schedules, ingests PagerDuty alerts through a webhook, and runs PagerDuty actions from runbooks.