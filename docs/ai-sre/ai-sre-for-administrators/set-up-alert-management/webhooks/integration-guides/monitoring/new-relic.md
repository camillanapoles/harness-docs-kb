---
title: "new-relic"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/new-relic.md
depth: 6
in_degree: 4
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Harness webhook endpoint**: Create a New Relic webhook in Harness AI SRE using the [New Relic webhook template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/new-relic.md).
- **New Relic access**: Permissions to create workflows and notification destinations.
- **Webhook URL**: Copy the webhook URL from your Harness webhook configuration.
- **New Relic version**: This guide covers New Relic's Applied Intelligence workflows \(current notification system\).
- **Workflows documentation**: Go to [Applied Intelligence - Workflows](https://docs.newrelic.com/docs/alerts-applied-intelligence/applied-intelligence/incident-workflows/incident-workflows/) to understand workflow configuration.
- **Webhook destination reference**: Go to [Notification Destinations](https://docs.newrelic.com/docs/alerts-applied-intelligence/notifications/destinations/) for webhook setup details.
* * *

### Create webhook destinationDirect link to heading(create-webhook-destination)

#### Navigate to destinationsDirect link to heading(navigate-to-destinations)

Open the destinations configuration in New Relic:
1. In New Relic, go to **Alerts & AI**, then select **Destinations**.
2. Click **Create destination**.

#### Configure webhook destinationDirect link to heading(configure-webhook-destination)
- **Destination name**: `Harness AI SRE`
- **Destination type**: Select **Webhook**
- **Endpoint URL**: Your Harness webhook URL
```
https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>
```
- **Authentication**: None \(or Bearer token if required\)
- **Destination name**: `Harness AI SRE`
- **Destination type**: Select **Webhook**
- **Endpoint URL**: Your Harness webhook URL
- **Authentication**: Select **Bearer token**
- **Token**: `your-webhook-secret`

Or use **Custom headers**:
- **Header name**: `X-Webhook-Secret`
- **Header value**: `your-secret-key`
- **Destination name**: `Harness AI SRE`
- **Destination type**: Select **Webhook**
- **Endpoint URL**: Your Harness webhook URL
- **Custom payload**: Enable
- **Payload template**:

```
{
 "issue_id": "{{ issueId }}",
 "issue_title": "{{ issueTitle }}",
 "priority": "{{ priority }}",
 "state": "{{ state }}",
 "trigger_event": "{{ triggerEvent }}",
 "issue_url": "{{ issuePageUrl }}",
 "violation_chart_url": "{{ violationChartUrl }}",
 "created_at": "{{ createdAt }}",
 "updated_at": "{{ updatedAt }}",
 "account_id": "{{ nrAccountId }}",
 "account_name": "{{ nrAccountName }}",
 "entity_name": "{{ entitiesData.entities.[0].name }}",
 "entity_type": "{{ entitiesData.entities.[0].type }}",
 "condition_name": "{{ accumulations.conditionName.[0] }}",
 "policy_names": {{ json accumulations.policyName }},
 "labels": {{ json labelsObject }}
}
```
#### Test destinationDirect link to heading(test-destination)

Click **Test connection** to verify the webhook is reachable.

#### Save destinationDirect link to heading(save-destination)

Click **Create destination** to save.
* * *

### Create notification channelDirect link to heading(create-notification-channel)

#### Navigate to channelsDirect link to heading(navigate-to-channels)

Open the channels configuration in New Relic:
1. Go to **Alerts & AI**, then select **Channels**.
2. Click **Create channel**.

#### Configure channelDirect link to heading(configure-channel)

Set the channel name, destination, and triggers:
- **Channel name**: `Harness AI SRE Channel`
- **Destination**: Select **Harness AI SRE** \(the destination you just created\)
- **Notification trigger**: Select events to send
 - Issue activated
 - Issue acknowledged
 - Issue priority changed
 - Issue closed

#### Save channelDirect link to heading(save-channel)

Click **Create channel**.
* * *

### Create workflowDirect link to heading(create-workflow)

#### Navigate to workflowsDirect link to heading(navigate-to-workflows)

Open the workflows configuration in New Relic:
1. Go to **Alerts & AI**, then select **Workflows**.
2. Click **Add a workflow**.

#### Configure workflowDirect link to heading(configure-workflow)
- **Workflow name**: `Send to Harness AI SRE`
- **Filter data**: Configure filters \(optional\)
 - Filter by priority: `Critical` or `High`
 - Filter by entity type: `Application`, `Host`, etc.
- **Enrich data**: Add enrichments \(optional\)
- **Notify**: Select **Harness AI SRE Channel**
- **Workflow name**: `Critical Alerts to Harness`
- **Filter data**:
 - **Attribute**: `priority`
 - **Operator**: `is`
 - **Value**: `Critical`
- **Notify**: Select **Harness AI SRE Channel**
- **Workflow name**: `Enriched Alerts to Harness`
- **Filter data**: Configure filters
- **Enrich data**:
 - Add **NRQL query** to enrich with additional metrics
 - Add **Image** to include chart snapshots
- **Notify**: Select **Harness AI SRE Channel**

#### Activate workflowDirect link to heading(activate-workflow)

Toggle **Active** to enable the workflow.

#### Save workflowDirect link to heading(save-workflow)

Click **Save workflow**.
* * *

### Configure field mapping in HarnessDirect link to heading(configure-field-mapping-in-harness)

In your Harness webhook configuration, map New Relic payload fields to alert properties.

#### New Relic webhook payload structureDirect link to heading(new-relic-webhook-payload-structure)

#### Map basic fieldsDirect link to heading(map-basic-fields)

Use Mustache templates:

#### Advanced field mapping with CELDirect link to heading(advanced-field-mapping-with-cel)
* * *

### Test the integrationDirect link to heading(test-the-integration)

#### Create test alert conditionDirect link to heading(create-test-alert-condition)

Create a condition that fires immediately to confirm delivery:
1. Go to **Alerts & AI**, then select **Alert policies**.
2. Create a test policy and condition that fires immediately.
3. Assign the workflow to the policy.

#### Trigger the conditionDirect link to heading(trigger-the-condition)

Wait for the condition to evaluate and create an issue.

#### Verify in New RelicDirect link to heading(verify-in-new-relic)

Confirm the issue was created and the notification was sent:
1. Go to **Alerts & AI**, then select **Issues & Activity**.
2. Verify the issue was created.
3. Check **Workflows** to see notification sent.

#### Verify in HarnessDirect link to heading(verify-in-harness)

Confirm the issue arrived and mapped correctly:
1. Navigate to **Alerts** in Harness AI SRE.
2. Check that the issue appears.
3. Verify field mapping is correct.
* * *

### Available New Relic fieldsDirect link to heading(available-new-relic-fields)

Field

Description

Example

`id`

`issue-123`

`issueId`

Issue ID \(same as id\)

`issueTitle`

`High Error Rate on Application XYZ`

`issuePageUrl`

Link to issue

`https://one.newrelic.com/issues/...`

`priority`

Issue priority

`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`

`state`

Issue state

`ACTIVATED`, `ACKNOWLEDGED`, `CLOSED`, `UPDATED`

`triggerEvent`

Event type

`STATE_CHANGE`, `PRIORITY_CHANGED`

`createdAt`

Creation timestamp \(ms\)

`1625097600000`

`updatedAt`

Last update timestamp \(ms\)

`violationChartUrl`

Chart image URL

`https://chart.googleapis.com/...`

`nrAccountId`

New Relic account ID

`12345`

`nrAccountName`

Account name

`My Company`

`entitiesData.entities`

Affected entities array

`[{id, name, type}]`

`accumulations.conditionName`

Condition names

`["Error rate > 5%"]`

`accumulations.policyName`

Policy names

`["Production Alerts"]`

`labelsObject`

Key-value labels

`{"environment": "production"}`
* * *

### Advanced configurationDirect link to heading(advanced-configuration)

#### Filter by priorityDirect link to heading(filter-by-priority)

Create separate workflows for different priorities:

**Critical issues**:
- **Filter**: `priority` `is` `Critical`
- **Channel**: `Harness Critical`

**High issues**:
- **Filter**: `priority` `is` `High`
- **Channel**: `Harness High`

#### Filter by entity typeDirect link to heading(filter-by-entity-type)

Route alerts based on entity type:

**Application issues**:
- **Filter**: `entitiesData.entities.type` `contains` `APPLICATION`
- **Channel**: `Harness Applications`

**Infrastructure issues**:
- **Filter**: `entitiesData.entities.type` `contains` `HOST`
- **Channel**: `Harness Infrastructure`

#### Enrich with NRQL queriesDirect link to heading(enrich-with-nrql-queries)

Add custom data to webhooks:
1. In workflow **Enrich data** step.
2. Add **NRQL enrichment**.
3. Query:
1. Reference in custom payload:

#### Include chart imagesDirect link to heading(include-chart-images)

Add visual context:
1. In workflow **Enrich data** step.
2. Add **Image enrichment**.
3. Select chart or dashboard.
4. Reference in payload: `{{ imageUrl }}`.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

New Relic webhook is not sending notifications to Harness AI SRE

Test the destination from the Destinations page, verify the workflow is Active, check the workflow filters by removing them to test, and review the New Relic notification logs in the destination details.

New Relic alerts are not appearing in Harness AI SRE

Check the Harness webhook logs for errors, verify the payload structure in the New Relic destination test, temporarily remove the CEL filter to test, and ensure required fields such as issueTitle and priority exist.

New Relic is creating duplicate issues in Harness AI SRE

Review the workflow filters to avoid overlaps, use Harness alert routing rules to deduplicate by issue\_id, and filter by triggerEvent to process only specific events.

Closed New Relic issues are not resolving in Harness AI SRE

Make sure the workflow sends notifications for 'Issue closed' events, and map the closed state in the Harness CEL severity mapping.
* * *

### Example: complete integrationDirect link to heading(example-complete-integration)

#### New Relic destinationDirect link to heading(new-relic-destination)

Configure the destination with these settings:
- **Name**: Harness AI SRE
- **Type**: Webhook
- **URL**: `https://app.harness.io/gateway/ai-sre/api/webhooks/wh_abc123`
- **Custom payload**: Enabled \(see the custom payload tab\)

#### New Relic workflowDirect link to heading(new-relic-workflow)

Configure the workflow with these settings:
- **Name**: Critical and High Alerts to Harness
- **Filter**:
 - **Attribute**: `priority`
 - **Operator**: `is one of`
 - **Values**: `Critical`, `High`
- **Enrich**:
 - Add **Image** enrichment with violation chart
- **Notify**: Harness AI SRE Channel
- **Status**: Active

#### Map fields in the Harness webhookDirect link to heading(map-fields-in-the-harness-webhook)
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route and deduplicate New Relic issues.
- [Use CEL in webhooks](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md): Add custom filtering logic.
- [AI agent](../../../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/ai-agent.md): Enable automated issue investigation.
- [New Relic template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/new-relic.md): Use the pre-configured template.
* * *

### Related documentationDirect link to heading(related-documentation)

#### New Relic official documentationDirect link to heading(new-relic-official-documentation)
- [Applied Intelligence workflows](https://docs.newrelic.com/docs/alerts-applied-intelligence/applied-intelligence/incident-workflows/incident-workflows/): Complete guide to workflow configuration, destinations, and channels.
- [Notification destinations](https://docs.newrelic.com/docs/alerts-applied-intelligence/notifications/destinations/): Webhook destination setup and authentication options.
- [Message templates](https://docs.newrelic.com/docs/alerts-applied-intelligence/notifications/message-templates/): Available template variables \(`{{issueId}}`, `{{priority}}`, `{{entitiesData}}`, and others\).
- [Customize webhook payload](https://docs.newrelic.com/docs/alerts-applied-intelligence/new-relic-alerts/alert-notifications/customize-your-webhook-payload/): Complete payload structure and issue fields reference.

| [Previous Grafana](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/grafana.md) | [Next Opsgenie](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/opsgenie.md) |

Last updated 7 days ago

Was this helpful?
```
{
 "id": "issue-123",
 "issueId": "issue-123",
 "issueTitle": "High Error Rate on Application XYZ",
 "issuePageUrl": "https://one.newrelic.com/issues/issue-123",
 "priority": "CRITICAL",
 "state": "ACTIVATED",
 "triggerEvent": "STATE_CHANGE",
 "createdAt": 1625097600000,
 "updatedAt": 1625097600000,
 "violationChartUrl": "https://chart.googleapis.com/chart?...",
 "nrAccountId": 12345,
 "nrAccountName": "My Company",
 "entitiesData": {
  "entities": [
   {
    "id": "entity-456",
    "name": "Application XYZ",
    "type": "APPLICATION"
   }
  ]
 },
 "accumulations": {
  "conditionName": ["Error rate > 5%"],
  "policyName": ["Production Alerts"],
  "tag.environment": ["production"],
  "tag.team": ["platform"]
 },
 "labelsObject": {
  "environment": "production",
  "team": "platform"
 }
}
```
```
title: "{{webhook.issueTitle}}"
message: |
 New Relic Issue: {{webhook.issueTitle}}

 State: {{webhook.state}}
 Priority: {{webhook.priority}}
 Entity: {{webhook.entitiesData.entities[0].name}}

 View issue: {{webhook.issuePageUrl}}
severity: "{{webhook.priority}}"
source: "new-relic"
link: "{{webhook.issuePageUrl}}"
tags:
 - "issue_id:{{webhook.issueId}}"
 - "entity:{{webhook.entitiesData.entities[0].name}}"
 - "entity_type:{{webhook.entitiesData.entities[0].type}}"
 - "state:{{webhook.state}}"
```
```typescript
// Extract issue details
title: webhook.issueTitle
message: "New Relic Issue: " + webhook.issueTitle + "\n\n" +
     "State: " + webhook.state + "\n" +
     "Priority: " + webhook.priority + "\n" +
     "Entity: " + (has(webhook.entitiesData.entities) && size(webhook.entitiesData.entities) > 0
      ? webhook.entitiesData.entities[0].name
      : "Unknown") + "\n\n" +
     "Violation Chart: " + webhook.violationChartUrl + "\n" +
     "Issue URL: " + webhook.issuePageUrl

// Map New Relic priority to Harness severity
severity: webhook.priority == "CRITICAL" ? "critical" :
     webhook.priority == "HIGH" ? "high" :
     webhook.priority == "MEDIUM" ? "medium" : "low"

// Extract all labels as tags
tags: has(webhook.labelsObject)
 ? webhook.labelsObject.keys().map(k, k + ":" + string(webhook.labelsObject[k]))
 : ["issue_id:" + webhook.issueId]

// Filter: only activated and updated issues
filter: webhook.state in ["ACTIVATED", "CREATED"] ||
    (webhook.state == "UPDATED" && webhook.priority in ["CRITICAL", "HIGH"])

custom_fields: {
 "issue_id": webhook.issueId,
 "entity_id": has(webhook.entitiesData.entities) && size(webhook.entitiesData.entities) > 0
  ? webhook.entitiesData.entities[0].id
  : "",
 "account_id": string(webhook.nrAccountId),
 "violation_chart_url": webhook.violationChartUrl
}
```
```
SELECT average(duration), count(*)
FROM Transaction
WHERE appName = '{{ entitiesData.entities.[0].name }}'
SINCE 1 hour ago
```
```
{
 "issue_title": "{{ issueTitle }}",
 "enrichment": "{{ nrql.[0].average }} ms avg duration"
}
```
```
title: "{{webhook.issueTitle}}"

message: |
 **New Relic Issue**

 **Title**: {{webhook.issueTitle}}
 **Priority**: {{webhook.priority}}
 **State**: {{webhook.state}}
 **Entity**: {{webhook.entitiesData.entities[0].name}} ({{webhook.entitiesData.entities[0].type}})

 **Conditions**: {{webhook.accumulations.conditionName[0]}}
 **Policy**: {{webhook.accumulations.policyName[0]}}

 **Account**: {{webhook.nrAccountName}} ({{webhook.nrAccountId}})
 **Created**: {{webhook.createdAt}}
 **Updated**: {{webhook.updatedAt}}

 **View Issue**: {{webhook.issuePageUrl}}
 **Violation Chart**: {{webhook.violationChartUrl}}

severity: |
 webhook.state == "CLOSED" ? "info" :
 webhook.priority == "CRITICAL" ? "critical" :
 webhook.priority == "HIGH" ? "high" :
 webhook.priority == "MEDIUM" ? "medium" : "low"

source: "new-relic"
link: "{{webhook.issuePageUrl}}"

tags:
 - "source:new-relic"
 - "issue_id:{{webhook.issueId}}"
 - "priority:{{webhook.priority}}"
 - "state:{{webhook.state}}"
 - "entity:{{webhook.entitiesData.entities[0].name}}"
 - "entity_type:{{webhook.entitiesData.entities[0].type}}"
 - "account:{{webhook.nrAccountName}}"

filter: |
 webhook.state in ["ACTIVATED", "CREATED", "UPDATED"] &&
 webhook.priority in ["CRITICAL", "HIGH"]

custom_fields:
 issue_id: "{{webhook.issueId}}"
 entity_id: "{{webhook.entitiesData.entities[0].id}}"
 account_id: "{{webhook.nrAccountId}}"
 violation_chart_url: "{{webhook.violationChartUrl}}"
 condition_names: "{{webhook.accumulations.conditionName}}"
 policy_names: "{{webhook.accumulations.policyName}}"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure New Relic Alerts to send webhook notifications to Harness AI SRE when issues are created or updated.