---
title: "common-use-cases"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/common-use-cases.md
depth: 4
in_degree: 1
out_degree: 4
images_b64: 0
---
### Common use casesDirect link to heading(common-use-cases)

#### Dynamic notification routingDirect link to heading(dynamic-notification-routing)

**Scenario:** Route notifications to service-specific channels

**Slack action configuration:**
- **Channel** \(form field\): `#{{ActivityPretty.impacted_services}}-incidents`

`ActivityPretty.impacted_services` joins every impacted service with commas, so an incident with more than one service produces a combined value here. If the destination takes a single value, such as a channel name, use `{{Activity.id}}` instead.
- **Message:**
```
New incident in {{ActivityPretty.impacted_services}}
Severity: {{Activity.severity.label}}
```perl
If `Activity.impacted_services` includes `payment-service`, message goes to `#payment-service-incidents`

#### Service-specific runbooksDirect link to heading(service-specific-runbooks)

**Scenario:** Trigger different remediation based on affected service

**Implementation:** Use trigger conditions
- Trigger 1: `Activity.impacted_services.exists(s, s.name == "payment-service")`, then run the "Restart Payment Pods" runbook
- Trigger 2: `Activity.impacted_services.exists(s, s.name == "database")`, then run the "Database Health Check" runbook

#### Custom field integrationDirect link to heading(custom-field-integration)

The examples in this section use `affected_users`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

**Scenario:** Your incident type has a custom field `affected_users` \(Number type\)

**Jira ticket description:**

#### Environment-specific actionsDirect link to heading(environment-specific-actions)

**Scenario:** Different escalation for production vs. staging

**Trigger conditions:**
- Trigger 1: `Activity.tags.exists(t, t == "production") AND Activity.severity.id in ["0", "1"]`, then page VP Engineering
- Trigger 2: `Activity.tags.exists(t, t == "staging" || t == "development")`, then post to `#dev-incidents`
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Use Mustache templates in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md) to learn how to implement these patterns.
- Go to [Use CEL in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md) to add advanced dynamic content.
- Go to [Best practices](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/best-practices.md) to review usage guidelines.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Best Practices](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/best-practices.md) | [Next Configure Triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers.md) |

Last updated 7 days ago

Was this helpful?
```
Impact: {{Activity.affected_users}} users affected
Service: {{ActivityPretty.impacted_services}}
Severity: {{Activity.severity.label}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.