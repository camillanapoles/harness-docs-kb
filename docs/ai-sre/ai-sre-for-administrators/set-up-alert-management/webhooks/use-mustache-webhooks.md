---
title: "Map webhook fields to alert fields"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-mustache-webhooks.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
# Map webhook fields to alert fields
title: "{{webhook.alert_name}}"
description: "{{webhook.message}}"
severity: "{{webhook.severity}}"
service: "{{webhook.service}}"
environment: "{{webhook.environment}}"
```
```
# Access nested JSON fields
title: "{{webhook.alert.name}}"
service: "{{webhook.metadata.service}}"
region: "{{webhook.location.region}}"
```
```
title: "{{webhook.title}}"
description: "{{webhook.body}}"
severity: "{{webhook.alert_type}}"
service: "{{webhook.tags[0]}}"
priority: "{{webhook.alert_priority}}"
```
```
title: "Alert from {{webhook.source}}"
description: "{{webhook.message}}"
severity: "{{webhook.level}}"
service: "{{webhook.app_name}}"
environment: "{{webhook.env}}"
```
```
# Correct: clear mapping
title: "{{webhook.alert_title}}"
service: "{{webhook.service_name}}"

# Incorrect: unclear mapping
title: "{{webhook.t}}"
service: "{{webhook.s}}"
```
```
webhook.priority == "P1" && webhook.environment == "production"
```
```
title: "{{webhook.alert_name}}"
description: "{{webhook.message}}"
severity: "{{webhook.severity}}"
```
```
# Generic monitoring tool mapping
title: "{{webhook.alert_title}}"
description: "{{webhook.alert_description}}"
severity: "{{webhook.alert_severity}}"
service: "{{webhook.service_name}}"
source: "{{webhook.source_system}}"
```
```
# Application error webhook
title: "{{webhook.error_type}} in {{webhook.app_name}}"
description: "{{webhook.error_message}}"
severity: "critical"
service: "{{webhook.app_name}}"
environment: "{{webhook.deployment_env}}"
```
```
# Infrastructure alert
title: "{{webhook.resource_type}} {{webhook.resource_name}} {{webhook.status}}"
description: "{{webhook.details}}"
severity: "{{webhook.severity_level}}"
service: "{{webhook.service_tag}}"
region: "{{webhook.region}}"
```
```
{
"alert": {
"name": "High CPU Usage",
"severity": "critical",
"message": "CPU usage above 90%",
"timestamp": "2024-01-15T10:30:00Z"
},
"metadata": {
"service": "payment-api",
"environment": "production",
"team": "platform"
},
"metrics": {
"cpu_usage": 95.5,
"memory_usage": 85.2
}
}
```
```
title: "{{webhook.alert.name}}"
description: "{{webhook.alert.message}}"
severity: "{{webhook.alert.severity}}"
service: "{{webhook.metadata.service}}"
environment: "{{webhook.metadata.environment}}"
```
```
{
"monitor": {
"id": "mon_12345",
"status": "ALERT",
"priority": "P1"
},
"resource": {
"name": "payments-prod-api",
"type": "kubernetes_pod",
"namespace": "production"
},
"data": {
"threshold": 90,
"current_value": 95.5,
"duration": "5m"
}
}
```
```
title: "{{webhook.resource.type}} {{webhook.resource.name}} alert"
description: "Monitor {{webhook.monitor.id}}: {{webhook.resource.type}} exceeded threshold"
severity: "{{webhook.monitor.priority}}"
service: "{{webhook.resource.name}}"
environment: "{{webhook.resource.namespace}}"
```
```
{
"application": "order-service",
"alert_type": "business_logic",
"details": {
"error": "Database connection timeout",
"impact": "Order processing delayed",
"affected_regions": ["us-west-1", "us-east-1"]
},
"context": {
"datacenter": "aws-us-west",
"component": "order-processor"
}
}
```
```
title: "{{webhook.alert_type}} error in {{webhook.application}}"
description: "{{webhook.details.error}} - Impact: {{webhook.details.impact}}"
severity: "critical"
service: "{{webhook.application}}"
environment: "{{webhook.context.datacenter}}"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use Mustache templates to map webhook payload fields to alert fields in Harness AI SRE.

