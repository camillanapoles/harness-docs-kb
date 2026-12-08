---
title: "Deployment status events"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/cicd/github.md
depth: 6
in_degree: 3
out_degree: 5
images_b64: 0
---
# Deployment status events
title: |
webhook.deployment_status ?
"Deployment " + webhook.deployment_status.state + ": " + webhook.repository.full_name :
webhook.release ?
"Release " + webhook.release.tag_name + ": " + webhook.repository.full_name :
webhook.alert ?
"Security: " + webhook.alert.rule.name + " in " + webhook.repository.full_name :
"GitHub Event"

message: |
webhook.deployment_status ?
"Deployment to " + webhook.deployment_status.environment + " " + webhook.deployment_status.state :
webhook.release ?
"Release published: " + webhook.release.name :
webhook.alert ?
webhook.alert.rule.description + " (" + webhook.alert.most_recent_instance.location.path + ")" :
"GitHub event received"

severity: |
webhook.deployment_status && webhook.deployment_status.state == "failure" ? "critical" :
webhook.deployment_status && webhook.deployment_status.state == "error" ? "high" :
webhook.alert && webhook.alert.rule.severity == "error" ? "critical" :
webhook.alert && webhook.alert.rule.severity == "warning" ? "high" :
webhook.release ? "info" : "medium"

source: "github"

link: |
webhook.deployment_status ? webhook.deployment_status.target_url :
webhook.release ? webhook.release.html_url :
webhook.alert ? webhook.alert.html_url :
webhook.repository.html_url

tags:
 - "source:github"
 - "repository:{{webhook.repository.full_name}}"

filter: |
(webhook.deployment_status && webhook.deployment_status.state in ["failure", "error"]) ||
(webhook.release && !webhook.release.prerelease && !webhook.release.draft) ||
(webhook.alert && webhook.alert.rule.severity in ["error", "warning"] && webhook.alert.state == "open")
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure GitHub repository webhooks to send event notifications to Harness AI SRE for deployments, releases, and security alerts.

