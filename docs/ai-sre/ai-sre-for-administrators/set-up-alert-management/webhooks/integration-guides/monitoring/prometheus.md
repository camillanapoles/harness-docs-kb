---
title: "Send SIGHUP to reload config"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/prometheus.md
depth: 6
in_degree: 4
out_degree: 5
images_b64: 0
---
# Send SIGHUP to reload config
kill -HUP $(pidof alertmanager)

# Or use the API
curl -X POST http://localhost/-/reload
```
```
{
"version": "4",
"receiver": "harness-ai-sre",
"status": "firing",
"truncatedAlerts": 0,
"alerts": [
{
"status": "firing",
"labels": {
"alertname": "HighMemoryUsage",
"severity": "critical",
"instance": "localhost:9090",
"job": "prometheus",
"service": "api-gateway",
"environment": "production"
},
"annotations": {
"summary": "Memory usage above 90%",
"description": "Instance localhost:9090 has memory usage of 95%"
},
"startsAt": "2025-07-01T10:30:00.000Z",
"endsAt": "0001-01-01T00:00:00Z",
"generatorURL": "http://prometheus/graph?g0.expr=...",
"fingerprint": "a1b2c3d4e5f6"
}
],
"groupLabels": {
"alertname": "HighMemoryUsage"
},
"commonLabels": {
"alertname": "HighMemoryUsage",
"severity": "critical"
},
"commonAnnotations": {
"summary": "Memory usage above 90%"
},
"externalURL": "http://alertmanager"
}
```
```
title: "{{webhook.alerts[0].labels.alertname}}"
message: "{{webhook.alerts[0].annotations.description}}"
severity: "{{webhook.alerts[0].labels.severity}}"
source: "prometheus"
link: "{{webhook.alerts[0].generatorURL}}"
tags:
 - "alertname:{{webhook.alerts[0].labels.alertname}}"
 - "instance:{{webhook.alerts[0].labels.instance}}"
 - "service:{{webhook.alerts[0].labels.service}}"
 - "environment:{{webhook.alerts[0].labels.environment}}"
```
```
// Extract first alert from the batch
title: size(webhook.alerts) > 0 ? webhook.alerts[0].labels.alertname : "Alert"
message: size(webhook.alerts) > 0 ? webhook.alerts[0].annotations.description : ""

// Map Prometheus severity to Harness severity
severity: size(webhook.alerts) > 0 && has(webhook.alerts[0].labels.severity)
? (webhook.alerts[0].labels.severity == "critical" ? "critical" :
webhook.alerts[0].labels.severity == "warning" ? "high" : "medium")
: "medium"

source: "prometheus"
link: size(webhook.alerts) > 0 ? webhook.alerts[0].generatorURL : ""

// Extract all labels as tags
tags: size(webhook.alerts) > 0
? webhook.alerts[0].labels.keys().map(k, k + ":" + string(webhook.alerts[0].labels[k]))
: []

// Filter: only process firing alerts
filter: webhook.status == "firing" && size(webhook.alerts) > 0
```
```
receivers:
 - name: 'harness-ai-sre'
webhook_configs:
   - url: 'https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>'
send_resolved: true
max_alerts: 1 # Send one alert at a time
```
```
title: "Prometheus Alert Batch: " + string(size(webhook.alerts)) + " alerts"
message: webhook.alerts.map(a,
a.labels.alertname + ": " + a.annotations.summary
).join("\n")
severity: webhook.commonLabels.severity
```
```
# Add to prometheus.yml rules
groups:
 - name: test
interval: 10s
rules:
   - alert: TestAlert
expr: vector(1)
for: 0m
labels:
severity: warning
service: test
annotations:
summary: Test alert for Harness integration
description: This is a test alert
```
```bash
curl -X POST http://localhost/-/reload
```
```
route:
routes:
  - match:
severity: critical
receiver: 'harness-critical'
  - match:
severity: warning
receiver: 'harness-warning'

receivers:
 - name: 'harness-critical'
webhook_configs:
   - url: 'https://harness/webhooks/critical-webhook-id'
 - name: 'harness-warning'
webhook_configs:
   - url: 'https://harness/webhooks/warning-webhook-id'
```
```
route:
routes:
  - match:
team: platform
environment: production
receiver: 'harness-ai-sre'
```
```
inhibit_rules:
 - source_match:
severity: critical
target_match:
severity: warning
equal: ['alertname', 'instance']
```
```
global:
resolve_timeout: 5m

route:
receiver: 'default'
group_by: ['alertname', 'cluster', 'service']
group_wait: 10s
group_interval: 10s
repeat_interval: 12h
routes:
  - match_re:
severity: ^(critical|warning)$
receiver: 'harness-ai-sre'
continue: true

receivers:
 - name: 'default'
webhook_configs:
   - url: 'http://localhost/default'
 - name: 'harness-ai-sre'
webhook_configs:
   - url: 'https://app.harness.io/gateway/ai-sre/api/webhooks/wh_abc123'
send_resolved: true
max_alerts: 1
http_config:
follow_redirects: true

