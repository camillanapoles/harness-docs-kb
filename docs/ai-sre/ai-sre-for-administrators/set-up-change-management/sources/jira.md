---
title: "jira"
path: /ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jira.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **Deploy Change Investigator setup:** Deploy webhook integration created in AI SRE. Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to create the webhook endpoint.
- **Jira Cloud access:** Administrator permissions to create automation rules.
- **Deploy webhook URL:** Deploy webhook URL from the AI SRE integrations page.
- **Deployment workflow:** Status workflow that includes deployment states \(for example, "In Production" or "Deployed"\).
* * *

### Configure Jira automationDirect link to heading(configure-jira-automation)

Use Jira automation rules to send webhooks when issues transition to deployment states.

#### Create automation rule for status transitionsDirect link to heading(create-automation-rule-for-status-transitions)

Send a webhook when issues move to deployment statuses.
1. Navigate to **Project settings**, then select **Automation**.
2. Click **Create rule**.
3. Configure the trigger:
  - **When:** Issue transitioned
  - **From status:** Any status
  - **To status:** Select deployment statuses \(for example, "In Production" or "Deployed to Staging"\)
4. Click **New condition**, then select **Issue fields condition**:
  - **Field:** Fix Version/s
  - **Condition:** is not empty
5. Click **New action**, then select **Send web request**.
6. Configure the webhook:
  - **Webhook URL:** Paste the deploy webhook URL from AI SRE
  - **HTTP method:** POST
  - **Headers:** Add `Content-Type: application/json`
  - **Webhook body:** Custom data
7. Paste the webhook payload described in the following sections.
8. Click **Turn it on**.
* * *

### Webhook payloadDirect link to heading(webhook-payload)

#### Status transition payloadDirect link to heading(status-transition-payload)

#### Release version payloadDirect link to heading(release-version-payload)

For version release events:
* * *

### Smart Values referenceDirect link to heading(smart-values-reference)

Jira automation provides Smart Values for accessing issue and version data:

Smart Value

Description

Example

`{{issue.key}}`

`PROJ-123`

`{{issue.fixVersions.first.name}}`

First fix version

`1.2.3`

`{{issue.status.name}}`

Current status

`In Production`

`{{issue.components.first.name}}`

First component

`frontend`

`{{initiator.emailAddress}}`

User who triggered transition

`user@example.com`

`{{now}}`

Current Unix timestamp

`1704067200000`

`{{now.jiraDateTime}}`

ISO 8601 timestamp

`2025-01-01T00:00:00.000+0000`

`{{version.name}}`

`{{version.project.key}}`

Project key

`PROJ`

`{{version.id}}`

`10001`
* * *

### Service identification strategiesDirect link to heading(service-identification-strategies)

Map Jira issues to services using different approaches:

#### Option 1: Use issue keyDirect link to heading(option-1-use-issue-key)

Best for: Single-service projects where each issue represents a deployable change

#### Option 2: Use componentDirect link to heading(option-2-use-component)

Best for: Multi-service projects using Jira components to identify services

#### Option 3: Use custom fieldDirect link to heading(option-3-use-custom-field)

Replace `Service Name` with your custom field name. Best for: Projects with custom service tracking fields.
* * *

### Map statuses to environmentsDirect link to heading(map-statuses-to-environments)

Map Jira statuses to deployment environments:

Jira Status

Environment Value

`production`

Deployed to Staging

`staging`

In UAT

`uat`

Deployed to Development

`development`

Use the status name directly:

Or map to standardized names using conditions in your automation rule.
* * *

### Testing webhooksDirect link to heading(testing-webhooks)

#### Test status transitionDirect link to heading(test-status-transition)

Transition a test issue and confirm the webhook reaches AI SRE:
1. Create or select a test issue.
2. Add a Fix Version to the issue.
3. Transition the issue to a deployment status \(for example, "In Production"\).
4. Navigate to **AI SRE**, then select **Integrations**.
5. Click the **More** icon on the DEPLOY integration.
6. Select **Debug**.
7. Verify the webhook appears with the correct payload.

#### Verify automation executionDirect link to heading(verify-automation-execution)