### Before you beginDirect link to heading(before-you-begin)
- **Harness webhook endpoint**: Create a GitHub webhook in Harness AI SRE using the [GitHub webhook template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/github.md).
- **GitHub permissions**: Admin access to the repository or organization.
- **Webhook URL**: Copy the webhook URL from your Harness webhook configuration.
- **GitHub webhooks documentation**: Go to [Webhooks Documentation](https://docs.github.com/webhooks) to understand webhook configuration and event types.
- **Event payloads reference**: Go to [Webhook Events and Payloads](https://docs.github.com/webhooks/webhook-events-and-payloads) for event-specific payload structures.
* * *

### Create repository webhookDirect link to heading(create-repository-webhook)

#### Navigate to webhook settingsDirect link to heading(navigate-to-webhook-settings)
1. Go to your GitHub repository.
2. Click **Settings**, then click **Webhooks**.
3. Click **Add webhook**.
1. Go to your GitHub organization.
2. Click **Settings**, then click **Webhooks**.
3. Click **Add webhook**.

Organization webhooks receive events from all repositories in the organization.

#### Configure webhookDirect link to heading(configure-webhook)
- **Payload URL**: Your Harness webhook URL
 ```
 https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>
 ```
- **Content type**: `application/json`
- **Secret**: \(Optional\) Webhook secret for signature verification
- **SSL verification**: Enable SSL verification
- **Which events**: Select events to trigger webhook
- **Payload URL**: Your Harness webhook URL
- **Content type**: `application/json`
- **Secret**: Enter a secure secret
 - GitHub signs payloads with HMAC-SHA256
 - Harness can verify the `X-Hub-Signature-256` header
- **SSL verification**: Enable SSL verification
- **Which events**: Select events

Store the secret securely and configure it in your Harness webhook validation settings.
- **Payload URL**: Your Harness webhook URL
- **Content type**: `application/json`
- **Which events**: Select **Let me select individual events**

Common events for monitoring:
- Deployments
- Deployment statuses
- Releases
- Pull requests
- Pull request reviews
- Issues
- Issue comments
- Security and analysis \(code scanning alerts, secret scanning alerts\)
- Workflow runs

#### Activate webhookDirect link to heading(activate-webhook)

Enable the webhook so GitHub begins sending events:
- Check **Active** to enable the webhook
- Click **Add webhook**
* * *

### Select events to monitorDirect link to heading(select-events-to-monitor)

#### Deployment eventsDirect link to heading(deployment-events)

Monitor deployment activities:

**Events**:
- **Deployments**: Deployment created
- **Deployment statuses**: Deployment status changed \(pending, success, failure, error\)

**Use cases**:
- Track deployment failures
- Alert on production deployments
- Monitor deployment rollbacks

#### Release eventsDirect link to heading(release-events)

Monitor software releases:
- **Releases**: Release published, created, edited, deleted
- Notify on new releases
- Track release cadence
- Monitor hotfix releases

#### Pull request eventsDirect link to heading(pull-request-events)

Monitor code changes:
- **Pull requests**: Opened, closed, merged, reopened
- **Pull request reviews**: Submitted, edited, dismissed
- **Pull request review comments**: Created, edited, deleted
- Track deployment-related PRs
- Monitor high-impact changes
- Alert on emergency merges

#### Security eventsDirect link to heading(security-events)

Monitor security findings:
- **Code scanning alerts**: Created, fixed, dismissed, reopened
- **Secret scanning alerts**: Created, resolved, reopened
- **Dependabot alerts**: Created, dismissed, fixed, reintroduced
- Alert on critical security vulnerabilities
- Track secret leaks
- Monitor dependency vulnerabilities
* * *

### Configure field mapping in HarnessDirect link to heading(configure-field-mapping-in-harness)

In your Harness webhook configuration, map GitHub payload fields to alert properties.

#### GitHub webhook payload structureDirect link to heading(github-webhook-payload-structure)

Payload varies by event type. Common structure:

#### Field mapping by event typeDirect link to heading(field-mapping-by-event-type)

**Basic mapping**:

**CEL mapping**:
* * *

### Test the integrationDirect link to heading(test-the-integration)

#### Test with webhook deliveryDirect link to heading(test-with-webhook-delivery)

Redeliver a past webhook payload to test the integration:
1. Go to **Settings**, then click **Webhooks** in your repository.
2. Click your webhook.
3. Select the **Recent Deliveries** tab.
4. Click **Redeliver** on any past delivery to test.

#### Trigger real eventsDirect link to heading(trigger-real-events)

Create a test deployment using GitHub API:

Create a test release:
1. Go to **Releases** in your repository.
2. Click **Draft a new release**.
3. Enter tag version \(for example, `v0.0.1-test`\).
4. Enter release title and notes.
5. Check **This is a pre-release**.
6. Click **Publish release**.

#### Verify in HarnessDirect link to heading(verify-in-harness)

Confirm the event arrived and mapped correctly:
1. Navigate to **Alerts** in Harness AI SRE.
2. Check that the event appears.
3. Verify field mapping is correct.
* * *

### Available GitHub webhook headersDirect link to heading(available-github-webhook-headers)

GitHub sends these headers with all webhooks:

Header

Description

Example

`X-GitHub-Event`

Event type

`deployment_status`, `release`, `code_scanning_alert`

`X-GitHub-Delivery`

Unique delivery ID

`12345678-1234-1234-1234-123456789012`

`X-Hub-Signature-256`

HMAC-SHA256 signature

`sha256=...` \(if secret configured\)

`X-GitHub-Hook-ID`

Webhook configuration ID

`123456`

`X-GitHub-Hook-Installation-Target-ID`

Installation/org ID

`456789`

`X-GitHub-Hook-Installation-Target-Type`

Target type

`repository`, `organization`
* * *

### Advanced configurationDirect link to heading(advanced-configuration)

#### Filter by environmentDirect link to heading(filter-by-environment)

Only process production deployments:

#### Filter by branchDirect link to heading(filter-by-branch)

Only process events from main branch:

#### Route by repositoryDirect link to heading(route-by-repository)

Create separate webhooks for different repositories or use routing:

#### Security alert prioritizationDirect link to heading(security-alert-prioritization)

Prioritize critical security alerts:
* * *

### TroubleshootingDirect link to heading(troubleshooting)

GitHub webhook is not sending events to Harness AI SRE

Check the webhook Recent Deliveries for errors, verify the webhook URL is publicly accessible, make sure the SSL certificate is valid, and review response codes \(200 is success, 4xx/5xx is an error\).

GitHub events are not triggering the webhook in Harness AI SRE

Edit the webhook in GitHub, select 'Let me select individual events', enable the required events, then click Update webhook.

GitHub webhook signature verification is failing in Harness AI SRE

Make sure the secret in GitHub matches the Harness configuration, verify Harness is checking the X-Hub-Signature-256 header, and note that GitHub uses HMAC-SHA256, not the legacy HMAC-SHA1.

GitHub webhook payload fields are missing in Harness AI SRE

Check the GitHub webhook documentation for the event-specific payload structure, and use the CEL has\(\) function to check field existence before accessing it.
* * *

### Example: complete integrationDirect link to heading(example-complete-integration)

#### GitHub webhook configurationDirect link to heading(github-webhook-configuration)

The following example shows an end-to-end GitHub webhook setup and its field mapping.
- **Payload URL**: `https://app.harness.io/gateway/ai-sre/api/webhooks/wh_abc123`
- **Content type**: `application/json`
- **Secret**: `your-secure-secret`
- **Events**:
 - Deployment statuses
 - Releases
 - Code scanning alerts
- **Active**: Yes

#### Harness webhook field mapping exampleDirect link to heading(harness-webhook-field-mapping-example)
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route and deduplicate GitHub events.
- [Use CEL in webhooks](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md): Add advanced event filtering.
- [AI agent](../../../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/ai-agent.md): Enable automated incident investigation.
- [GitHub template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/github.md): Use the pre-configured template.
* * *

### Related documentationDirect link to heading(related-documentation)

#### GitHub official documentationDirect link to heading(github-official-documentation)
- [Webhooks documentation](https://docs.github.com/webhooks): Complete guide to GitHub webhooks configuration and event types.
- [Webhook events and payloads](https://docs.github.com/webhooks/webhook-events-and-payloads): Event-specific payload structures \(`deployment_status`, `release`, `code_scanning_alert`\).
- [Validating webhook deliveries](https://docs.github.com/webhooks/using-webhooks/validating-webhook-deliveries): Signature validation \(`X-Hub-Signature-256`\) and secret configuration.
- [Deployments API](https://docs.github.com/rest/deployments/deployments): Deployment and deployment status payload structures.

| [Previous CI/CD and Development](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/cicd.md) | [Next GitLab](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/cicd/gitlab.md) |

Last updated 7 days ago

Was this helpful?
```
{
"action": "created",
"deployment_status": {
"id": 123,
"state": "failure",
"description": "Deployment failed",
"environment": "production",
"target_url": "https://example.com/deployment/123",
"created_at": "2025-07-01T10:30:00Z",
"updated_at": "2025-07-01T10:35:00Z"
},
"deployment": {
"id": 456,
"sha": "abc123def456",
"ref": "main",
"task": "deploy",
"payload": {},
"environment": "production",
"description": "Deploy to production",
"creator": {
"login": "deployer"
}
},
"repository": {
"name": "my-app",
"full_name": "myorg/my-app",
"html_url": "https://github.com/myorg/my-app"
},
"sender": {
"login": "github-actions[bot]"
}
}
```
```
{
"action": "published",
"release": {
"id": 789,
"tag_name": "v1.2.3",
"name": "Release v1.2.3",
"body": "Release notes here",
"draft": false,
"prerelease": false,
"created_at": "2025-07-01T10:00:00Z",
"published_at": "2025-07-01T10:30:00Z",
"html_url": "https://github.com/myorg/my-app/releases/tag/v1.2.3"
},
"repository": {
"name": "my-app",
"full_name": "myorg/my-app",
"html_url": "https://github.com/myorg/my-app"
},
"sender": {
"login": "release-bot"
}
}
```
```
{
"action": "created",
"alert": {
"number": 42,
"created_at": "2025-07-01T10:30:00Z",
"url": "https://api.github.com/repos/myorg/my-app/code-scanning/alerts/42",
"html_url": "https://github.com/myorg/my-app/security/code-scanning/42",
"state": "open",
"dismissed_by": null,
"dismissed_at": null,
"dismissed_reason": null,
"rule": {
"id": "sql-injection",
"severity": "error",
"description": "SQL injection vulnerability",
"name": "SQL injection"
},
"tool": {
"name": "CodeQL",
"version": "2.7.6"
},
"most_recent_instance": {
"ref": "refs/heads/main",
"analysis_key": ".github/workflows/codeql.yml:analyze",
"category": ".github/workflows/codeql.yml:analyze/language:javascript",
"environment": "",
"state": "open",
"location": {
"path": "src/database.js",
"start_line": 42,
"end_line": 42
}
}
},
"repository": {
"name": "my-app",
"full_name": "myorg/my-app",
"html_url": "https://github.com/myorg/my-app"
},
"sender": {
"login": "security-bot"
}
}
```
```
title: "Deployment {{webhook.deployment_status.state}}: {{webhook.repository.full_name}}"
message: |
Deployment to {{webhook.deployment_status.environment}} {{webhook.deployment_status.state}}

Description: {{webhook.deployment_status.description}}
SHA: {{webhook.deployment.sha}}
Ref: {{webhook.deployment.ref}}

View: {{webhook.deployment_status.target_url}}
severity: "{{webhook.deployment_status.state}}"
source: "github"
link: "{{webhook.deployment_status.target_url}}"
tags:
 - "repository:{{webhook.repository.full_name}}"
 - "environment:{{webhook.deployment_status.environment}}"
 - "state:{{webhook.deployment_status.state}}"
 - "ref:{{webhook.deployment.ref}}"
```
```
title: "Deployment " + webhook.deployment_status.state + ": " + webhook.repository.full_name
message: "Deployment to " + webhook.deployment_status.environment + " " +
webhook.deployment_status.state + "\n\n" +
webhook.deployment_status.description

// Map deployment state to severity
severity: webhook.deployment_status.state == "failure" ? "critical" :
webhook.deployment_status.state == "error" ? "high" :
webhook.deployment_status.state == "pending" ? "info" : "info"

source: "github"
link: webhook.deployment_status.target_url

// Filter: only failures and errors
filter: webhook.deployment_status.state in ["failure", "error"]
```
```
title: "Release {{webhook.release.tag_name}}: {{webhook.repository.full_name}}"
message: |
New release published: {{webhook.release.name}}

{{webhook.release.body}}

View: {{webhook.release.html_url}}
severity: "info"
source: "github"
link: "{{webhook.release.html_url}}"
tags:
 - "repository:{{webhook.repository.full_name}}"
 - "tag:{{webhook.release.tag_name}}"
 - "prerelease:{{webhook.release.prerelease}}"
```
```
title: "Release " + webhook.release.tag_name + ": " + webhook.repository.full_name
message: "New release published: " + webhook.release.name + "\n\n" + webhook.release.body
severity: webhook.release.prerelease ? "medium" : "info"
source: "github"
link: webhook.release.html_url

// Filter: only production releases (not prereleases or drafts)
filter: !webhook.release.prerelease && !webhook.release.draft
```
```
title: "Security Alert: {{webhook.alert.rule.name}} in {{webhook.repository.full_name}}"
message: |
Code scanning alert: {{webhook.alert.rule.description}}

Severity: {{webhook.alert.rule.severity}}
Tool: {{webhook.alert.tool.name}}
File: {{webhook.alert.most_recent_instance.location.path}}:{{webhook.alert.most_recent_instance.location.start_line}}

View: {{webhook.alert.html_url}}
severity: "{{webhook.alert.rule.severity}}"
source: "github"
link: "{{webhook.alert.html_url}}"
tags:
 - "repository:{{webhook.repository.full_name}}"
 - "rule:{{webhook.alert.rule.id}}"
 - "tool:{{webhook.alert.tool.name}}"
 - "file:{{webhook.alert.most_recent_instance.location.path}}"
```
```
title: "Security: " + webhook.alert.rule.name + " in " + webhook.repository.full_name
message: webhook.alert.rule.description + "\n\n" +
"File: " + webhook.alert.most_recent_instance.location.path + ":" +
string(webhook.alert.most_recent_instance.location.start_line) + "\n" +
"Tool: " + webhook.alert.tool.name + " " + webhook.alert.tool.version

// Map GitHub severity to Harness severity
severity: webhook.alert.rule.severity == "error" ? "critical" :
webhook.alert.rule.severity == "warning" ? "high" :
webhook.alert.rule.severity == "note" ? "medium" : "low"

source: "github"
link: webhook.alert.html_url

// Filter: only critical and high severity
filter: webhook.alert.rule.severity in ["error", "warning"] &&
webhook.alert.state == "open"
```
```bash
curl -X POST \

-H "Authorization: token YOUR_GITHUB_TOKEN" \

-H "Accept: application/vnd.github.v3+json" \

https://api.github.com/repos/OWNER/REPO/deployments \

-d '{
"ref": "main",
"environment": "staging",
"description": "Test deployment for Harness integration"
}'
```
```
filter: has(webhook.deployment_status) &&
webhook.deployment_status.environment == "production" &&
webhook.deployment_status.state in ["failure", "error"]
```
```
filter: (has(webhook.deployment) && webhook.deployment.ref == "refs/heads/main") ||
(has(webhook.release) && webhook.release.target_commitish == "main")
```
```
// Tag by repository for routing
tags: [
"repository:" + webhook.repository.full_name,
"repo_name:" + webhook.repository.name,
"event:" + // Extract from X-GitHub-Event header if available
]
```
```
severity: has(webhook.alert) && webhook.alert.rule.severity == "error"
? "critical"
: "high"

// Filter: only security errors
filter: has(webhook.alert) &&
webhook.alert.rule.severity == "error" &&
webhook.alert.state == "open"
```
```