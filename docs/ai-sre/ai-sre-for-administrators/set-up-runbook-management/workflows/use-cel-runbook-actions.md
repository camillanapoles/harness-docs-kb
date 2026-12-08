---
title: "use-cel-runbook-actions"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md
depth: 4
in_degree: 4
out_degree: 3
images_b64: 0
---
### CEL syntax basicsDirect link to heading(cel-syntax-basics)

CEL expressions use `${{expression}}` syntax and can be embedded inline with text.

**Basic syntax**:

```
${{Activity.field_name}}       // Simple value
${{Activity.severity.id == "0"}}     // Boolean condition
${{Activity.severity.id == "0" ? "CRITICAL" : "Normal"}}
// Ternary operator
```
**Cannot mix with Mustache**:

```
// Incorrect: This fails - mixing CEL and Mustache
Incident ${{Activity.severity.label}} is {{Activity.title}}

// Correct: Use CEL only
Incident ${{Activity.severity.label}} is ${{Activity.title}}

// Correct: Or Mustache only
Incident {{Activity.severity.label}} is {{Activity.title}}
```
* * *

### Inline conditional expressionsDirect link to heading(inline-conditional-expressions)

**Severity-based formatting**:

**Environment-specific warnings**:

**Multi-level conditions**:
* * *

### Inline calculationsDirect link to heading(inline-calculations)

The examples in this section use `error_count`, `response_time_ms`, `total_requests`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

The examples in this section use `affected_users`, `source`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

**Error rate percentage**:

**Affected users with threshold logic**:

**Response time in seconds**:
* * *

### Inline string operationsDirect link to heading(inline-string-operations)

**String concatenation**:

**Case conversion**:

**Substring extraction** \(if supported\):
* * *

### Inline regex and pattern matchingDirect link to heading(inline-regex-and-pattern-matching)

**Check if service matches pattern**:

**Extract meaningful info from title**:
* * *

### Working with collections and Activity dataDirect link to heading(working-with-collections-and-activity-data)

**Extract Harness service IDs for pipeline triggers**:

When you need Harness service IDs \(UUIDs\) instead of just service names, use the `Activity.impacted_services` collection:

**Get first impacted service ID**:

**Filter API services and get their IDs**:

**Count impacted services**:

**Build a formatted list of services**:

**Use in Harness pipeline trigger \(JSON body\)**:

**There is no**`incident`**namespace**

`Activity.impacted_services` returns a list of objects with `.id` \(the scoped Harness service identifier\) and `.name`. Use `.id` for pipeline triggers and API calls, and `.name` for display.
* * *

### Complex inline examplesDirect link to heading(complex-inline-examples)

**Slack message with comprehensive CEL logic**:

**Jira ticket with dynamic priority and description**:

**Summary field**:

**Description field**:

**ServiceNow incident description with inline CEL**:
* * *

### Use previous action outputs with CELDirect link to heading(use-previous-action-outputs-with-cel)

**Reference Zoom meeting output**:

**Conditional based on previous action**:

**Chain multiple outputs**:
* * *

### CEL inline expression limitationsDirect link to heading(cel-inline-expression-limitations)

**Single line only**:

**No block statements**:

**Cannot define variables**:
* * *

### CEL best practices for inline expressionsDirect link to heading(cel-best-practices-for-inline-expressions)

**1. Check for null values**:

**2. Use parentheses for clarity**:

**3. Keep expressions readable**:

**4. Provide fallback values**:
* * *

### Troubleshoot CEL inline expressionsDirect link to heading(troubleshoot-cel-inline-expressions)

A CEL inline expression in an AI SRE runbook action is not evaluating

Confirm the IR\_CEL\_CONDITIONS feature flag is enabled, the field is in COMPLEX mode, and you wrapped the expression in $\{\{\}\} rather than \{\{\}\}.

A CEL inline expression in an AI SRE runbook action returns a syntax error on save

Check for unclosed strings or parentheses, verify field names are spelled correctly \(case-sensitive\), and use == for comparison rather than =.

A CEL inline expression in an AI SRE runbook action produces a runtime error in the logs

Add null checks such as field \!= null && field.method\(\), verify the field exists in your incident or alert type, and confirm data types match.