Confirm the automation rule ran and sent the webhook:
1. Navigate to **Project settings**, then select **Automation**.
2. Click your automation rule.
3. Select the **Audit log** tab.
4. Verify the rule executed and the webhook was sent.
5. Check for any error messages.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

Jira automation webhook not received in AI SRE

Confirm the automation rule is turned on, verify the webhook URL matches the AI SRE integration, and check that the rule execution appears in the automation audit log. Ensure Jira Cloud allows outbound HTTPS, and open the audit log to find the failed execution and its error message.

Jira deployments not showing in AI SRE Change Management

Make sure the issue has a Fix Version set before the transition, keep services\[\].service and services\[\].version consistent across deployments, and confirm the webhook payload is valid JSON by checking the automation audit log.

Jira Smart Values returning empty in AI SRE webhook payloads

Empty Smart Values are usually caused by a missing Fix Version, an unassigned component, or an empty or misnamed custom field. Add a condition to check the field is not empty before sending the webhook, or use fallback values such as \{\{issue.fixVersions.first.name.or\(\\"unknown\\"\)\}\}.

Jira timestamp format issues in AI SRE deploy webhooks

Use \{\{now.jiraDateTime\}\} for ISO 8601 format, which is recommended for APIs. Avoid using \{\{now\}\} alone because it returns a Unix timestamp in milliseconds.
* * *

### Multi-service releasesDirect link to heading(multi-service-releases)

For releases that deploy multiple services, create separate webhook calls or construct a services array:
* * *

### Best practicesDirect link to heading(best-practices)

Follow these practices to keep Jira deployment tracking reliable:
- **Set Fix Version before deployment:** Ensure issues have a Fix Version set before transitioning to deployment statuses.
- **Use consistent service names:** Keep service identifiers consistent across issues and deployments.
- **Test with real issues:** Verify the automation rule works with actual project data before you enable it.
- **Monitor audit logs:** Regularly check automation audit logs for failures.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to complete the setup.
- Go to [AI Agent RCA](../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/rca-change-agent.md) to understand how the AI agent uses change detection during incidents.
- Go to [Configure Jenkins](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jenkins.md) to set up webhooks in Jenkins pipelines.

| [Previous Jenkins](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jenkins.md) | [Next ServiceNow](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/servicenow.md) |

Last updated 7 days ago

Was this helpful?
```
{
 "services": [{
  "service": "{{issue.key}}",
  "version": "{{issue.fixVersions.first.name}}"
 }],
 "environments": ["{{issue.status.name}}"],
 "changeId": "{{issue.key}}-{{now}}",
 "status": "SUCCESS",
 "deployedBy": "{{initiator.emailAddress}}",
 "deployTimestamp": "{{now.jiraDateTime}}"
}
```
```
{
 "services": [{
  "service": "{{version.project.key}}",
  "version": "{{version.name}}"
 }],
 "environments": ["production"],
 "changeId": "release-{{version.id}}",
 "status": "SUCCESS",
 "deployedBy": "{{initiator.emailAddress}}",
 "deployTimestamp": "{{now.jiraDateTime}}"
}
```
```
{
 "services": [{
  "service": "{{issue.key}}",
  "version": "{{issue.fixVersions.first.name}}"
 }]
}
```
```
{
 "services": [{
  "service": "{{issue.components.first.name}}",
  "version": "{{issue.fixVersions.first.name}}"
 }]
}
```
```
{
 "services": [{
  "service": "{{issue.Service Name}}",
  "version": "{{issue.fixVersions.first.name}}"
 }]
}
```
```
{
 "environments": ["{{issue.status.name}}"]
}
```
```
{
 "services": [
  {"service": "frontend", "version": "{{version.name}}"},
  {"service": "backend", "version": "{{version.name}}"},
  {"service": "worker", "version": "{{version.name}}"}
 ],
 "environments": ["production"],
 "changeId": "release-{{version.id}}",
 "status": "SUCCESS",
 "deployedBy": "{{initiator.emailAddress}}",
 "deployTimestamp": "{{now.jiraDateTime}}"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Track Jira issue deployments by sending deployment webhooks when issues are released or deployed.