---
title: "alertsite"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/alertsite.md
depth: 6
in_degree: 3
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

AlertSite provides:
- **Website monitoring:** Uptime and performance tracking
- **API monitoring:** Endpoint health checks
- **Transaction monitoring:** Multi-step user flows
- **Performance metrics:** Response times and throughput
- **Availability tracking:** Geographic location monitoring
* * *

### Set up AlertSite integrationDirect link to heading(set-up-alertsite-integration)

To connect AlertSite to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **AlertSite** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your AlertSite account, configure a webhook notification pointing to the copied URL.
7. Configure payload mapping to match AlertSite alert fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming AlertSite alerts.
* * *

### Example alert payloadDirect link to heading(example-alert-payload)
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route AlertSite alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous Monitoring and Observability](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring.md) | [Next BigPanda Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/bigpanda.md) |

Last updated 1 month ago

Was this helpful?
```
{
 "source": "AlertSite",
 "notify_type": "alert",
 "custid": "12345",
 "company": "Example Corp",
 "device_id": "device_789",
 "device_name": "API Health Check",
 "timestamp": "2025-03-16T15:00:00Z",
 "status": "error",
 "errcount": "3",
 "status_text": "API endpoint returned 500 error",
 "location": "US-West",
 "location_num": "4",
 "device_typecode": "API",
 "device_type": "API Monitor",
 "transaction": "GET /api/health",
 "url": "https://api.example.com/health",
 "http_status": "500",
 "step_num": "2",
 "step_name": "Check Response Code",
 "rotated_locations": [
  {
   "status": "error",
   "status_text": "API endpoint returned 500 error",
   "location": "US-West-DC1"
  }
 ]
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure AlertSite integration to receive website and API monitoring alerts in Harness AI SRE.