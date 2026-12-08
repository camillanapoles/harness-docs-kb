---
title: "use-mustache-runbook-actions"
path: /ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-mustache-runbook-actions.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
### How to reference fieldsDirect link to heading(how-to-reference-fields)

When configuring runbook actions in the UI:
1. Click an action input field that supports dynamic values \(marked with a data picker icon\).
2. Click the **data picker button** \(looks like a database icon\).
3. Select the field source:
  - **Incident** - Fields from the current incident
  - **Alert** - Fields from the triggering alert
  - **Runbook Inputs** - Variables defined in the Input/Output section
  - **Action Outputs** - Results from previous actions
4. Select the specific field.
5. The Mustache variable is automatically inserted: `{{ActivityPretty.impacted_services}}`.

Alternatively, you can type Mustache syntax directly: `{{Activity.field_name}}`
* * *

### Example: Slack message with incident detailsDirect link to heading(example-slack-message-with-incident-details)

**Action**: Slack: Post Message

**Channel**: `#incidents`

**Message** \(configured in form field\):

**Result**: When the runbook runs, Mustache variables are replaced with actual values:

**CEL alternative with conditional logic**:
* * *

### Example: Conditional routing for SlackDirect link to heading(example-conditional-routing-for-slack)

Use runbook triggers to create conditional behavior based on field values.

**Pattern**: Route P1 alerts to `#critical-incidents`, others to `#incidents`

**Implementation**:
1. Create two runbooks:
  - **P1 Alert Handler**:
   - Trigger: Alert created with `Activity.priority.id equals p1_critical`
   - Action: Slack post to `#critical-incidents`
  - **Standard Alert Handler**:
   - Trigger: Alert created with `Activity.priority.id in ["p2_error", "p3_warning", "p4_info"]`
   - Action: Slack post to `#incidents`

Go to [Create runbook triggers](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/triggers/create-trigger.md) to configure conditional execution.
* * *

### Example: Jira ticket with incident contextDirect link to heading(example-jira-ticket-with-incident-context)

The examples in this section use `affected_users`. These are custom fields, not built-in fields. They resolve only if your incident or alert template has a field with that exact field ID, so replace them with your own field IDs.

**Action**: Jira: Create Issue

**Form Configuration**:
- **Project**: `INCIDENT` \(static value\)
- **Issue Type**: `Incident` \(static value\)
- **Summary** \(form field with data picker\):
- **Description** \(form field with data picker\):
- **Priority** \(form field with data picker\):

**Result**: Jira ticket is created with all incident context embedded.

**CEL alternative with dynamic priority logic**:

**Summary field**:

**Description field**:
* * *

### Example: HTTP request with alert dataDirect link to heading(example-http-request-with-alert-data)

**Action**: HTTP Request
- **URL** \(form field\):
- **Method**: `POST` \(drop-down\)
- **Body** \(form field with data picker\):
* * *

### Example: Reference previous action outputsDirect link to heading(example-reference-previous-action-outputs)

Actions can reference outputs from previous actions in the same runbook.

**Action 1**: Zoom: Create Meeting
- Outputs: `join_url`, `meeting_id`, `passcode`

**Action 2**: Slack: Post Message
- **Message** \(referencing Action 1 output\):

The data picker automatically shows available outputs from previous actions.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Use CEL in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md) to implement conditional logic and transformations.
- Go to [Use system fields in runbook actions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-system-fields-in-runbook-actions.md) to learn about available system fields.
- Go to [Best practices](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/best-practices.md) to review field usage guidelines.

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Use CEL Expressions](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/use-cel-runbook-actions.md) | [Next Best Practices](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/workflows/best-practices.md) |

Last updated 7 days ago

Was this helpful?
```
**New {{Activity.severity.label}} Incident**

**Title**: {{Activity.title}}
**Service**: {{ActivityPretty.impacted_services}}
**Tags**: {{ActivityPretty.tags}}
**Owner**: {{Activity.commander.display_name}}
**Status**: {{Activity.status}}

```
**New SEV1 Incident**

**Title**: Payment Service High Error Rate
**Service**: payment-service
**Environment**: production
**Owner**: Jane Smith
**Status**: investigating

**View Details**: https://app.harness.io/incidents/INC-456
```
```
${{Activity.severity.id in ["0", "1"] ? "CRITICAL" : "HIGH"}}
**New ${{
Activity.severity.id == "0" ? "CRITICAL" : "SEV" + Activity.severity.id
}} Incident**

**Title**: ${{Activity.title}}
**Service**: ${{ActivityPretty.impacted_services}}
**Environment**: ${{
Activity.tags.exists(t, t == "production") ?
"PRODUCTION" : "STAGING"
}}
**Owner**: ${{
has(Activity.commander) ? Activity.commander.display_name : "UNASSIGNED"
}}
**Status**: ${{Activity.status}}
**Priority**: ${{
Activity.severity.id in ["0", "1"] ?
"IMMEDIATE ACTION REQUIRED" : "Normal triage"
}}

**View Details**: ${{Activity.activity_url}}
```
```
[{{Activity.severity.label}}] {{Activity.title}}
```
```
Incident Details:
- **Service**: {{ActivityPretty.impacted_services}}
- **Tags**: {{ActivityPretty.tags}}
- **Severity**: {{Activity.severity.label}}
- **Status**: {{Activity.status}}
- **Created**: {{Activity.created_at}}

```
{{Activity.severity.label}}
```
```
[${{
 Activity.severity.id == "0" ? "P0-CRITICAL" :
 Activity.severity.id == "1" ? "P1-HIGH" : "P2"
}}] ${{Activity.title}}
```
```
Incident Details:
- **Service**: ${{ActivityPretty.impacted_services}}
- **Environment**: ${{
  Activity.tags.exists(t, t == "production") ?
  "PRODUCTION" : "STAGING"
 }}
- **Severity**: SEV${{Activity.severity.label}} (${{
  Activity.severity.id == "0" ? "Critical outage" :
  Activity.severity.id == "1" ? "Major incident" :
  "Moderate issue"
 }})
- **Status**: ${{Activity.status}}
- **Created**: ${{Activity.created_at}}

${{
 Activity.affected_users != null && // custom field
 Activity.affected_users > 0 ?
 "**User Impact**: " + string(Activity.affected_users) +
 " users affected\n" : ""
}}

**Required Actions**:
${{
 Activity.severity.id in ["0", "1"] ?
 "- Page on-call team IMMEDIATELY\n- Start incident bridge\n- Update status page" :
 "- Assign to service team\n- Triage within SLA"
}}

View in AI SRE: ${{Activity.activity_url}}
```
```
https://api.example.com/alerts/{{Activity.id}}/acknowledge
```
```
{
 "alert_id": "{{Activity.id}}",
 "service": "{{ActivityPretty.impacted_services}}",
 "priority": "{{Activity.priority.id}}",
 "acknowledged_by": "AI SRE Runbook"
}
```
```
**Incident Bridge Created**

Join the call:
{{runbook.outputs.zoom_create_meeting.join_url}}
Meeting ID:
{{runbook.outputs.zoom_create_meeting.meeting_id}}
Passcode:
{{runbook.outputs.zoom_create_meeting.passcode}}

**Incident**: {{Activity.title}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Mustache templates provide simple variable substitution in runbook actions. Use Mustache when you need to insert dynamic values from incidents, alerts, or previous action outputs into your runbook actions.