### When to use Mustache in webhooksDirect link to heading(when-to-use-mustache-in-webhooks)

Mustache templates are used for **field mapping** \(populating alert field values\) after a webhook is accepted. This is different from CEL expressions, which are used for **filtering** \(deciding whether to create an alert\).

**Use Mustache for:**
- Mapping webhook payload fields to alert fields
- Simple variable substitution
- Transforming webhook data into alert data

**Use CEL for:**
- Filtering which webhooks create alerts
- Conditional logic before alert creation
- Complex boolean expressions

CEL is used for **filtering** \(deciding whether to create an alert\), while Mustache is used for **mapping** \(populating alert field values\). They serve different purposes in the webhook processing pipeline.
* * *

### Field mapping with MustacheDirect link to heading(field-mapping-with-mustache)

After parsing your webhook payload in the visual builder, reference fields using Mustache templates:

#### Map basic fieldsDirect link to heading(map-basic-fields)

#### Nested field accessDirect link to heading(nested-field-access)

#### Example: map a Datadog webhookDirect link to heading(example-map-a-datadog-webhook)

#### Example: custom application webhookDirect link to heading(example-custom-application-webhook)
* * *

### Best practicesDirect link to heading(best-practices)

#### 1. Use descriptive field namesDirect link to heading(id-1-use-descriptive-field-names)

#### 2. Provide fallback valuesDirect link to heading(id-2-provide-fallback-values)

If your webhook payload might not always include certain fields, test with sample payloads to make sure the mapping works correctly.

#### 3. Map all required fieldsDirect link to heading(id-3-map-all-required-fields)

Make sure you map all required alert fields from your webhook payload:
- **title:** Alert title.
- **severity:** Alert severity level.
- **service:** Affected service \(if applicable\).

#### 4. Test your mappingsDirect link to heading(id-4-test-your-mappings)

Validate each mapping before you rely on it in production:
1. Send a test webhook payload.
2. Verify alert fields are populated correctly.
3. Check for missing or incorrectly mapped values.
4. Adjust mappings as needed.
* * *

### Combine Mustache with CEL filtersDirect link to heading(combine-mustache-with-cel-filters)

You can use CEL for filtering and Mustache for mapping in the same webhook:

**Step 1: CEL filters the webhook**

**Step 2: Mustache maps accepted webhooks to alerts**
* * *

### Common patternsDirect link to heading(common-patterns)

#### Pattern 1: monitoring tool integrationDirect link to heading(pattern-1-monitoring-tool-integration)

#### Pattern 2: track application errorsDirect link to heading(pattern-2-track-application-errors)

#### Pattern 3: monitor infrastructureDirect link to heading(pattern-3-monitor-infrastructure)
* * *

### Complete payload and mapping examplesDirect link to heading(complete-payload-and-mapping-examples)

#### Example 1: generic alert formatDirect link to heading(example-1-generic-alert-format)

**Incoming webhook payload:**

**Field mapping:**

**Result:** Creates an alert with title "High CPU Usage", description "CPU usage above 90%", severity "critical", service "payment-api", environment "production".

#### Example 2: monitoring system formatDirect link to heading(example-2-monitoring-system-format)

**Result:** Creates an alert with title "kubernetes\_pod payments-prod-api alert", service "payments-prod-api", environment "production", severity "P1".

#### Example 3: custom application formatDirect link to heading(example-3-custom-application-format)

**Result:** Creates an alert with title "business\_logic error in order-service", description "Database connection timeout - Impact: Order processing delayed", service "order-service".
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Use CEL in Webhooks](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md) for webhook filtering with CEL expressions
- Go to [Ingest Alerts](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/overview.md) to learn about webhook setup
- Go to [Configure Ingest Alerts](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) for native integration options
- Go to [Map a Payload Value to an Impacted Service](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/map-payload-to-service.md) to set the impacted service from a payload value

**Need Help?** Contact our support team by email at **support@harness.io** or visit the [Harness Documentation](https://docs.harness.io/) for additional resources and troubleshooting guides.

| [Previous Map a Payload Value to an Impacted Service](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/map-payload-to-service.md) | [Next Use CEL in Webhooks](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/use-cel-webhooks.md) |

Last updated 6 days ago

Was this helpful?
```