inhibit_rules:
 - source_match:
severity: critical
target_match:
severity: warning
equal: ['alertname', 'cluster', 'service']
```
```
title: |
webhook.alerts[0].labels.alertname +
" (" + webhook.alerts[0].labels.service + ")"

message: |
**Alert**: {{webhook.alerts[0].labels.alertname}}
**Status**: {{webhook.status}}
**Severity**: {{webhook.alerts[0].labels.severity}}
**Instance**: {{webhook.alerts[0].labels.instance}}
**Service**: {{webhook.alerts[0].labels.service}}
**Environment**: {{webhook.alerts[0].labels.environment}}

**Summary**: {{webhook.alerts[0].annotations.summary}}
**Description**: {{webhook.alerts[0].annotations.description}}

**Started At**: {{webhook.alerts[0].startsAt}}
**Generator URL**: {{webhook.alerts[0].generatorURL}}

severity: |
webhook.status == "resolved" ? "info" :
webhook.alerts[0].labels.severity == "critical" ? "critical" :
webhook.alerts[0].labels.severity == "warning" ? "high" : "medium"

source: "prometheus"
link: "{{webhook.alerts[0].generatorURL}}"

tags:
 - "source:prometheus"
 - "alertname:{{webhook.alerts[0].labels.alertname}}"
 - "severity:{{webhook.alerts[0].labels.severity}}"
 - "service:{{webhook.alerts[0].labels.service}}"
 - "environment:{{webhook.alerts[0].labels.environment}}"
 - "instance:{{webhook.alerts[0].labels.instance}}"
 - "status:{{webhook.status}}"
 - "fingerprint:{{webhook.alerts[0].fingerprint}}"

filter: |
webhook.status == "firing" &&
size(webhook.alerts) > 0 &&
has(webhook.alerts[0].labels.severity)

custom_fields:
fingerprint: "{{webhook.alerts[0].fingerprint}}"
generator_url: "{{webhook.alerts[0].generatorURL}}"
alertmanager_url: "{{webhook.externalURL}}"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Prometheus AlertManager to send webhook notifications to Harness AI SRE when alerts fire.