Go to [CEL expressions in AI SRE](../../../../ai-sre/ai-sre-for-administrators/get-started/expression-languages.md) to review the comprehensive CEL syntax reference, troubleshooting guide, and advanced patterns.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [CEL expressions in AI SRE](../../../../ai-sre/ai-sre-for-administrators/get-started/expression-languages.md) to review the complete CEL syntax reference.
- Go to [Use Mustache templates in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md) to learn about Mustache templates.
- Go to [Use system fields in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-system-fields-in-runbook-actions.md) to learn about available system fields.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Use System Fields](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-system-fields-in-runbook-actions.md) | [Next Use Mustache Templates](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md) |

Last updated 7 days ago

Was this helpful?
```
Priority: ${{
 Activity.severity.id == "0" ?
 "CRITICAL - Immediate action required" :
 "Normal priority"
}}
```
```
Deploy to ${{
 Activity.tags.exists(t, t == "production") ?
 "PRODUCTION (use caution!)" :
 Activity.tags.join(", ")
}}
```
```
Impact: ${{
 Activity.severity.id == "0" ? "P0 - All hands" :
 Activity.severity.id == "1" ? "P1 - High priority" :
 Activity.severity.id == "2" ? "P2 - Medium priority" :
 "P3 - Low priority"
}}
```
```
Current error rate: ${{
 (Activity.error_count / Activity.total_requests) * 100 // custom field
}}%
```
```
User impact: ${{Activity.affected_users}} users (${{
 Activity.affected_users > 1000 ? // custom field
 "HIGH IMPACT" : "Limited impact"
}})
```
```
Response time: ${{Activity.response_time_ms / 1000}}s (threshold: 2s)
```
```
${{
 Activity.impacted_services.map(s, s.name).join(", ") + " service in " +
 Activity.tags.join(", ") + " tags"
}}
```
```
ENVIRONMENT: ${{Activity.tags.map(t, t.upperAscii()).join(", ")}}
```
```
Service: ${{Activity.impacted_services.map(s, s.name.replace("-api", "")).join(", ")}}
```
```
${{
 Activity.impacted_services.exists(s, s.name.matches("^payment-.*")) ?
 "Payment service affected" :
 "Service: " + Activity.impacted_services.map(s, s.name).join(", ")
}}
```
```
${{
 Activity.title.contains("timeout") ?
 "Timeout issue detected" :
 Activity.title.contains("500") ?
 "Server error detected" :
 "Issue: " + Activity.title
}}
```
```
Impacted Services (IDs):
${{Activity.impacted_services.map(s, s.id)}}
```
```
Primary Service ID: ${{Activity.impacted_services[0].id}}
```
```
API Service IDs:
${{
 Activity.impacted_services
  .filter(s, s.name.contains("api"))
  .map(s, s.id)
}}
```
```
${{size(Activity.impacted_services)}} services impacted
```
```
Impacted Services:
${{
 Activity.impacted_services.map(
  s, "- " + s.name + " (ID: " + s.id + ")"
 )
}}
```
```
{
 "service_ids": ${{Activity.impacted_services.map(s, s.id)}},
 "environment": "${{ActivityPretty.tags}}",
 "severity": "${{Activity.severity.label}}"
}
```
```
${{
 Activity.severity.id in ["0", "1"] ? "CRITICAL" : "HIGH"
}} **${{
 Activity.severity.id == "0" ? "CRITICAL INCIDENT" : "Alert"
}}**: ${{Activity.title}}

**Service**: ${{ActivityPretty.impacted_services}}
**Environment**: ${{
 Activity.tags.exists(t, t == "production") ?
 "PRODUCTION" : "STAGING"
}}
**Severity**: SEV${{Activity.severity.label}} - ${{
 Activity.severity.id == "0" ? "System-wide outage" :
 Activity.severity.id == "1" ? "Significant degradation" :
 Activity.severity.id == "2" ? "Partial impact" : "Minor issue"
}}
**Owner**: ${{
 has(Activity.commander) ?
 Activity.commander.display_name :
 "UNASSIGNED - needs immediate assignment"
}}
**Status**: ${{Activity.status}}

${{
 Activity.severity.id in ["0", "1"] &&
 Activity.tags.exists(t, t == "production") ?
 "**IMMEDIATE ACTION REQUIRED**\n" +
 "- Page VP Engineering\n" +
 "- Start incident bridge\n" +
 "- Update status page" :
 "Monitor and triage as needed"
}}

${{
 Activity.affected_users != null && // custom field
 Activity.affected_users > 0 ?
 "**User Impact**: " +
 string(Activity.affected_users) + " users affected" : "" // custom field
}}

View incident: ${{Activity.activity_url}}
Join bridge: ${{
 runbook.outputs.zoom_create_meeting.join_url != null ?
 runbook.outputs.zoom_create_meeting.join_url :
 "Not created yet"
}}
```
```
[${{
 Activity.severity.id == "0" ? "P0-CRITICAL" :
 Activity.severity.id == "1" ? "P1-HIGH" :
 "P2-MEDIUM"
}}] ${{ActivityPretty.impacted_services}}: ${{Activity.title}}
```
```
h2. Incident Summary

*Service*: ${{ActivityPretty.impacted_services}}
*Tags*: ${{ActivityPretty.tags}}
*Severity*: SEV${{Activity.severity.label}} - ${{
 Activity.severity.id in ["0", "1"] ?
 "HIGH PRIORITY" : "Normal priority"
}}
*Created*: ${{Activity.created_at}}
*Status*: ${{Activity.status}}

h2. Impact Assessment

${{
 Activity.affected_users != null && // custom field
 Activity.affected_users > 0 ?
 "*Users Affected*: " +
 string(Activity.affected_users) + " users\n" + // custom field
 "*Impact Level*: " + (
  Activity.affected_users > 1000 ? // custom field
  "CRITICAL - Large user base" :
  "Moderate"
 ) :
 "No user impact data available"
}}

h2. Required Actions

${{
 Activity.severity.id == "0" ?
 "* Page all on-call engineers immediately\n" +
 "* Start incident bridge\n" +
 "* Update status page\n" +
 "* Notify executive team" :
 Activity.severity.id == "1" ?
 "* Page primary on-call\n" +
 "* Start incident bridge if needed\n" +
 "* Monitor for escalation" :
 "* Assign to appropriate team\n" +
 "* Triage within 30 minutes"
}}

h2. Additional Context

*Alert Source*: ${{
 Activity.source != null ? // custom field
 Activity.source : "Manual incident creation"
}}
*Service Pattern*: ${{
 Activity.impacted_services.exists(s, s.name.matches("^prod-.*")) ?
 "Production service" : "Non-production service"
}}

*Links*:
* [View in AI SRE|${{Activity.activity_url}}]
${{
 runbook.outputs.slack_create_channel.channel_url != null ?
 "* [Incident Channel|" +
 runbook.outputs.slack_create_channel.channel_url + "]" :
 ""
}}
```
```
=== Incident Report ===

Incident ID: ${{Activity.id}}
Service: ${{ActivityPretty.impacted_services}}
Tags: ${{ActivityPretty.tags}}
Severity: SEV${{Activity.severity.label}} (${{
 Activity.severity.id == "0" ? "Critical outage" :
 Activity.severity.id == "1" ? "Major incident" :
 Activity.severity.id == "2" ? "Moderate issue" : "Minor issue"
}})

=== Impact Analysis ===

${{
 Activity.affected_users != null && // custom field
 Activity.affected_users > 0 ?
 "Users Affected: " + string(Activity.affected_users) +
 " users" : "User impact assessment pending"
}}

Priority Level: ${{
 Activity.severity.id in ["0", "1"] &&
 Activity.tags.exists(t, t == "production") ?
 "CRITICAL - Immediate response required" :
 Activity.severity.id == "2" &&
 Activity.tags.exists(t, t == "production") ?
 "HIGH - Response within 1 hour" :
 "MEDIUM - Normal triage"
}}

=== Detection Details ===

Detected At: ${{Activity.created_at}}
Current Status: ${{Activity.status}}
Alert Source: ${{
 Activity.source != null ? Activity.source : "Manual" // custom field
}}
Alert Priority: ${{
 has(Activity.priority) ? Activity.priority.label : "N/A"
}}

=== Required Response ===

${{
 Activity.severity.id == "0" &&
 Activity.tags.exists(t, t == "production") ?
 "CRITICAL PATH:\n" +
 "1. Activate incident commander\n" +
 "2. Page full on-call rotation\n" +
 "3. Start war room bridge\n" +
 "4. Update status page immediately\n" +
 "5. Notify C-level executives" :
 Activity.severity.id == "1" &&
 Activity.tags.exists(t, t == "production") ?
 "HIGH PRIORITY PATH:\n" +
 "1. Page primary on-call engineer\n" +
 "2. Start incident bridge if needed\n" +
 "3. Update status page\n" +
 "4. Monitor for escalation" :
 "STANDARD PATH:\n" +
 "1. Assign to service owner\n" +
 "2. Triage within SLA\n" +
 "3. Monitor and update as needed"
}}

=== Technical Details ===

Service Type: ${{
 Activity.impacted_services.exists(s, s.name.matches(".*-api$")) ? "API Service" :
 Activity.impacted_services.exists(s, s.name.matches(".*-db$")) ? "Database Service" :
 Activity.impacted_services.exists(s, s.name.matches(".*-web$")) ? "Web Service" : "Other"
}}

Environment Type: ${{
 Activity.tags.exists(t, t == "production") ?
 "PRODUCTION (live customer impact)" :
 Activity.tags.exists(t, t == "staging") ?
 "STAGING (pre-production)" :
 "DEVELOPMENT (internal)"
}}

=== Links and Resources ===

AI SRE Incident: ${{Activity.activity_url}}
${{
 runbook.outputs.zoom_create_meeting.join_url != null ?
 "Incident Bridge: " +
 runbook.outputs.zoom_create_meeting.join_url : ""
}}
${{
 runbook.outputs.slack_create_channel.channel_url != null ?
 "Slack Channel: " +
 runbook.outputs.slack_create_channel.channel_url : ""
}}
```
```
Join the incident bridge:
${{runbook.outputs.zoom_create_meeting.join_url}}
Meeting ID:
${{runbook.outputs.zoom_create_meeting.meeting_id}}
${{
 runbook.outputs.zoom_create_meeting.passcode != null ?
 "Passcode: " +
 runbook.outputs.zoom_create_meeting.passcode : ""
}}
```
```
${{
 runbook.outputs.slack_create_channel.channel_id != null ?
 "Slack channel created: <#" +
 runbook.outputs.slack_create_channel.channel_id + ">" :
 "Slack channel creation failed - " +
 "manual setup required"
}}
```
```
Incident Response Resources:
- Slack Channel:
 ${{runbook.outputs.slack_create_channel.channel_url}}
- Video Bridge:
 ${{runbook.outputs.zoom_create_meeting.join_url}}
- Jira Ticket:
 ${{runbook.outputs.jira_create_ticket.ticket_url}}
- PagerDuty Incident:
 ${{runbook.outputs.pagerduty_create_incident.incident_url}}
```
```
// Incorrect: Cannot span multiple lines
${{Activity.severity.id == "0"
  ? "Critical"
  : "Normal"}}

// Correct: Must be single line
${{Activity.severity.id == "0" ? "Critical" : "Normal"}}
```
```
// Incorrect: No if/else blocks
${{if Activity.severity.id == "0" { "Critical" } else { "Normal" }}}

// Correct: Use ternary operator
${{Activity.severity.id == "0" ? "Critical" : "Normal"}}
```
```
// Incorrect: Cannot assign variables
${{var severity = Activity.severity.id; severity == "0" ? "Critical" : "Normal"}}

// Correct: Inline logic only
${{Activity.severity.id == "0" ? "Critical" : "Normal"}}
```
```
// Incorrect: May fail if owner is null
Owner: ${{Activity.commander.email.contains("@")}}

// Correct: Null-safe
Owner: ${{has(Activity.commander) ? Activity.commander.display_name : "Unassigned"}}
```
```
// Unclear precedence
${{
 Activity.severity.id == "0" || Activity.severity.id == "1" &&
 Activity.tags.exists(t, t == "production")
}}

// Clear intent
${{
 (Activity.severity.id == "0" || Activity.severity.id == "1") &&
 Activity.tags.exists(t, t == "production")
}}
```
```
${{
 Activity.severity.id == "0" ?
 (Activity.tags.exists(t, t == "production") ?
  "PROD-CRITICAL" : "STAGING-CRITICAL") :
 (Activity.severity.id == "1" ? "HIGH" : "LOW")
}}
```
```
// Default to safe values when data missing
User impact: ${{
 Activity.affected_users != null ? // custom field
 string(Activity.affected_users) + " users" : "Unknown"
}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CEL \(Common Expression Language\) expressions provide logic and transformation capabilities beyond simple variable substitution. Use CEL when you need conditional logic, calculations, regex matching, or string transformations.

CEL expressions cannot be tested or previewed before execution. Syntax validation occurs when you save, but runtime errors only appear in execution logs. Test in non-production environments first.

**FEATURE FLAG REQUIRED**

CEL expressions require the `IR_CEL_CONDITIONS` feature flag. Contact your Harness account team to enable this feature.