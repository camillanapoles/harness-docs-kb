---
title: "use-system-fields-in-runbook-actions"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-system-fields-in-runbook-actions.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
### Incident fieldsDirect link to heading(incident-fields)

These fields are automatically available when your runbook has incident context:
- `{{Activity.id}}` - Unique incident identifier
- `{{Activity.title}}` - Incident title
- `{{Activity.severity.label}}` - Severity label as shown in the UI
- `{{Activity.severity.id}}` - Severity ID \(`0` through `4`\)
- `{{Activity.status}}` - Current status \(detected, investigating, mitigating, resolved\)
- `{{Activity.created_at}}` - Creation timestamp
- `{{ActivityPretty.impacted_services}}` - Affected service name
- `{{ActivityPretty.tags}}` - Tags \(for example production, staging\)
- `{{Activity.commander.display_name}}` - Current commander name \(also `.email` and `.slack_user_id`\)
- `{{Activity.activity_url}}` - Link to incident in AI SRE UI
* * *

### Activity fields \(enhanced incident data\)Direct link to heading(activity-fields-enhanced-incident-data)

The `Activity` namespace provides access to Harness-specific incident data, including full service objects with IDs:
- `{{Activity.id}}` - Activity identifier
- `{{Activity.title}}` - Activity title
- `{{Activity.status}}` - Current status
- `{{Activity.summary}}` - Activity summary
- `{{Activity.impacted_services}}` - Array of Harness service objects with `.id` and `.name` properties
- `{{Activity.activity_url}}` - Link to activity in AI SRE UI

**Get Harness service IDs with CEL**:

**There is no**`incident`**namespace**

`Activity.impacted_services` returns a list of objects with `.id` \(the scoped Harness service identifier\) and `.name`. Use `.id` for pipeline triggers and API calls, and `.name` for display.
* * *

### Alert fieldsDirect link to heading(alert-fields)

The examples in this section use `source`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

These fields are available when your runbook has alert context:
- `{{Activity.id}}` - Unique alert identifier
- `{{Activity.title}}` - Alert title
- `{{Activity.priority.id}}` - Priority level \(p1\_critical, p2\_error, p3\_warning, p4\_info\)
- `{{ActivityPretty.impacted_services}}` - Service associated with the alert
- `{{Activity.source}}` - Alert source \(Datadog, New Relic, Prometheus, etc.\)
- `{{Activity.started_at}}` - When the alert was received
- `{{Activity.monitoring_link}}` - Link to alert source \(if available\)
* * *

### Severity field usageDirect link to heading(severity-field-usage)

The severity field contains string values representing severity levels. When referencing severity in runbook actions:

Severity Value

Display Label

Description

`{{Activity.severity.id}}` returns `"0"`

SEV0:Critical

System-wide outage

`{{Activity.severity.id}}` returns `"1"`

SEV1:Major

Significant service degradation

`{{Activity.severity.id}}` returns `"2"`

SEV2:Moderate

Partial service impact

`{{Activity.severity.id}}` returns `"3"`

SEV3:Minor

Minor issue with workaround

`{{Activity.severity.id}}` returns `"4"`

SEV4:Cosmetic

Cosmetic issue, no functional impact

**Example Slack message using severity**:

Go to to learn how to configure severity-based trigger conditions.

**CEL expression alternative**:
* * *

### Custom fieldsDirect link to heading(custom-fields)

The examples in this section use `error_rate`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

Custom fields defined on incident types or alert types are also available via Mustache syntax:
- `{{Activity.custom_field_name}}` - Any custom field added to an incident or alert type

**Example**: If your "Service Incident" type has a custom field called `error_rate`, reference it as:
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Use Mustache templates in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md) to reference incident data with Mustache templates.
- Go to [Use CEL in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md) to implement dynamic logic with CEL expressions.
- Go to [Best practices](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/best-practices.md) to review field usage guidelines.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Overview](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/overview.md) | [Next Use CEL Expressions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md) |

Last updated 7 days ago

Was this helpful?
```
// Extract all service IDs
Activity.impacted_services.map(s, s.id)

// Get first service ID
Activity.impacted_services[0].id

// Filter and extract API service IDs
Activity.impacted_services.filter(s, s.name.contains("api")).map(s, s.id)
```
```
**{{Activity.severity.label}} Incident**
**Service**: {{ActivityPretty.impacted_services}}
**Tags**: {{ActivityPretty.tags}}
**Status**: {{Activity.status}}

View incident: {{Activity.activity_url}}
```
```
${{Activity.severity.id == "0" ? "CRITICAL" :
  Activity.severity.id == "1" ? "MAJOR" :
  Activity.severity.id == "2" ? "MODERATE" :
  Activity.severity.id == "3" ? "MINOR" : "COSMETIC"}}
```
```
{{Activity.error_rate}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

System fields provide access to incident and alert data in your runbook actions. These fields are automatically available based on your runbook context and can be referenced using Mustache templates or CEL expressions.