### Before you beginDirect link to heading(before-you-begin)
- **Harness webhook endpoint**: Create a Prometheus webhook in Harness AI SRE using the [Prometheus webhook template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/prometheus.md).
- **AlertManager access**: Permissions to modify AlertManager configuration.
- **Webhook URL**: Copy the webhook URL from your Harness webhook configuration.
- **AlertManager configuration documentation**: Go to [Prometheus AlertManager Configuration](https://prometheus.io/docs/alerting/latest/configuration/) to understand AlertManager setup and routing rules.
- **Webhook receiver reference**: Go to [Webhook Config](https://prometheus.io/docs/alerting/latest/configuration/#webhook_config) for webhook-specific configuration options.
* * *

### Configure AlertManager webhook receiverDirect link to heading(configure-alertmanager-webhook-receiver)

#### Edit AlertManager configurationDirect link to heading(edit-alertmanager-configuration)

AlertManager configuration is typically in `alertmanager.yml`. Add a webhook receiver configuration.

#### Add webhook receiverDirect link to heading(add-webhook-receiver)

```
route:
receiver: 'harness-ai-sre'
routes:
  - match:
severity: critical
receiver: 'harness-ai-sre'

receivers:
 - name: 'harness-ai-sre'
webhook_configs:
   - url: 'https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>'
send_resolved: true
```
```
receivers:
 - name: 'harness-ai-sre'
webhook_configs:
   - url: 'https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>'
send_resolved: true
http_config:
authorization:
credentials: 'your-webhook-secret'
```
```
route:
receiver: 'default'
group_by: ['alertname', 'cluster', 'service']
group_wait: 10s
group_interval: 10s
repeat_interval: 12h
routes:
# Critical alerts to Harness
  - match:
severity: critical
receiver: 'harness-ai-sre'
continue: true

# Production alerts to Harness
  - match:
environment: production
receiver: 'harness-ai-sre'
continue: true

receivers:
 - name: 'harness-ai-sre'
webhook_configs:
   - url: 'https://<your-harness-instance>/gateway/ai-sre/api/webhooks/<webhook-id>'
send_resolved: true
max_alerts: 0 # Send all alerts
```
#### Reload AlertManager configurationDirect link to heading(reload-alertmanager-configuration)

After updating the configuration:
* * *

### Configure field mapping in HarnessDirect link to heading(configure-field-mapping-in-harness)

In your Harness webhook configuration, map AlertManager payload fields to alert properties.

#### AlertManager webhook payload structureDirect link to heading(alertmanager-webhook-payload-structure)

#### Map basic fieldsDirect link to heading(map-basic-fields)

Use Mustache templates:

#### Advanced field mapping with CELDirect link to heading(advanced-field-mapping-with-cel)
* * *

### Handle multiple alerts in batchDirect link to heading(handle-multiple-alerts-in-batch)

AlertManager sends alerts in batches. Handle multiple alerts:

#### Option 1: Process first alert onlyDirect link to heading(option-1-process-first-alert-only)

Use the preceding CEL with `webhook.alerts[0]`.

#### Option 2: Process all alerts separatelyDirect link to heading(option-2-process-all-alerts-separately)

Configure AlertManager to send one alert per webhook:

#### Option 3: Create summary alertDirect link to heading(option-3-create-summary-alert)

Combine multiple alerts into one:
* * *

### Test the integrationDirect link to heading(test-the-integration)

#### Trigger a test alertDirect link to heading(trigger-a-test-alert)

Create a test alert in Prometheus:

Reload Prometheus rules:

#### Verify in AlertManagerDirect link to heading(verify-in-alertmanager)

Check AlertManager UI at `http://localhost` to see the alert.

#### Verify in HarnessDirect link to heading(verify-in-harness)

Confirm the alert arrived and mapped correctly:
1. Navigate to **Alerts** in Harness AI SRE.
2. Check that the test alert appears.
3. Verify field mapping is correct.
* * *

### Available AlertManager fieldsDirect link to heading(available-alertmanager-fields)

Field

Description

Example

`version`

Webhook payload format version

`4`

`status`

Alert batch status

`firing`, `resolved`

`truncatedAlerts`

Number of alerts truncated due to `max_alerts`

`0`

`alerts`

Array of alerts

See payload structure

`alerts[].status`

Individual alert status

`alerts[].labels`

Alert labels \(key-value\)

`{"alertname": "HighCPU", "severity": "critical"}`

`alerts[].annotations`

Alert annotations

`{"summary": "...", "description": "..."}`

`alerts[].startsAt`

Alert start time

`2025-07-01T10:30:00.000Z`

`alerts[].endsAt`

Alert end time \(for resolved\)

`2025-07-01T10:35:00.000Z`

`alerts[].generatorURL`

Link to Prometheus query

`http://prometheus/graph?...`

`alerts[].fingerprint`

Unique alert identifier

`a1b2c3d4e5f6`

`groupLabels`

Labels used for grouping

`{"alertname": "HighCPU"}`

`commonLabels`

Labels common to all alerts

`{"severity": "critical"}`

`commonAnnotations`

Annotations common to all

`{"summary": "..."}`

`externalURL`

AlertManager URL

`http://alertmanager`
* * *

### Advanced configurationDirect link to heading(advanced-configuration)

#### Route by severityDirect link to heading(route-by-severity)

Send only critical alerts to Harness:

#### Filter by labelDirect link to heading(filter-by-label)

Send alerts matching specific labels:

#### Inhibition rulesDirect link to heading(inhibition-rules)

Prevent lower-severity alerts when critical alerts are firing:
* * *

### TroubleshootingDirect link to heading(troubleshooting)

Prometheus AlertManager webhook is not sending alerts to Harness AI SRE

Check the AlertManager logs, verify the configuration syntax with amtool check-config, and test the webhook URL manually with curl.

Prometheus AlertManager alerts are not appearing in Harness AI SRE

Check the Harness webhook logs for errors, verify the CEL filter logic by removing the filter temporarily, and inspect the raw payload in the AlertManager webhook logs.

Prometheus AlertManager is creating multiple duplicate alerts in Harness AI SRE

Adjust the AlertManager group\_by and group\_interval settings, and use Harness alert routing rules to deduplicate by fingerprint.

Resolved Prometheus AlertManager alerts are not clearing in Harness AI SRE

Set send\_resolved: true in the AlertManager webhook config, and handle the resolved status in the Harness CEL severity mapping.
* * *

### Example: complete integrationDirect link to heading(example-complete-integration)

#### AlertManager configurationDirect link to heading(alertmanager-configuration)

#### Map fields in the Harness webhookDirect link to heading(map-fields-in-the-harness-webhook)
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route and deduplicate Prometheus alerts.
- [Use CEL in webhooks](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md): Add advanced filtering and batching logic.
- [AI agent](../../../../../../ai-sre/ai-sre-for-incident-responders/use-ai-agents/ai-agent.md): Enable automated alert investigation.
- [Prometheus template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/prometheus.md): Use the pre-configured template.
* * *

### Related documentationDirect link to heading(related-documentation)

#### Prometheus official documentationDirect link to heading(prometheus-official-documentation)
- [AlertManager configuration](https://prometheus.io/docs/alerting/latest/configuration/): Complete guide to AlertManager configuration, webhook receivers, and routing rules.
- [Webhook config](https://prometheus.io/docs/alerting/latest/configuration/#webhook_config): Webhook receiver configuration options \(`url`, `send_resolved`, `max_alerts`, `http_config`\).
- [Notifications](https://prometheus.io/docs/alerting/latest/notifications/): Webhook payload format, alerts array structure, labels, and annotations.
- [Notification examples](https://prometheus.io/docs/alerting/latest/notification_examples/): Example webhook payloads and field names.

| [Previous PagerDuty](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/pagerduty.md) | [Next Splunk](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/monitoring/splunk.md) |

Last updated 7 days ago

Was this helpful?
```