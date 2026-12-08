---
title: "prometheus"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/prometheus.md
depth: 6
in_degree: 5
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Prometheus AlertManager provides:
- **AlertManager rules:** Forward alerts from Prometheus AlertManager
- **PromQL alerts:** Query-based metric alerting
- **Service discovery:** Automatic target discovery
- **Label mapping:** Rich metadata from Prometheus labels
- **Metric correlation:** Link to underlying time-series data
* * *

### Set up Prometheus AlertManager integrationDirect link to heading(set-up-prometheus-alertmanager-integration)

Complete the following steps to connect Prometheus AlertManager to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Prometheus AlertManager** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your AlertManager configuration, add a webhook receiver pointing to the copied URL.
7. Configure payload mapping to match Prometheus alert fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Prometheus alerts.
* * *

### Example alert payloadDirect link to heading(example-alert-payload)
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route Prometheus alerts to the right destinations.
- [Ingest alerts overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other integrations.

| [Previous PagerDuty Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/pagerduty.md) | [Next Sentry Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/sentry.md) |

Last updated 7 days ago

Was this helpful?
```
{
 "receiver": "harness-webhook",
 "status": "firing",
 "alerts": [
  {
   "status": "firing",
   "labels": {
    "alertname": "HighLatency",
    "dc": "us-west-2",
    "instance": "web-server-01:9090",
    "job": "node"
   },
   "annotations": {
    "description": "High latency detected for web-server-01"
   },
   "startsAt": "2025-03-16T15:00:00Z",
   "endsAt": "2025-03-16T16:00:00Z",
   "generatorURL": "http://prometheus.example.com/graph?g0.expr=<PROMQL>"
  }
 ],
 "groupLabels": {
  "alertname": "HighLatency",
  "job": "node"
 },
 "commonLabels": {
  "alertname": "HighLatency",
  "dc": "us-west-2",
  "instance": "web-server-01:9090",
  "job": "node"
 },
 "commonAnnotations": {
  "description": "High latency detected for web-server-01"
 },
 "externalURL": "http://alertmanager.example.com",
 "version": "4",
 "groupKey": "{}/{}:{alertname=\"HighLatency\", job=\"node\"}"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Prometheus AlertManager integration to receive cloud-native monitoring alerts in Harness AI SRE.