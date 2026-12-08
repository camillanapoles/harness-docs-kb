---
title: "dynatrace"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/dynatrace.md
depth: 6
in_degree: 5
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Dynatrace provides:
- **Problem detection:** AI-powered issue identification
- **Service monitoring:** Full-stack observability
- **Infrastructure monitoring:** Host and container tracking
- **Application insights:** User experience monitoring
- **Root cause analysis:** Automated impact analysis
* * *

### Set up Dynatrace integrationDirect link to heading(set-up-dynatrace-integration)

To connect Dynatrace to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Dynatrace** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Dynatrace environment, configure a problem notification integration pointing to the copied URL.
7. Configure payload mapping to match Dynatrace problem fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Dynatrace problems.
* * *

### Example alert payloadDirect link to heading(example-alert-payload)
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Dynatrace alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous Datadog Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/datadog.md) | [Next Grafana Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/grafana.md) |

Last updated 1 month ago

Was this helpful?
```
{
 "ImpactedEntities": [
  {
   "type": "SERVICE",
   "name": "payment-service",
   "entity": "SERVICE-F5D7459A6CD9842B"
  }
 ],
 "ImpactedEntity": "SERVICE-F5D7459A6CD9842B",
 "PID": "PID-F5D7459A6CD9842B",
 "ProblemDetailsHTML": "<div>High response time detected</div>",
 "ProblemDetailsJSON": {
  "ID": "PID-F5D7459A6CD9842B"
 },
 "ProblemID": "PID-F5D7459A6CD9842B",
 "ProblemImpact": "APPLICATION",
 "ProblemTitle": "Response time degradation",
 "Problem URL": "https://dynatrace.example.com/problems/PID-F5D7459A6CD9842B",
 "State": "OPEN",
 "Tags": "production,payment,critical"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Dynatrace integration to receive problem detection and monitoring alerts in Harness AI SRE.