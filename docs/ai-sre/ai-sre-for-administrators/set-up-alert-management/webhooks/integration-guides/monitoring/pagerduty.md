---
title: "pagerduty"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/pagerduty.md
depth: 6
in_degree: 5
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Harness webhook endpoint**: Create a PagerDuty webhook in Harness AI SRE using the [PagerDuty webhook template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/pagerduty.md).
- **PagerDuty permissions**: Admin or Account Owner role \(for V3 webhooks\) or Service permissions \(for extensions\).
- **Webhook URL**: Copy the webhook URL from your Harness webhook configuration.
- **PagerDuty V3 webhooks documentation**: Go to [PagerDuty V3 Webhooks Overview](https://developer.pagerduty.com/docs/webhooks/v3-overview/) to understand V3 webhook capabilities and event types.
- **Webhook extensions documentation**: Go to [PagerDuty Webhooks](https://support.pagerduty.com/docs/webhooks) for legacy webhook extension setup.
* * *

### Choose webhook typeDirect link to heading(choose-webhook-type)

PagerDuty offers two webhook mechanisms:

Type

Scope

Use Case

Flexibility

**V3 Webhooks** \(Recommended\)

Account, team, or service

Enterprise-wide incident synchronization

High \(supports filtering, custom headers\)

**Webhook Extensions** \(Legacy\)

Service-level

Simple service-specific integration

Limited

Go to to use the recommended approach.

Go to to use the legacy method.
* * *

### Configure V3 webhooksDirect link to heading(configure-v3-webhooks)

V3 webhooks are the recommended approach for modern PagerDuty integrations.

#### Create a V3 webhookDirect link to heading(create-a-v3-webhook)

Start a new V3 webhook in PagerDuty:
1. In PagerDuty, navigate to **Integrations**, then select **Generic Webhooks \(v3\)**.
2. Click **New Webhook**.

#### Configure webhook settingsDirect link to heading(configure-webhook-settings)

Configure these fields:
- **Webhook URL**: Your Harness webhook URL
- **Scope Type**: Select the scope
 - **Account**: All incidents across the account
 - **Team**: Incidents for specific teams
 - **Service**: Incidents for specific services
- **Description**: `Harness AI SRE Integration`

#### Configure custom headersDirect link to heading(configure-custom-headers)

Add custom headers if your Harness webhook requires authentication:

#### Select event subscriptionsDirect link to heading(select-event-subscriptions)

Choose which incident events trigger the webhook:

Select all event types:
- `incident.triggered`
- `incident.acknowledged`
- `incident.escalated`
- `incident.resolved`
- `incident.reassigned`
- `incident.annotated`
- `incident.priority_updated`
- `incident.reopened`
- `incident.delegated`
- `incident.unacknowledged`
- `incident.responder.added`
- `incident.responder.replied`
- `incident.status_update_published`

Select only high-priority events:
- `incident.triggered`
- `incident.escalated`
- `incident.resolved`

Track incident lifecycle:
- `incident.triggered`
- `incident.acknowledged`
- `incident.resolved`

#### Configure event filtersDirect link to heading(configure-event-filters)

Add filters to control when the webhook fires:
- **Service**: Select specific services or "All"
- **Urgency**: High, low, or both
- **Priority**: Filter by incident priority \(P1-P5\)

#### Save the webhookDirect link to heading(save-the-webhook)

Click **Save** to create the V3 webhook.
* * *

### Configure webhook extensions \(legacy\)Direct link to heading(configure-webhook-extensions-legacy)

Webhook extensions are simpler but less flexible than V3 webhooks.

#### Add webhook extension to serviceDirect link to heading(add-webhook-extension-to-service)

Add a generic webhook integration to the service:
1. Navigate to **Services**, then select your service.
2. Select the **Integrations** tab.
3. Click **Add Integration**.
4. Select **Generic Webhook**.

#### Configure the extensionDirect link to heading(configure-the-extension)

Set the extension name, URL, and description:
- **Name**: `Harness AI SRE`
- **URL**: Your Harness webhook URL
- **Description**: `Send incidents to Harness AI SRE`

#### Save the extensionDirect link to heading(save-the-extension)

Click **Add Integration** to save.
* * *

### Configure field mapping in HarnessDirect link to heading(configure-field-mapping-in-harness)

In your Harness webhook configuration, map the PagerDuty payload fields to alert properties.

#### PagerDuty V3 webhook payload structureDirect link to heading(pagerduty-v3-webhook-payload-structure)

V3 webhooks send a standardized payload:

#### Map basic fieldsDirect link to heading(map-basic-fields)

Use Mustache templates for simple mapping:

#### Advanced field mapping with CELDirect link to heading(advanced-field-mapping-with-cel)

Use CEL for conditional logic and nested field access:
* * *

### Test the integrationDirect link to heading(test-the-integration)

#### Test V3 webhookDirect link to heading(test-v3-webhook)

Send a test event from the V3 webhook:
1. In PagerDuty, go to **Integrations**, then select **Generic Webhooks \(v3\)**.
2. Find your webhook and click **Test Webhook**.
3. Select a test scenario.
4. Click **Send Test**.

#### Test webhook extensionDirect link to heading(test-webhook-extension)

Trigger a test incident on the integrated service:
1. Create a test incident in the integrated service.
2. Verify the webhook fires \(check service integration logs\).

#### Verify in HarnessDirect link to heading(verify-in-harness)

Confirm the incident arrived and mapped correctly:
1. Navigate to **Alerts** in Harness AI SRE.
2. Check that the test alert appears.
3. Verify field mapping:
  - Alert title matches incident title
  - Severity is mapped correctly
  - Tags include incident metadata
  - Link navigates to PagerDuty incident
* * *

### Available PagerDuty event typesDirect link to heading(available-pagerduty-event-types)

V3 webhooks support these incident event types:

Event Type

Description

When to Use

`incident.triggered`

New incident created

Initial alert processing and investigation

`incident.acknowledged`

Incident acknowledged by responder

Update alert status, notify team

`incident.escalated`

Incident escalated to next level

Increase priority, involve specialists

`incident.resolved`

Incident marked as resolved

Close alert, trigger post-incident analysis

`incident.reassigned`

Incident reassigned to different responder

Update assignee, transfer context

`incident.annotated`

Note added to incident

Process additional context

`incident.priority_updated`

Incident priority changed

Adjust alert severity

`incident.reopened`

Resolved incident reopened

Reopen alert, resume investigation

`incident.delegated`

Incident delegated to another escalation policy

Update ownership, notify new team

`incident.unacknowledged`

Incident automatically unacknowledged after timeout

Re-trigger alert notification

`incident.responder.added`

Responder added to incident

Update assignee list, notify responder

`incident.responder.replied`

Responder replied to a responder request

Log responder response

`incident.status_update_published`

Status update posted to incident

Sync status notes to alert
* * *

### Advanced configurationDirect link to heading(advanced-configuration)

#### Route by event typeDirect link to heading(route-by-event-type)

Create separate Harness webhooks for different incident events:

**PagerDuty webhook 1**:
- Event types: `incident.triggered`
- Harness webhook: `wh_new_incidents`

**Harness field mapping**:

**PagerDuty webhook 2**:
- Event types: `incident.resolved`
- Harness webhook: `wh_resolutions`

#### Filter by serviceDirect link to heading(filter-by-service)

Use CEL to filter incidents from specific services:

#### Filter by urgencyDirect link to heading(filter-by-urgency)

Process only high-urgency incidents:

#### Enrich with custom fieldsDirect link to heading(enrich-with-custom-fields)

Add custom context to help Harness AI agent investigation:
* * *

### TroubleshootingDirect link to heading(troubleshooting)

PagerDuty webhook is not receiving events for Harness AI SRE

Verify the webhook subscription includes the event types you need, check that the webhook scope covers the services you want to monitor, review the PagerDuty Webhook Logs, and make sure incidents are being created in the scoped services.

PagerDuty webhook payload fields are null or missing in Harness AI SRE

PagerDuty payload structure varies by event type. Use the CEL has\(\) function to check whether fields exist before accessing them, check the PagerDuty webhook test payload for actual values, and note that webhook extension payloads differ from V3.

PagerDuty webhook has a high failure rate to Harness AI SRE

Check the Harness webhook logs for error messages, verify the field mapping CEL expressions are syntactically valid, test CEL expressions in the Harness CEL playground, make sure the Harness webhook is enabled, and review the PagerDuty retry logs.

PagerDuty is creating duplicate alerts in Harness AI SRE

Use Harness alert routing rules to deduplicate by the incident\_id tag, filter in CEL to process only specific event types, and create separate Harness webhooks for different event types.
* * *

### Example: complete integrationDirect link to heading(example-complete-integration)

This example shows a production-ready PagerDuty-to-Harness integration for incident synchronization.

#### PagerDuty V3 webhook configurationDirect link to heading(pagerduty-v3-webhook-configuration)

Configure the V3 webhook with these settings:
- **Scope**: Account \(all services\)
- **Event types**: `incident.triggered`, `incident.escalated`, `incident.resolved`
- **Filters**:
 - Urgency: High only
 - Services: All

#### Map fields in the Harness webhookDirect link to heading(map-fields-in-the-harness-webhook)

#### CEL helper for assigneeDirect link to heading(cel-helper-for-assignee)
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route and deduplicate PagerDuty incidents.
- [Use CEL in webhooks](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md): Add advanced filtering and transformation logic.
- [AI agent](../../../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/ai-agent.md): Enable automated incident investigation.
* * *

### Related documentationDirect link to heading(related-documentation)

#### PagerDuty official documentationDirect link to heading(pagerduty-official-documentation)
- [V3 webhooks overview](https://developer.pagerduty.com/docs/webhooks/v3-overview/): Complete guide to PagerDuty V3 webhooks, event types, and configuration.
- [Webhook extensions](https://support.pagerduty.com/docs/webhooks): Legacy webhook extension setup and service-level configuration.
- [Webhook behavior](https://developer.pagerduty.com/docs/webhooks/webhook-behavior/): Webhook payload structure, event types, and field definitions.
- [Incidents API](https://developer.pagerduty.com/api-reference/incidents/): Incident object structure and field reference.

| [Previous Opsgenie](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/opsgenie.md) | [Next Prometheus AlertManager](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/prometheus.md) |

Last updated 7 days ago

Was this helpful?
```
https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>
```
```
Content-Type: application/json
X-Webhook-Secret: your-secret-key
```
```
{
 "event": {
  "id": "...",
  "event_type": "incident.triggered",
  "occurred_at": "2025-07-01T10:30:00Z",
  "agent": {
   "type": "user",
   "summary": "John Doe"
  },
  "data": {
   "id": "PXXXXXX",
   "incident_number": 123,
   "title": "High CPU on prod-server-01",
   "status": "triggered",
   "urgency": "high",
   "priority": {
    "summary": "P1"
   },
   "service": {
    "id": "PXXXXXX",
    "summary": "API Service"
   },
   "assignments": [
    {
     "assignee": {
      "summary": "Jane Smith"
     }
    }
   ],
   "created_at": "2025-07-01T10:30:00Z",
   "html_url": "https://company.pagerduty.com/incidents/PXXXXXX"
  }
 }
}
```
```
title: "{{webhook.event.data.title}}"
message: "PagerDuty incident #{{webhook.event.data.incident_number}}: {{webhook.event.data.title}}"
severity: "{{webhook.event.data.urgency}}"
source: "pagerduty"
link: "{{webhook.event.data.html_url}}"
tags:
 - "incident_id:{{webhook.event.data.id}}"
 - "service:{{webhook.event.data.service.summary}}"
 - "status:{{webhook.event.data.status}}"
```
```
// Extract nested fields and transform values
title: webhook.event.data.title
message: "PagerDuty " + webhook.event.event_type + ": " + webhook.event.data.title +
     " (Incident #" + string(webhook.event.data.incident_number) + ")"

// Map PagerDuty urgency to Harness severity
severity: webhook.event.data.urgency == "high" ? "critical" : "medium"

// Extract assignee if present
assignee: has(webhook.event.data.assignments) &&
     size(webhook.event.data.assignments) > 0
     ? webhook.event.data.assignments[0].assignee.summary
     : "unassigned"

tags: [
 "incident_id:" + webhook.event.data.id,
 "service:" + webhook.event.data.service.summary,
 "status:" + webhook.event.data.status,
 "priority:" + (has(webhook.event.data.priority) ? webhook.event.data.priority.summary : "none")
]

// Filter: only process triggered and escalated incidents
filter: webhook.event.event_type in ["incident.triggered", "incident.escalated"]
```
```
title: webhook.event.data.title
severity: "critical"
filter: webhook.event.event_type == "incident.triggered"
```
```
title: "Resolved: " + webhook.event.data.title
severity: "info"
filter: webhook.event.event_type == "incident.resolved"
```
```
// Only process incidents from production services
filter: has(webhook.event.data.service) &&
    webhook.event.data.service.summary.contains("Production")
```
```
// Only process high-urgency incidents
filter: webhook.event.data.urgency == "high"
```
```typescript
title: webhook.event.data.title
message: |
 PagerDuty Incident #{{webhook.event.data.incident_number}}

 Status: {{webhook.event.data.status}}
 Urgency: {{webhook.event.data.urgency}}
 Service: {{webhook.event.data.service.summary}}
 Assigned To: {{assignee}}

 Investigate this incident and correlate with recent deployments.
severity: webhook.event.data.urgency == "high" ? "critical" : "medium"
link: webhook.event.data.html_url
custom_fields: {
 "incident_id": webhook.event.data.id,
 "incident_number": string(webhook.event.data.incident_number),
 "pagerduty_status": webhook.event.data.status,
 "service_id": webhook.event.data.service.id
}
```
```
title: |
 webhook.event.event_type == "incident.triggered" ? "New Incident: " :
 webhook.event.event_type == "incident.escalated" ? "Escalated: " :
 webhook.event.event_type == "incident.resolved" ? "Resolved: " :
 ""
 + webhook.event.data.title

message: |
 PagerDuty Incident #{{webhook.event.data.incident_number}}

 Event: {{webhook.event.event_type}}
 Status: {{webhook.event.data.status}}
 Urgency: {{webhook.event.data.urgency}}
 Priority: {{webhook.event.data.priority.summary}}
 Service: {{webhook.event.data.service.summary}}
 Assigned To: {{assignee}}

 Created: {{webhook.event.data.created_at}}
 Link: {{webhook.event.data.html_url}}

severity: |
 webhook.event.data.urgency == "high" ? "critical" : "medium"

source: "pagerduty"
link: "{{webhook.event.data.html_url}}"

tags:
 - "source:pagerduty"
 - "incident_id:{{webhook.event.data.id}}"
 - "incident_number:{{webhook.event.data.incident_number}}"
 - "service:{{webhook.event.data.service.summary}}"
 - "status:{{webhook.event.data.status}}"
 - "urgency:{{webhook.event.data.urgency}}"
 - "priority:{{webhook.event.data.priority.summary}}"
 - "event_type:{{webhook.event.event_type}}"

filter: |
 webhook.event.event_type in ["incident.triggered", "incident.escalated", "incident.resolved"] &&
 webhook.event.data.urgency == "high"

custom_fields:
 incident_id: "{{webhook.event.data.id}}"
 incident_number: "{{webhook.event.data.incident_number}}"
 pagerduty_status: "{{webhook.event.data.status}}"
 service_id: "{{webhook.event.data.service.id}}"
 assignee: "{{assignee}}"
```
```
assignee: has(webhook.event.data.assignments) &&
     size(webhook.event.data.assignments) > 0
     ? webhook.event.data.assignments[0].assignee.summary
     : "unassigned"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure PagerDuty to send webhook notifications to Harness AI SRE when incidents are created, updated, or resolved.